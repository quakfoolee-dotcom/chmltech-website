"""DEI09–DEI12 | Run with Python 3.9+ and SQLite 3.25+.
No files are read or changed. Every run builds a new database in memory.
All times are UTC. These are small synthetic examples, separate from the capstone.
Try predicting the output in each section before running it.
"""
import sqlite3

db = sqlite3.connect(":memory:")
def rows(sql, **values):
    return db.execute(sql, values).fetchall()

def check(name, result, expected):
    if result != expected:
        raise AssertionError(f"{name} gave {result!r}, expected {expected!r}")
    print(name, "→", result)

meter = "DM-601"  # Water delivery meter location downstream of product storage
opening = "2019-01-01T00:00:00Z"
closing = "2019-01-02T00:00:00Z"
first = "2019-01-02T00:05:00Z"
second = "2019-01-02T00:12:00Z"

# DEI09. A key fixes the stream, start and report version. Can the same
# measurement appear twice in one version? What changes across versions?
db.execute("""CREATE TABLE observation (
  stream TEXT NOT NULL,
  start_utc TEXT NOT NULL,
  report_version INTEGER NOT NULL,
  volume_l INTEGER NOT NULL,
  PRIMARY KEY (stream, start_utc, report_version)
);""")
# A completed 23:00–00:00 delivery. Volume is known at midnight.
observed = "2018-12-31T23:00:00Z"
insert = "INSERT INTO observation VALUES (?,?,?,?)"
db.executemany(insert, [(meter, observed, 1, 29000), (meter, observed, 2, 29000)])
try:
    db.execute(insert, (meter, observed, 1, 29000))
except sqlite3.IntegrityError:
    print("DEI09  Duplicate key rejected within version 1")
else:
    raise AssertionError("Duplicate key admitted")
check("DEI09  Litres by version", rows(
    "SELECT report_version, SUM(volume_l) FROM observation GROUP BY report_version ORDER BY 1"
), [(1, 29000), (2, 29000)])

# DEI10. This example has one revision per test, no withdrawals and no ties.
# Production data would need a governing-revision view as of the decision.
# Analyte names carry their units. Do not combine values across analytes.
db.execute("""CREATE TABLE lab (
    stream TEXT NOT NULL, analyte TEXT NOT NULL, sampled TEXT NOT NULL,
    released TEXT NOT NULL, approved INTEGER NOT NULL, revision INTEGER NOT NULL,
    value REAL NOT NULL, PRIMARY KEY(stream, analyte, sampled, revision))""")
db.executemany("INSERT INTO lab VALUES(?,?,?,?,?,?,?)",
    [(meter, name, "2018-12-31T23:50:00Z", "2019-01-01T00:30:00Z", 1, 1, value)
     for name, value in [("conductivity_uS_cm", 160), ("turbidity_NTU", 0.6), ("pH", 7.1)]])
# A deliberately incomplete join counts the same water once for every test.
check("DEI10  Naive join, rows and litres", rows(
    "SELECT COUNT(*), SUM(volume_l) FROM observation JOIN lab USING(stream) WHERE report_version=1"
), [(3, 87000)])
# Use a 60-minute age limit. Each test below asks about one fixed observation.
query = """SELECT d.start_utc, d.volume_l,
 (SELECT r.value FROM lab r
  WHERE r.stream = d.stream
    AND r.analyte = :analyte
    AND r.approved = 1
    AND r.released <= :cutoff
    AND r.sampled BETWEEN :fresh_after AND :cutoff
  ORDER BY r.sampled DESC, r.revision DESC
  LIMIT 1) AS latest_value
FROM observation d WHERE d.report_version = :report_version
  AND d.stream = :stream
  AND d.start_utc = :interval_start;"""
def at(cutoff, earliest):
    return rows(query, cutoff=cutoff, fresh_after=earliest, analyte="conductivity_uS_cm",
                report_version=1, stream=meter, interval_start=observed)
for label, end, start, expected in [
    ("early", "00:29", "23:29", None), ("at release", "00:30", "23:30", 160.0),
    ("at expiry", "00:50", "23:50", 160.0), ("expired", "00:51", "23:51", None)]:
    date = "2018-12-31" if start.startswith("23") else "2019-01-01"
    check("DEI10  "+label+" (interval, L, µS/cm)",
          at("2019-01-01T"+end+":00Z",date+"T"+start+":00Z"), [(observed,29000,expected)])
# A missing assay leaves delivery intact. None means unknown, never zero.

# DEI11. Use a separate example with one stream. One interval is replayed,
# one arrives late and a reading exactly at closing belongs to the next day.
db.execute("""CREATE TABLE arrivals (
    id INTEGER PRIMARY KEY, stream TEXT, start_utc TEXT, received_utc TEXT,
    volume_l INTEGER, revision INTEGER, valid INTEGER)""")
add = "INSERT INTO arrivals VALUES(NULL,?,?,?,?,?,?)"
def receive(start, received, litres=29000, revision=0, valid=1):
    db.execute(add,(meter,start,received,litres,revision,valid))
late_hour = "2019-01-01T16:00:00Z"
receive(opening, "2019-01-01T01:00:00Z")
receive(opening, "2019-01-01T01:05:00Z")
receive(late_hour, second)
receive(closing, closing)  # Point event for the boundary test only
window = """SELECT * FROM arrivals
WHERE start_utc >= :opening
  AND start_utc < :closing
  AND received_utc <= :cutoff;"""
for cutoff, count in [(first,2),(second,3)]:
    seen = rows(window, opening=opening, closing=closing, cutoff=cutoff)
    check("DEI11  Rows visible at "+cutoff, len(seen), count)
    assert all(r[2] != closing for r in seen)

# DEI12. Two scheduled keys only. Resolve the highest visible revision
# BEFORE validation. Count the reasons for exclusions before aggregation.
db.execute("CREATE TEMP TABLE params(cutoff TEXT)")
db.execute("INSERT INTO params VALUES (?)",(first,))
db.executescript("""
CREATE TEMP VIEW highest AS
WITH versions AS (
 SELECT a.*, MAX(revision) OVER (PARTITION BY stream,start_utc) AS governing
 FROM arrivals a, params WHERE received_utc <= cutoff
)
SELECT * FROM versions WHERE revision=governing;
CREATE TEMP VIEW states AS
 SELECT stream,start_utc, CASE
  WHEN SUM(CASE WHEN valid=1 AND volume_l IS NOT NULL THEN 0 ELSE 1 END)>0 THEN 'INVALID'
  WHEN COUNT(DISTINCT volume_l)>1 THEN 'CONFLICT' ELSE 'ACCEPTED' END AS state
 FROM highest GROUP BY stream,start_utc;
CREATE TEMP VIEW valid_arrivals AS
 SELECT h.* FROM highest h JOIN states s USING(stream,start_utc)
 WHERE s.state!='INVALID';
""")
resolve = """SELECT stream, start_utc, MIN(volume_l) AS volume_l
FROM valid_arrivals
WHERE start_utc >= :opening AND start_utc < :closing
  AND received_utc <= :cutoff
GROUP BY stream, start_utc
HAVING COUNT(DISTINCT volume_l) = 1;"""
def test(label, cutoff, state, subtotal):
    db.execute("UPDATE params SET cutoff=?",(cutoff,))
    accepted = rows(resolve, opening=opening, closing=closing, cutoff=cutoff)
    status = dict(rows("SELECT start_utc,state FROM states WHERE start_utc>=:a AND start_utc<:b",
                       a=opening,b=closing))
    check("DEI12  "+label+" (key 1, key 2, accepted L)",
          (status.get(opening,"MISSING"),status.get(late_hour,"MISSING"),sum(r[2] for r in accepted)),
          (state,"MISSING" if cutoff==first else "ACCEPTED",subtotal))
test("before late receipt",first,"ACCEPTED",29000)
test("after late receipt",second,"ACCEPTED",58000)
receive(opening,second,32000)
test("same revision disagrees",second,"CONFLICT",29000)
receive(opening,second,31000,revision=1,valid=0)
test("invalid replacement",second,"INVALID",29000)
receive(opening,"2019-01-02T00:14:00Z",31000,revision=2,valid=1)
test("approved replacement","2019-01-02T00:14:00Z","ACCEPTED",60000)
test("reproduce first snapshot",first,"ACCEPTED",29000)
db.close()

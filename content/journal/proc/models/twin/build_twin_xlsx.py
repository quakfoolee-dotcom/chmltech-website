"""Build Hybrid_Twin_Fouling_Template_V1.xlsx - Excel version of the hybrid fouling twin (Chmltech Online Journal, Vol. 106, Issue 23).
Learns a Reynolds-number correction to the Gnielinski coefficient from clean records, estimates fouling for each record of the
current run, fits Kern-Seaton by a grid over tau (closed-form asymptote for each tau) and forecasts when the design case can no
longer be heated with the steam available. Example data come from the paper's appendix plant."""
import math, sys
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import ScatterChart, Reference, Series
from openpyxl.comments import Comment

OUT = sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/outputs/Hybrid_Twin_Fouling_Template_V1.xlsx"
NCAL, NDAT, NTAU = 300, 1500, 80

# ---------------- example data: the appendix plant (same random sequence as twin_appendix.py) ----------------
CP, KF, OD, ID, TPP, A, HO, RWO = 2000.0, 0.13, 0.01905, 0.01575, 12, 6.0, 8000.0, 1e-4
RW = OD * math.log(OD / ID) / (2 * 45.0)
rho = lambda T: 900 - 0.95 * (T - 20); mu = lambda T: 1.6e-3 * np.exp(-0.018 * (T - 20))
def gnielinski(m, T):
    v = m / 3600 / rho(T) / (TPP * math.pi * ID ** 2 / 4); Re = rho(T) * v * ID / mu(T); Pr = CP * mu(T) / KF
    f = (0.79 * np.log(Re) - 1.64) ** -2
    return (f / 8) * (Re - 1000) * Pr / (1 + 12.7 * np.sqrt(f / 8) * (Pr ** (2 / 3) - 1)) * KF / ID, Re
rng = np.random.default_rng(3)
def plant(n, t, rinf, tau):
    m = 8690 * np.where(rng.random(n) < 0.15, 0.5, 1.0) * (1 + 0.05 * rng.standard_normal(n)); Tin = rng.uniform(8, 36, n)
    hi_c, Re = gnielinski(m, (Tin + 80) / 2); hi = 0.88 * (Re / 17800) ** 0.15 * hi_c
    U = 1 / (OD / (hi * ID) + RW + 1 / 7000 + rinf * (1 - np.exp(-t / tau)) * OD / ID + RWO)
    E = np.exp(-U * A / (m / 3600 * CP)); Ts = (80 - Tin * E) / (1 - E)
    p = 10 ** (8.14019 - 1810.94 / (Ts + 244.485)) / 750.062 - 1.01325
    return m * (1 + 0.02 * rng.standard_normal(n)), Tin + 0.3 * rng.standard_normal(n), 80 + 0.3 * rng.standard_normal(n), p + 0.015 * rng.standard_normal(n)
cal = plant(150, np.zeros(150), 0, 1)
t_run = np.arange(0, 1340, 4.0)
dat = plant(len(t_run), t_run, 3.5e-4, 2500)
cal_t = np.tile(np.arange(0, 120, 4.0), 5)   # clean records from five earlier cleanings, 4-hourly, inside the 120 h window

# ---------------- styles ----------------
F = "Arial"; ft = Font(name=F, size=10); fb = Font(name=F, size=10, bold=True); fh = Font(name=F, size=14, bold=True)
blue = Font(name=F, size=10, color="0000FF"); green = Font(name=F, size=10, color="008000")
yellow = PatternFill("solid", fgColor="FFFF00"); grey = PatternFill("solid", fgColor="E7E6E6"); head = PatternFill("solid", fgColor="1F3864")
fw = Font(name=F, size=10, bold=True, color="FFFFFF"); thin = Side(style="thin", color="BFBFBF")
wb = Workbook()

def hdr(ws, row, cols):
    for j, c in enumerate(cols, 1):
        x = ws.cell(row, j, c); x.font = fw; x.fill = head; x.alignment = Alignment(wrap_text=True, vertical="center")

# ---------------- README ----------------
rd = wb.active; rd.title = "README"
lines = [("Hybrid fouling twin for a steam-heated exchanger — Excel template V1", fh),
 ("Companion to: Lee, Q. F. (2026). Hybrid digital twins for heat exchanger fouling: Physics, machine learning and the combination tested on a steam preheater. Chmltech Online Journal, 106(23).", ft),
 ("", ft),
 ("What it does", fb),
 ("1. Calibration: from records taken in the first days after a cleaning (tubes clean), learns how far the plant's tube-side coefficient sits from the Gnielinski correlation, as a power law in Reynolds number, f(Re) = a·Re^b (paper Eq. 3).", ft),
 ("2. Data: for every record of the current run, computes the measured overall coefficient from duty and LMTD (Eq. 1) and the fouling resistance against the corrected clean coefficient (Eq. 2). Physics-only fouling (no correction) is shown beside it.", ft),
 ("3. Fit: fits Kern–Seaton fouling, Rf = R∞(1 − e^(−t/τ)) (Eq. 4), by least squares over a grid of 80 values of τ, with the best R∞ worked out exactly for each τ.", ft),
 ("4. Forecast: the fouling resistance at which the design case can no longer be heated to the outlet temperature with the steam available, and the hours after cleaning at which the fitted curve reaches it.", ft),
 ("", ft),
 ("How to use", fb),
 ("Inputs: replace the yellow cells with your exchanger, fluid and design case. Blue text = input, black = formula, green = link to another sheet.", ft),
 ("Calibration: paste clean records (hours since cleaning, feed flow kg/h, inlet °C, outlet °C, shell pressure barg) into columns A–E, up to 300 rows. Use only records inside the calibration window (Inputs), and more than one load if you can.", ft),
 ("Data: paste the current run's records into columns A–E of Data, up to 1,500 rows, hours since the last cleaning in column A. Records with shell pressure at or below the stall threshold, or with the outlet below target (steam-limited), are excluded automatically.", ft),
 ("Read the result on Forecast. Delete the example rows first (they come from the paper's appendix plant).", ft),
 ("", ft),
 ("Example data and check", fb),
 ("The example is the paper's appendix plant: 150 clean records (the first 120 h after each of five cleanings), then two months (1,340 h) of 4-hourly records of a run whose true fouling is R∞ = 3.5e-4 m²K/W, τ = 2,500 h. The true limit for the design case is 1,650 h after cleaning.", ft),
 ("", ft),
 ("Limits", fb),
 ("Steady, uniform condensing on the shell side; one tube-side fluid with property fits on Inputs; fouling assumed to level off (check the linear-growth warning on Forecast); the correction absorbs every error that varies with flow, including a drifting flow meter. The template fits all records by ordinary least squares; the paper's Python model fits daily medians with a robust loss, so results differ slightly.", ft),
 ("Python model and full method: chmltech.com, Chmltech Online Journal Vol. 106, Issue 23.", ft)]
for i, (s, f_) in enumerate(lines, 1):
    c = rd.cell(i, 1, s); c.font = f_; c.alignment = Alignment(wrap_text=True, vertical="top")
rd.column_dimensions["A"].width = 120

# ---------------- Inputs ----------------
ip = wb.create_sheet("Inputs")
ip["A1"] = "Inputs (yellow cells; blue = value you set)"; ip["A1"].font = fh
hdr(ip, 3, ["Input", "Value", "Unit", "Note / source"])
INP = [("Exchanger", None, None, None),
 ("Tube outside diameter", 0.01905, "m", "3/4 in tubes"), ("Tube inside diameter", 0.01575, "m", "14 BWG"),
 ("Tubes per pass", 12, "-", ""), ("Heat transfer area (outside)", 6.0, "m²", "A in Eq. (1), outside-tube basis"),
 ("Tube wall conductivity", 45.0, "W/m·K", "carbon steel"),
 ("Shell-side (condensing) coefficient, assumed", 8000.0, "W/m²K", "Any error here is absorbed by the learned correction"),
 ("Shell-side fouling, assumed", 1.0e-4, "m²K/W", "TEMA steam allowance is about 0.88e-4"),
 ("Tube-side fluid", None, None, None),
 ("Heat capacity", 2000.0, "J/kg·K", ""), ("Thermal conductivity", 0.13, "W/m·K", ""),
 ("Density at 20 °C", 900.0, "kg/m³", "rho = rho20 − slope·(T − 20)"), ("Density slope", 0.95, "kg/m³·K", ""),
 ("Viscosity at 20 °C", 1.6e-3, "Pa·s", "mu = mu20·exp(−k·(T − 20))"), ("Viscosity temperature coefficient", 0.018, "1/K", ""),
 ("Operation", None, None, None),
 ("Outlet temperature target", 80.0, "°C", "Set point of the steam valve"),
 ("Highest shell pressure available", 2.7, "barg", "Header pressure less control valve drop"),
 ("Stall threshold (records at or below are dropped)", 0.05, "barg", "Condensate back pressure plus margin"),
 ("Steam-limited test: outlet more than this below target", 1.0, "K", "Such records are dropped"),
 ("Calibration window after cleaning", 120.0, "h", "Paper: 120 operating hours (fouling 2–11% of asymptote)"),
 ("Design case for the forecast", None, None, None),
 ("Design feed flow", 9569.0, "kg/h", "P95 flow of the preheater paper"), ("Design inlet temperature", 6.8, "°C", "P5 winter inlet"),
 ("Antoine constants for water (mmHg, °C)", None, None, None),
 ("Antoine A", 8.14019, "-", "valid 99–374 °C"), ("Antoine B", 1810.94, "-", ""), ("Antoine C", 244.485, "-", ""),
 ("Run", None, None, None),
 ("Date of last cleaning (optional)", None, "date", "Gives a calendar date for the forecast"),
 ("Operating hours per calendar day", 21.9, "h/day", "8,000 h a year = 21.9 h/day")]
R = {}; r = 4
for name, val, unit, note in INP:
    if val is None and unit is None:
        c = ip.cell(r, 1, name); c.font = fb; c.fill = grey
        for j in range(2, 5): ip.cell(r, j).fill = grey
    else:
        ip.cell(r, 1, name).font = ft
        c = ip.cell(r, 2, val); c.font = blue; c.fill = yellow
        ip.cell(r, 3, unit).font = ft; ip.cell(r, 4, note).font = ft
        if unit == "date": c.number_format = "yyyy-mm-dd"
        R[name] = f"Inputs!$B${r}"
    r += 1
ip["A" + str(r + 1)] = "Derived"; ip["A" + str(r + 1)].font = fb
ip.cell(r + 2, 1, "Wall resistance on outside area").font = ft
ip.cell(r + 2, 2, f"={R['Tube outside diameter']}*LN({R['Tube outside diameter']}/{R['Tube inside diameter']})/(2*{R['Tube wall conductivity']})").number_format = "0.000E+00"
ip.cell(r + 2, 3, "m²K/W"); R["RW"] = f"Inputs!$B${r + 2}"
ip.cell(r + 3, 1, "Flow area per pass").font = ft
ip.cell(r + 3, 2, f"={R['Tubes per pass']}*PI()*{R['Tube inside diameter']}^2/4").number_format = "0.000E+00"
ip.cell(r + 3, 3, "m²"); R["AF"] = f"Inputs!$B${r + 3}"
ip.cell(r + 4, 1, "Highest steam temperature available").font = ft
ip.cell(r + 4, 2, f"={R['Antoine B']}/({R['Antoine A']}-LOG10(({R['Highest shell pressure available']}+1.01325)*750.062))-{R['Antoine C']}").number_format = "0.0"
ip.cell(r + 4, 3, "°C"); R["TSMAX"] = f"Inputs!$B${r + 4}"
for col, w in zip("ABCD", (48, 14, 10, 60)): ip.column_dimensions[col].width = w

# shorthand
OD_, ID_, A_, HO_, RWO_, CP_, KF_ = (R[k] for k in ["Tube outside diameter", "Tube inside diameter", "Heat transfer area (outside)",
    "Shell-side (condensing) coefficient, assumed", "Shell-side fouling, assumed", "Heat capacity", "Thermal conductivity"])
RHO0, RHOS, MU0, MUK = (R[k] for k in ["Density at 20 °C", "Density slope", "Viscosity at 20 °C", "Viscosity temperature coefficient"])
AA, AB, AC = R["Antoine A"], R["Antoine B"], R["Antoine C"]; TOUT = R["Outlet temperature target"]
RW_, AF_ = R["RW"], R["AF"]

def chain(ws, i, valid_extra=""):
    """Formulas for one record row i (cols A-E inputs). Returns dict of column letters."""
    q = lambda c: f"{c}{i}"
    f = {}
    f["F"] = f'=IF(AND(ISNUMBER(B{i}),ISNUMBER(C{i}),ISNUMBER(D{i}),ISNUMBER(E{i})),IF(AND(E{i}>{R["Stall threshold (records at or below are dropped)"]},D{i}>{TOUT}-{R["Steam-limited test: outlet more than this below target"]}{valid_extra}),1,0),0)'
    f["G"] = f'=IF(F{i}=1,{AB}/({AA}-LOG10((E{i}+1.01325)*750.062))-{AC},"")'                  # Tsat
    f["H"] = f'=IF(F{i}=1,(D{i}-C{i})/LN((G{i}-C{i})/(G{i}-D{i})),"")'                          # LMTD
    f["I"] = f'=IF(F{i}=1,B{i}/3600*{CP_}*(D{i}-C{i})/({A_}*H{i}),"")'                           # U measured
    f["J"] = f'=IF(F{i}=1,({{T}}),"")'.replace("{T}", f"C{i}+{TOUT}") .replace("(C", "(C")        # placeholder replaced below
    f["J"] = f'=IF(F{i}=1,(C{i}+{TOUT})/2,"")'                                                   # mean bulk T
    f["K"] = f'=IF(F{i}=1,({RHO0}-{RHOS}*(J{i}-20))*(B{i}/3600/({RHO0}-{RHOS}*(J{i}-20))/{AF_})*{ID_}/({MU0}*EXP(-{MUK}*(J{i}-20))),"")'  # Re
    f["L"] = f'=IF(F{i}=1,{CP_}*{MU0}*EXP(-{MUK}*(J{i}-20))/{KF_},"")'                          # Pr
    f["M"] = f'=IF(F{i}=1,(0.79*LN(K{i})-1.64)^-2,"")'                                          # friction factor
    f["N"] = f'=IF(F{i}=1,(M{i}/8)*(K{i}-1000)*L{i}/(1+12.7*SQRT(M{i}/8)*(L{i}^(2/3)-1))*{KF_}/{ID_},"")'  # hi Gnielinski
    return f

# ---------------- Calibration ----------------
cs = wb.create_sheet("Calibration")
cs["A1"] = "Calibration: clean records after a cleaning (paste into A–E)"; cs["A1"].font = fh
cols = ["Hours since cleaning", "Feed flow (kg/h)", "Inlet T (°C)", "Outlet T (°C)", "Shell pressure (barg)", "Used (1/0)",
        "Steam T (°C)", "LMTD (K)", "U measured (W/m²K)", "Mean T (°C)", "Re", "Pr", "Friction factor", "hi Gnielinski (W/m²K)",
        "hi measured (W/m²K)", "Ratio hi/hi_G", "ln Re", "ln ratio"]
hdr(cs, 3, cols); C0 = 4
for k in range(NCAL):
    i = C0 + k
    if k < len(cal[0]):
        for j, v in enumerate([cal_t[k], cal[0][k], cal[1][k], cal[2][k], cal[3][k]], 1):
            c = cs.cell(i, j, round(float(v), 4)); c.font = blue
    for col, fml in chain(cs, i, valid_extra=f",A{i}<={R['Calibration window after cleaning']}").items():
        cs[f"{col}{i}"] = fml
    cs[f"O{i}"] = f'=IF(F{i}=1,{OD_}/{ID_}/(1/I{i}-{RW_}-1/{HO_}-{RWO_}),"")'
    cs[f"P{i}"] = f'=IF(F{i}=1,O{i}/N{i},"")'
    cs[f"Q{i}"] = f'=IF(F{i}=1,LN(K{i}),"")'
    cs[f"R{i}"] = f'=IF(F{i}=1,LN(P{i}),"")'
CL = f"{C0}:{C0 + NCAL - 1}"
rng_ = lambda col, s=C0, n=NCAL: f"{col}{s}:{col}{s + n - 1}"
cs["T3"] = "Result"; cs["T3"].font = fb
res = [("Records used", f"=SUM({rng_('F')})", "0"),
       ("Exponent b", f"=SLOPE({rng_('R')},{rng_('Q')})", "0.000"),
       ("ln a", f"=INTERCEPT({rng_('R')},{rng_('Q')})", "0.000"),
       ("Correction at Re 18,000", "=EXP(U6)*18000^U5", "0.000"),
       ("Constant correction (mean ratio), for comparison", f"=AVERAGE({rng_('P')})", "0.000"),
       ("Lowest Re in calibration", f"=MIN({rng_('K')})", "#,##0"),
       ("Highest Re in calibration", f"=MAX({rng_('K')})", "#,##0")]
for j, (lab, fml, nf) in enumerate(res, 4):
    cs.cell(j, 20, lab).font = ft; c = cs.cell(j, 21, fml); c.number_format = nf; c.font = fb
cs["T12"] = "If fewer than ~20 records are used, or they cover one load only, b is poorly determined: set b = 0 (constant correction)."
cs["T12"].font = Font(name=F, size=9, italic=True)
cs["T13"] = "Exponent b used (override here if needed)"; cs["U13"] = "=U5"; cs["U13"].number_format = "0.000"; cs["U13"].fill = yellow; cs["U13"].font = blue
cs["T14"] = "ln a used"; cs["U14"] = f"=IF(U13=U5,U6,LN(U8)-U13*LN(AVERAGE({rng_('K')})))"; cs["U14"].number_format = "0.000"
for j, w in enumerate([10, 11, 9, 9, 10, 7, 9, 8, 10, 8, 9, 7, 9, 11, 11, 9, 8, 8, 2, 44, 12], 1):
    cs.column_dimensions[cs.cell(1, j).column_letter].width = w
B_USED, LNA_USED = "Calibration!$U$13", "Calibration!$U$14"

# ---------------- Data ----------------
ds = wb.create_sheet("Data")
ds["A1"] = "Data: records of the current run (paste into A–E)"; ds["A1"].font = fh
cols = ["Hours since cleaning", "Feed flow (kg/h)", "Inlet T (°C)", "Outlet T (°C)", "Shell pressure (barg)", "Used (1/0)",
        "Steam T (°C)", "LMTD (K)", "U measured (W/m²K)", "Mean T (°C)", "Re", "Pr", "Friction factor", "hi Gnielinski (W/m²K)",
        "Correction f(Re)", "U clean, hybrid (W/m²K)", "Rf hybrid (m²K/W)", "Rf physics only (m²K/W)", "t for fit (h)", "Rf for fit"]
hdr(ds, 3, cols); D0 = 4
for k in range(NDAT):
    i = D0 + k
    if k < len(t_run):
        for j, v in enumerate([t_run[k], dat[0][k], dat[1][k], dat[2][k], dat[3][k]], 1):
            c = ds.cell(i, j, round(float(v), 4)); c.font = blue
    for col, fml in chain(ds, i).items():
        ds[f"{col}{i}"] = fml
    ds[f"O{i}"] = f'=IF(F{i}=1,EXP({LNA_USED})*K{i}^{B_USED},"")'
    ds[f"P{i}"] = f'=IF(F{i}=1,1/({OD_}/(O{i}*N{i}*{ID_})+{RW_}+1/{HO_}+{RWO_}),"")'
    ds[f"Q{i}"] = f'=IF(F{i}=1,(1/I{i}-1/P{i})*{ID_}/{OD_},"")'
    ds[f"R{i}"] = f'=IF(F{i}=1,(1/I{i}-1/(1/({OD_}/(N{i}*{ID_})+{RW_}+1/{HO_}+{RWO_})))*{ID_}/{OD_},"")'
    ds[f"S{i}"] = f'=IF(F{i}=1,A{i},0)'
    ds[f"T{i}"] = f'=IF(F{i}=1,Q{i},0)'
    for col in "QRT": ds[f"{col}{i}"].number_format = "0.00E+00"
for j, w in enumerate([10, 11, 9, 9, 10, 7, 9, 8, 10, 8, 9, 7, 9, 11, 10, 11, 12, 12, 9, 11], 1):
    ds.column_dimensions[ds.cell(1, j).column_letter].width = w
TR, RR = f"Data!$S${D0}:$S${D0 + NDAT - 1}", f"Data!$T${D0}:$T${D0 + NDAT - 1}"

# ---------------- Fit ----------------
fs = wb.create_sheet("Fit")
fs["A1"] = "Kern–Seaton fit: least squares over a grid of τ (R∞ exact for each τ)"; fs["A1"].font = fh
hdr(fs, 3, ["τ (h)", "Σ Rf·g", "Σ g²", "R∞ (m²K/W)", "Sum of squared errors"])
taus = np.geomspace(200, 30000, NTAU)
for k, tau in enumerate(taus):
    i = 4 + k
    fs.cell(i, 1, round(float(tau), 1)).font = blue
    fs.cell(i, 2, f"=SUMPRODUCT({RR},1-EXP(-{TR}/A{i}))")
    fs.cell(i, 3, f"=SUMPRODUCT((1-EXP(-{TR}/A{i}))^2)")
    fs.cell(i, 4, f"=IF(C{i}>0,B{i}/C{i},0)").number_format = "0.000E+00"
    fs.cell(i, 5, f"=SUMPRODUCT(({RR}-D{i}*(1-EXP(-{TR}/A{i})))^2)").number_format = "0.000E+00"
FE = f"4:{3 + NTAU}"
fs["G3"] = "Best fit"; fs["G3"].font = fb
best = [("τ (h)", f"=INDEX(A4:A{3 + NTAU},MATCH(MIN(E4:E{3 + NTAU}),E4:E{3 + NTAU},0))", "#,##0"),
        ("R∞ (m²K/W)", f"=INDEX(D4:D{3 + NTAU},MATCH(MIN(E4:E{3 + NTAU}),E4:E{3 + NTAU},0))", "0.00E+00"),
        ("Records fitted", f"=SUM(Data!$F${D0}:$F${D0 + NDAT - 1})", "0"),
        ("Last record (h since cleaning)", f"=MAX({TR})", "#,##0"),
        ("Best τ at the edge of the grid?", f'=IF(OR(H4=A4,H4=A{3 + NTAU}),"Yes - fouling may not be levelling off; treat the forecast as uncertain","No")', "@"),
        ("Linear-growth check: initial rate R∞/τ (m²K/W per h)", "=H5/H4", "0.00E+00")]
for j, (lab, fml, nf) in enumerate(best, 4):
    fs.cell(j, 7, lab).font = ft; c = fs.cell(j, 8, fml); c.number_format = nf; c.font = fb
fs.column_dimensions["A"].width = 10; fs.column_dimensions["B"].width = 12; fs.column_dimensions["C"].width = 12
fs.column_dimensions["D"].width = 13; fs.column_dimensions["E"].width = 16; fs.column_dimensions["G"].width = 48; fs.column_dimensions["H"].width = 22

# ---------------- Forecast ----------------
fc = wb.create_sheet("Forecast", 1)
fc["A1"] = "Forecast: when can the exchanger no longer heat the design case?"; fc["A1"].font = fh
TAU, RINF = "Fit!$H$4", "Fit!$H$5"
md, Td = R["Design feed flow"], R["Design inlet temperature"]
rows = [("Design case", None, None),
 ("Design feed flow (kg/h)", f"={md}", "#,##0"), ("Design inlet temperature (°C)", f"={Td}", "0.0"),
 ("Highest steam temperature available (°C)", f"={R['TSMAX']}", "0.0"),
 ("Mean tube-side temperature (°C)", f"=({Td}+{TOUT})/2", "0.0"),
 ("Reynolds number", f"=({RHO0}-{RHOS}*(B6-20))*({md}/3600/({RHO0}-{RHOS}*(B6-20))/{AF_})*{ID_}/({MU0}*EXP(-{MUK}*(B6-20)))", "#,##0"),
 ("Prandtl number", f"={CP_}*{MU0}*EXP(-{MUK}*(B6-20))/{KF_}", "0.0"),
 ("hi Gnielinski (W/m²K)", "=((0.79*LN(B7)-1.64)^-2/8)*(B7-1000)*B8/(1+12.7*SQRT((0.79*LN(B7)-1.64)^-2/8)*(B8^(2/3)-1))*" + f"{KF_}/{ID_}", "#,##0"),
 ("Learned correction f(Re)", f"=EXP({LNA_USED})*B7^{B_USED}", "0.000"),
 ("Clean U, hybrid (W/m²K)", f"=1/({OD_}/(B10*B9*{ID_})+{RW_}+1/{HO_}+{RWO_})", "#,##0"),
 ("U needed to reach the outlet target (W/m²K)", f"=-LN((B5-{TOUT})/(B5-{Td}))*{md}/3600*{CP_}/{A_}", "#,##0"),
 ("Fouling allowance before the limit (m²K/W)", f"=(1/B12-1/B11)*{ID_}/{OD_}", "0.00E+00"),
 ("Fitted fouling", None, None),
 ("Kern–Seaton asymptote R∞ (m²K/W)", f"={RINF}", "0.00E+00"), ("Kern–Seaton time constant τ (h)", f"={TAU}", "#,##0"),
 ("Records fitted / last record (h)", '=Fit!H6&" records, last at "&TEXT(Fit!H7,"#,##0")&" h"', "@"),
 ("Result", None, None),
 ("Limit reached at (hours after cleaning)", '=IF(B13<=0,0,IF(B15<=B13,"Not reached: fitted fouling levels off below the limit",-B16*LN(1-B13/B15)))', "#,##0"),
 ("Hours remaining after the last record", '=IF(ISNUMBER(B19),MAX(0,B19-Fit!H7),"-")', "#,##0"),
 ("Calendar date (if cleaning date given)", f'=IF(AND(ISNUMBER(B19),ISNUMBER({R["Date of last cleaning (optional)"]})),{R["Date of last cleaning (optional)"]}+B19/{R["Operating hours per calendar day"]},"-")', "yyyy-mm-dd"),
 ("Linear-growth warning case (h)", '=IF(B13<=0,0,B13/(B15/B16))', "#,##0"),
 ("Fit at edge of τ grid?", "=Fit!H8", "@"),
 ("Physics-only comparison", None, None),
 ("Mean fouling, physics only, first 120 h (m²K/W)", f'=IFERROR(AVERAGEIFS(Data!$R${D0}:$R${D0 + NDAT - 1},Data!$A${D0}:$A${D0 + NDAT - 1},"<="&{R["Calibration window after cleaning"]},Data!$F${D0}:$F${D0 + NDAT - 1},1),"-")', "0.00E+00"),
 ("Mean fouling, hybrid, first 120 h (m²K/W)", f'=IFERROR(AVERAGEIFS(Data!$Q${D0}:$Q${D0 + NDAT - 1},Data!$A${D0}:$A${D0 + NDAT - 1},"<="&{R["Calibration window after cleaning"]},Data!$F${D0}:$F${D0 + NDAT - 1},1),"-")', "0.00E+00")]
for i, (lab, fml, nf) in enumerate(rows, 2):
    if fml is None:
        c = fc.cell(i, 1, lab); c.font = fb; c.fill = grey; fc.cell(i, 2).fill = grey; continue
    fc.cell(i, 1, lab).font = ft; c = fc.cell(i, 2, fml); c.number_format = nf; c.font = green if fml.startswith("=Fit!") or fml.startswith("=Inputs") else fb
fc["A30"] = ("Example check: the true limit of the example run is 1,650 h after cleaning (paper appendix). The limit is the time at which the fitted "
             "fouling reaches the allowance in B13; the linear-growth case in B22 is the warning bound if fouling does not level off. "
             "A physics-only monitor that trusts the correlation starts the run with apparent fouling (B25) because it reads the correlation's error as dirt.")
fc["A30"].alignment = Alignment(wrap_text=True, vertical="top"); fc["A30"].font = Font(name=F, size=9, italic=True)
fc.merge_cells("A30:B33")
fc.column_dimensions["A"].width = 52; fc.column_dimensions["B"].width = 26
# chart: fouling against hours with limit
ch = ScatterChart(); ch.title = "Fouling over the run"; ch.style = 13
ch.x_axis.title = "Hours since cleaning"; ch.y_axis.title = "Rf (m²K/W)"
xs = Reference(ds, min_col=1, min_row=D0, max_row=D0 + len(t_run) - 1)
for col, name in ((17, "Hybrid"), (18, "Physics only")):
    s = Series(Reference(ds, min_col=col, min_row=D0, max_row=D0 + len(t_run) - 1), xs, title=name)
    s.marker.symbol = "circle"; s.marker.size = 3; s.graphicalProperties.line.noFill = True; ch.series.append(s)
ch.roundedCorners = False; ch.legend.overlay = False; ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False; ch.height = 9; ch.width = 18
fc.add_chart(ch, "D3")

# ---------------- Changelog ----------------
cl = wb.create_sheet("Changelog")
cl["A1"] = "Version"; cl["B1"] = "Date"; cl["C1"] = "Change"
for c in ("A1", "B1", "C1"): cl[c].font = fb
cl["A2"] = "V1"; cl["B2"] = "2026-12-04"; cl["C2"] = "First release: calibration, fouling for each record, Kern–Seaton grid fit, design-case forecast, example data from the paper's appendix plant."
cl.column_dimensions["C"].width = 110
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F: c.font = Font(name=F, size=c.font.size if c.font else 10, bold=c.font.bold if c.font else False, color=c.font.color if c.font else None, italic=c.font.italic if c.font else False)
wb.save(OUT); print("saved", OUT)

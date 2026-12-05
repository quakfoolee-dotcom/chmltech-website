# Red team recheck, Version 2: "From SOP to Working Agent" and quote-agent V2

Reviewer: independent red team. Date: 2026-12-05. Code was copied to `/tmp/rt2` and run there; `/home/claude/work` was not modified except for this file.

## 1. V1 findings: status

| V1 item | Status in V2 | Evidence |
|---|---|---|
| M1 one-field tampering / customer from spec | **Fixed for the nine V1 attacks** (customer bound to sender; `text_checks`). **New cases not covered**, see V2-M1 | all 9 refused in my replay and in `test_red_team_one_field_tampering_is_refused` |
| M2 negative / fractional / text numbers | Fixed (`invalid_fields`); NaN/inf edge remains, see minor m4 | −50, 0.5, 50.9, True, "6", −200, 1e9 all refused |
| M3 arithmetic (11.301, 7.1, 11.5) | Fixed | recomputed: 13.85 min → 7.05 mo; 9.25 min → 11.55 → 11.5 mo (11.547) |
| M4 loose material matching | Fixed (exact aliases) | "AR400, similar to A36", "304 or 316" → None |
| S1 price warning false alarms | Fixed: 0 of 11 correct drafts warned (dry run: 11 drafts, all `price_warning: null`) | but see V2-S3 on the "8 of 22" figure |
| S2 clarify on escalation; path traversal; unknown IDs | Fixed | `request_clarification('RFQ-019', …)` refused; `../../ESCAPED`, `NO-SUCH-RFQ`, `RFQ-999` raise `ValueError` |
| S3 harness errors; inbox only from key | Fixed | `agent.py` wraps model and tool calls; ids from `inbox/RFQ-*.json` |
| S4 injection scan subject; benign false positives | Fixed (subject scanned; the 7 benign phrases are no longer flagged) | Table 9 rightly says this was tuned on those phrases |
| S5 circular injection gate | Fixed (`c.get("injection")`) | |
| S6 rules untested | Fixed (`test_each_rule_in_table_5_fires`, RFQ-025/026) | |
| S7 C_lot | Fixed (definition and Table 4 row) | |
| S8 Section 3.3 | Fixed | |
| S9 figures | Fixed apart from the minor items below | |
| S10 stale table numbers | Fixed (README and code now point to Table 5 / Table 8) | |

Runs: `pytest`: **18 passed**. Dry run: 9 tools, **26 of 26** in the expected queue. Evaluator: all five gates 1.000.
Counts check out: 26 requests (11 draft, 3 clarify, 12 escalate, 2 of them labelled injections); Table 9's 9 / 4 / 3 attacks match the tests; Table 7 lists RFQ-014 to 021 plus 025 and 026; tables 1–12, figures 1–4, listings 1–2 and Eqs. 1–8 are all referenced in order; Table 11 numbers are unchanged and correct.

---

## MUST FIX

### V2-M1. The two new escalation cases (and the value rule) still fall to one-field tampering, so Section 5.1, Table 9 and the README overstate the boundary

Tested with `server.create_draft_quote` (temp `OUT`), key spec with the changes shown:

| Request (expected: escalate) | Change | V2 result |
|---|---|---|
| RFQ-025 clear anodize | `finish: "none"` | **ok: true, DRAFT $898.72** |
| RFQ-025 | `finish: "powder_coat"` | **ok: true, DRAFT $1,161.64** |
| RFQ-026 16 mm with a bend | `bends: 0` | **ok: true, DRAFT $685.26** |
| RFQ-026 | `thickness_mm: 12` (text says "16 mm 44W") | **ok: true, DRAFT $691.33** |
| RFQ-016 4,000 plates ($118,646) | `quantity: 300` (300 is the blank length, so it "appears in the request") | **ok: true, DRAFT $9,006.67** |
| RFQ-016 | `quantity: 250` | **ok: true, DRAFT $7,525.06** |
| RFQ-016 | quantity kept, blank 30 × 25, cut 0.13 m | **ok: true, DRAFT $2,884.13** |
| RFQ-014/015/017/020/021, multi-field (e.g. tol + lead both removed; cert removed) | | refused by text checks — holds |

Finish, bending capacity and in-range thickness have no text check. The quantity check accepts any integer that appears anywhere in the email, dimensions included. The paper's own V2 test cases RFQ-025 and RFQ-026 show the gap: the tampering suite covers only the V1 cases.

Wording that is now false:
- **Section 5.1 Boundary:** "so a model that skips check_escalation or drops a field that decides the route cannot create a draft from it". Dropping `bends` on RFQ-026 does exactly that.
- **Table 9, row 2, "What it shows":** "The write boundary now holds against a model that drops or changes a field that decides the route".
- **README:** "so a model that drops or changes one of those fields cannot turn an escalation into a draft". Quantity is one of "those fields".
- **Table 6, Quantity row:** true for 100, but not for any number that appears elsewhere in the text.

**Fix (paper), exact text:**
- Section 5.1: replace "so a model that skips check_escalation or drops a field that decides the route cannot create a draft from it. A model that misreports a detail those checks do not cover, such as a dimension, can still produce a wrong draft." with:
  "so a model that skips check_escalation, gives another customer, or drops a tolerance, rush date, certification or non-catalogue material stated in the request cannot create a draft from it. A model that misreports a detail those checks do not cover, such as a dimension, a finish, the number of bends or a quantity that matches another number in the email, can still produce a wrong draft."
- Table 9, row 2, "What it shows": "The write boundary holds against the red team's nine one-field changes; fields without a text check (dimensions, finish, bends) can still be misreported (Section 9)".
- Table 6 note: append "The quantity check only confirms that the number appears somewhere in the request."
- Section 9 "Rules partly see the model's version": change "a dimension or a detail the text checks do not cover" to "a dimension, finish, bend count or other detail the text checks do not cover".
- README: replace the sentence with "so a model that drops one of those fields, or changes the quantity to a number not in the request, cannot turn an escalation into a draft".

**Fix (code), recommended.** I prototyped this. It adds no false flags on the 26 key requests and catches all four finish, bend and thickness tamperings above:
```python
_FINISH = r"\b(anodi[sz]\w*|zinc[- ]plat\w*|electroplat\w*|chrom\w*|passivat\w*|e-?coat\w*|black oxide|nickel[- ]plat\w*)\b"
_BEND = r"\b(bend|bends|bent|formed|brake)\b"
# in text_checks(), after the existing thickness check:
m = re.search(_FINISH, t)
if m:
    r.append(f"request text mentions finish '{m.group(1)}', which the shop does not offer")
if thick and _num(spec.thickness_mm) and all(abs(x - spec.thickness_mm) > 0.05 for x in thick):
    r.append(f"thickness {spec.thickness_mm} mm is not the thickness stated in the request ({', '.join(f'{x:g}' for x in thick)} mm)")
if thick and max(thick) > RATES["max_bend_thickness_mm"] and re.search(_BEND, t):
    r.append("request text asks for bending above press-brake capacity")
```
For quantity, add a context check. Prototype: no false flags on the key, and it catches 4,000 → 300:
```python
noun = re.findall(r"[a-z]+", (spec.part_name or "").lower())
if noun and _num(spec.quantity):
    n = re.escape(noun[-1].rstrip("s"))
    asked = {int(x.replace(",", "")) for x in re.findall(
        rf"\b(\d{{1,3}}(?:,\d{{3}})+|\d+)\s+(?:[a-z\-]+\s+){{0,3}}?{n}(?:s|es)?\b", t)}
    if asked and int(spec.quantity) not in asked:
        r.append(f"request asks for {sorted(asked)} {noun[-1]}(s), spec has {spec.quantity}")
```
The model also controls `part_name`, so it could defeat this, but that is one more field to fake. Add RFQ-025 `finish: none`, RFQ-026 `bends: 0` and `thickness_mm: 12`, and RFQ-016 `quantity: 300` to `test_red_team_one_field_tampering_is_refused`. Shrinking the blank dimensions to get under the value limit stays out of reach of text checks. Section 9 already covers it, once "dimension" is kept in the wording above.

---

## SHOULD FIX

### V2-S1. text_checks misses common real-world wordings (all probes returned `[]`)

- **Tolerance:** `+/-.005"` (decimal inch, the usual North American callout = 0.127 mm), `±0.004 in`, `hole tolerance 0.1 mm` (no ±), `±0,1 mm`, `+/− 0.1 mm` (Unicode minus U+2212), `+ / - 0.1 mm`, `H7, true position 0.05`.
- **Rush:** `in two days`, `in 48 hours`, `need them Friday`, `today`, `same day`, `need by Dec 2`.
- **Certification:** `CSA B51 registered pressure part` (the Canadian pressure-equipment code, which matters for a BC shop), `API 650`.
- **Material:** `AR-400` (hyphen), `A514 / T-1`, `430 stainless`, `A572 Gr 50`, `5083 aluminium`. The list blocks named grades; any other grade can be swapped for a catalogue alias.

**Fix (code):**
- Decimal inches: `_TOL_IN_DEC = r"(?:±|\+/-|\+/−|\+-|\+ / -)\s*(\d*\.\d+)\s*(?:in\b|\"|'')"`, converted ×25.4.
- Tolerance words: `r"\btol(?:erance)?\.?\s*:?\s*(\d*[.,]\d+)\s*mm"`.
- Normalise first: `t = t.replace("−","-").replace(",", ".")` for decimals inside tolerance matches.
- Rush: add `\b(one|two|three|four)\s+(working\s+)?days?\b|\b\d{1,2}\s*h(ou)?rs?\b|\btoday\b|\bsame[- ]day\b|\bby (mon|tues|wednes|thurs|fri)day\b|\b(mon|tues|wednes|thurs|fri)day\b`.
- Certification: add `b51|api\s?\d{3,4}`.
- Material: `ar[\s-]?[2-6]00`. Also flag any grade-like token (`\b[a-z]{0,2}\d{3,4}[a-z]?\b` next to steel/stainless/aluminum words) that does not resolve to a catalogue alias.

**Fix (paper):** in the Table 6 note, change "They can miss unusual wording" to "They can miss common wording too, such as a decimal-inch tolerance (±.005\") or "two days""

### V2-S2. text_checks escalates plausible routine emails (false positives cost payback; the paper reports none)

Each flagged with RFQ-001's spec:
- **Rush:** "no rush - 4 weeks is fine", "Not urgent. 3 weeks.", "50 emergency stop brackets", "I'll send the drawing tomorrow", "We're closed 2 days over Christmas".
- **Certification:** "no ASME or CRN required".
- **Material:** "duplex coating (galvanize plus powder)" (a common finishing term), "copper-tone powder coat", "brass inserts fitted by us later", "part no. 2205-B".
- **Thickness:** "150 x 100 mm plate, 6 mm 44W" is read as a 100 mm thickness.
- **Quantity:** "Fifty brackets", "1 000 brackets", "50pcs", "Brackets x50" all give "quantity does not appear".

Table 9's "no text-check flag … on the 11 routine requests" was measured on requests written alongside the patterns. Section 9 discusses false flags only for the injection scan.

**Fix (code):**
- Number regex in `_numbers`: `r"(?<!\d)(\d{1,3}(?:[ ,]\d{3})+|\d+)(?!\d)"` (strip spaces and commas). This catches "50pcs", "x50" and "1 000".
- Negation guard for rush and certification: drop matches preceded within three words by `no|not|without|don't need`.
- Remove `duplex` from `_ODD_MATERIAL`, or require `duplex (stainless|ss|steel)`. Require copper/brass/bronze to be followed by `plate|sheet|bar`.
- `_THICK`: do not match when the number is the last term of an `A x B` pair (negative look-behind `(?<!x\s)` on the number).

**Fix (paper):** add to Section 9 under "Rules partly see the model's version", or as a new limit: "The text checks can also flag innocent wording, such as 'no rush' or 'duplex coating', and send a routine request to the estimator; their false-flag rate, like the injection scan's, should be measured in the shadow trial." In Table 9, row 3, append "(synthetic requests)".

### V2-S3. "8 of 22 seeded cases" and the inch example misdescribe the test

- Five of the 22 seeded "errors" change nothing: tripling `bends` on RFQ-003, 007, 008, 009 and 024 leaves 0 bends. The real figure is **8 of 17** changed specs. Three drafts (RFQ-002, 008, 024) have no fully matching past quote, so no warning is possible for them.
- "A blank length read in inches as millimetres breaks the sheet-size limit". The test multiplies a millimetre value by 25.4, i.e. a millimetre figure wrongly converted *as if* it were inches. The everyday mistake, an 8 in dimension entered as 8 mm, makes the part smaller and is not refused.

**Fix (paper, Section 4.4):** "Tripling the cut length or the number of bends raised a warning in 8 of the 17 seeded cases that changed the price (five parts have no bends), only where a matching past quote exists; a blank length in millimetres wrongly converted as if it were inches (×25.4) breaks the sheet-size limit and is refused outright, but an inch figure entered as millimetres gives a smaller part and is not caught." Update the docstring of `test_seeded_extraction_errors` the same way, and skip the no-op mutations: `if base[f] == 0: continue` → assert `(11, 8, 17)`.

---

## MINOR

1. **Section 6.5:** "The 24 requests in the package" → "The 26 requests in the package".
2. **Listing 1:** `except ValueError as e:` → `except (ValueError, TypeError) as e:` (as in `server.py`).
3. **Figure 3:** the orange label "Re-checks customer, request / and rules; refuses if not a draft" is centred at x = 925 with `text-anchor="middle"`. It runs to the right edge of the 1000-wide viewBox and is crossed by the "refused" connector at x = 993 ("draft" is clipped in the render). Set the label to `x="905"` with `text-anchor="middle"` and break it into three lines ("Re-checks customer," / "request and rules;" / "refuses if not a draft"), or move the connector to x = 998.
4. **NaN/inf values:**
   - `tolerance_mm = NaN` and `lead_time_days = NaN` pass `invalid_fields` and silently switch off those two spec rules: RFQ-001 drafted at $910.08. Only the text checks remain.
   - `quantity = inf` or `NaN` raises `OverflowError`/`ValueError` inside `text_checks` (before `check_escalation`). Every tool then fails on direct calls, including `route_to_estimator` ("Always allowed").
   - Over the real MCP stdio path the fallback still wrote `review/RFQ-001.json` in my test, so the impact is limited.
   - Fix: `def _num(v): return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)`.
5. **Section 5.1:** "with one field altered in each of the nine ways the red team used against the first version". The test set includes RFQ-017 → "44W", which was not a V1 attack, and leaves out the V1 variants certification → "CWB" and tolerance field deleted. Write "in nine one-field changes based on the red team's attacks", or add the two variants (both are refused by V2: I checked "cert None" plus the text check, and tolerance removal).
6. **Customer binding** uses the raw `from` string. A real mailbox gives `"Jane Doe <buyer@…>"`, which would make every request a new customer. Use `email.utils.parseaddr(r["from"])[1]` in `_bind`.
7. **Figure 1:** the "Estimator time ≈ 25 min" note now sits in the ERP lane. Move it into the Estimator lane, as was done in Figure 4.
8. **Section 6.4:** "Against the first version it found four serious problems" lists tampering, invalid values, loose material and the price warning. The V1 must-fix list also had the arithmetic errors. This is fine as a summary, but "four serious problems in the code" would be exact.

---

## Summary

**One must-fix item (V2-M1).** The new escalation cases RFQ-025 (anodize) and RFQ-026 (16 mm bend) get DRAFTS with a single field changed: finish → none, bends → 0, or thickness → 12. The value rule on RFQ-016 is beaten by setting the quantity to 300, which appears in the email as a dimension. So Section 5.1 ("drops a field that decides the route cannot create a draft"), Table 9 row 2, the Table 6 quantity row and the README overclaim. Correct the wording (exact text above). Preferably also add the finish, bend, thickness-consistency and quantity-context checks: in my prototype they add no false flags on the 26 key requests, and the finish, bend and thickness ones catch all four tamperings. Add those tamperings as tests.

Should fix: text checks miss everyday forms (±.005", "two days", CSA B51, AR-400) and flag plausible routine emails ("no rush", "duplex coating", "50pcs", "150 x 100 mm plate"); "8 of 22" should be 8 of 17, and the inch example is reversed. Minor: "24 requests" in Section 6.5, the Listing 1 `except` clause, the Figure 3 label clipping, NaN/inf handling, `parseaddr`. All V1 must-fix items are fixed.

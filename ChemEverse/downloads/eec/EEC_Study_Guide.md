# Energy Efficiency & Conservation

Graduate • ChemEverse • Chmltech Academy

# ChemEverse · Energy Efficiency & Conservation

20 graduate lessons · 40 guided hours plus 10–15 hours for the independent project.

Start with the EEC_Study_Guide.md in a Markdown reader with LaTeX math enabled. Keep the files together so drawings remain linked. The illustrated reference PDF contains the numerical comparisons, equipment views and response maps. The technical illustrations archive is also available separately from the review site.

## One lesson at a time

1. Study the mechanism, read both cases and make a prediction before checking the map. Record which meter would falsify your expectation.
2. Rework the arithmetic using the lesson sheet in EEC_Worked_Examples.xlsx. The two preset columns have editable inputs. The adjacent range tells you which values are supported. The tab-separated A and B calculation sheets can also be pasted at cell A1 in a blank sheet.
3. Open the matching notebook or run the two Python scripts with Python 3.10 or later. The scripts use the standard library. For notebooks and the capstone use a clean environment, install with `python -m pip install -r requirements.txt`, then start `jupyter lab`. The .mjs files are the browser calculation modules for reproducibility.
4. Compare the sensitivity CSV and the two-input map. Keep all other settings at A. Map values of 1 indicate the stated test was reached. Some tests flag an investigation. A pass is only meaningful in the stated model and duty range.
5. Complete the field investigation and solve the two practice sets. Try the quiz before opening EEC_Solutions.md. Feedback and full numerical work appear in the key.
6. Read EEC20_Design_Brief.md before opening either capstone year. The programme is based on synthetic examples. No data represent operating instructions, vendor guarantees or actual utility rates.

## Assessment

Quizzes and practice 20% · computational labs 30% · technical analysis 20% · capstone 30%. Retain the original values, units, code and output for your analysis. Report any failure to preserve service. A colour or trend alone cannot establish savings.

To verify the archive, use `sha256sum -c MANIFEST.sha256` in the extracted folder.

## Meter laboratory · EEC02

Reconstruct a synthetic 30-day bill from EEC02_intervals.csv. These readings are separate from the two online cases. Expect 2,880 distinct 15-minute blocks. Reject conflicting duplicates, check register continuity and recover missing kWh from consecutive register readings. Calculate average kW for each block and compare the peak with a 1,100 kW billing floor. Use CAD 18 per billed kW, CAD 0.09 per kWh and CAD 500 fixed. Explain which missing reading matters most to the demand charge. Then run `python EEC02_reconcile.py` to check your work.

## Capstone self-assessment

Open EEC20_Review_Key.md after submitting your own engineering recommendation. Keep the proposed investment screen independent of the historical guarantee test.


# EEC01 · Energy audits and service boundaries

## Where did the unmetered energy go?

- Draw nested boundaries that separate purchased energy, transferred energy and process service.
- Reconcile a meter hierarchy and distinguish an unassigned energy gap from a physical loss.
- Quantify compensating boiler and distribution effects at fixed useful heat.
- Select an independent measurement that can distinguish two explanations of an energy gap.

## Define the service before drawing the site

A food plant receives gas and electricity but sells packaged product. Its sterilizer needs a specified temperature history, its compressor maintains air pressure at the filler, and its chilled store must stay within a product temperature band. Buying less energy by shortening the sterilization hold or allowing warmer inventory changes the service. An audit begins with a production and quality record covering exactly the same period as the energy meters.

At each service write down the quantity and condition delivered. Heat at the process inlet is a useful intermediate measure for a steam-system audit. For an audit of the sterilizer, that same heat becomes an input. Some leaves with hot product, some warms the vessel and some escapes to the room. A claim about the steam system therefore needs an additional product balance before it becomes a claim about the entire plant.

![EEC01 · Energy audits and service boundaries](EEC01_equipment.svg)

Case A. Sum the two purchases for the site total. Steam is an internal transfer. Adding it again would count the same fuel twice.

## Trace each energy carrier through one boundary at a time

Walk backward from the heat user. Steam crosses the process inlet, condensate returns, and a boiler converts purchased fuel into net steam enthalpy. A separate electric feeder drives the pumps. Draw the gas meter and electricity meter on the outer boundary and place the boiler outlet inside it. Adding steam generation to fuel purchases would count energy first at the gas meter and again after conversion.

For each meter record its tag, direction, units, scaling, clock convention and physical parent. An electric feeder serving both boiler circulation and a packaging line belongs below the site meter once. A meter on a motor beneath that feeder provides useful detail. Adding both to the same level of the energy tree creates overlap. The correct cross-check compares a parent with a set of mutually exclusive branches that cover its entire load.

![EEC01 · Energy audits and service boundaries](EEC01_detail.svg)

Both systems deliver 72% of purchased fuel energy. A boiler test alone would miss the deterioration in the distribution line.

## Keep heat quantity and quality visible

A megawatt-hour and 3.6 GJ express equal energy quantities. Equal entries in a ledger do not establish that two streams can serve the same duty. A low-temperature condensate return can preheat makeup water yet be unable to sustain a higher-temperature process. Show carrier, pressure or temperature and net flow direction alongside each stream in a Sankey diagram. Draw the width on a consistent energy basis and the arrow toward the receiving boundary.

Gas billing data may use a higher heating value while a boiler test quotes efficiency on a lower heating value basis. Use a consistent conversion before multiplying. At fixed gas volume, including condensation heat increases the denominator and lowers the stated efficiency for unchanged steam output. An apparent improvement can arise simply from changing the convention between reports. Record both the heating value and the reference state used for volumetric gas readings.

![EEC01 · Energy audits and service boundaries](EEC01_study.svg)

Vary Boiler efficiency with the remaining inputs fixed at A or B. Markers show the two specified cases.

## A shared service needs a physical driver

Three lines may share a compressor that consumes electricity even while unloaded. One allocation scheme assigns cost in proportion to operating hours. Another uses metered standard air volume. They give different answers if tools have different flows or pressure requirements. Allocate identified standby losses separately when estimating the saving from closing a line. The compressor may continue running for the other two lines.

In the teaching case the common electric meter records 60 MWh. Moving the line allocation from one quarter to three quarters transfers 30 MWh between departments. The main electrical purchase and all physical equipment states can remain identical. A useful test of the accounting is to move the allocation slider through its entire range. Any change in the site residual reveals a missing complementary allocation or another inconsistency.

![From steam production to delivered heat](EEC01_principle.svg)

**Figure 4 · From steam production to delivered heat.** Distribution losses rise by 75 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Separate an accounting residual from a physical loss

A positive electric-meter residual could be transformer heating between meter locations, unmetered lighting, a different reading date or incorrect current transformer scaling. A negative residual can arise when one branch is counted twice. Assigning either residual immediately to inefficient equipment gives an apparent cause before any observation has located it. Keep the residual explicit and label its sign.

A boiler loss estimate has a different origin. With independently measured fuel and steam enthalpy flow, the difference can describe energy rejected by the boiler if storage and all other transfers are accounted for. Here efficiency is supplied as an assumption. The loss then follows by arithmetic. Closing that balance proves that the calculation is internally consistent, while a steam flow and enthalpy measurement provides a genuinely independent test.

![What changes the heat lost between boiler and process?](EEC01_decision.svg)

**Figure 5 · What changes the heat lost between boiler and process?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Keep distribution losses at or below 90 MWh. Check useful heat independently before accepting a lower input. Use the operating map to check the decision criteria.

![Operating map · Distribution losses](EEC01_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Boiler efficiency and vertically for Distribution delivery fraction. Keep distribution losses at or below 90 MWh. Check useful heat independently before accepting a lower input. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Build a test that can change the recommendation

The two boiler cases both deliver 540 MWh. The second transfers 75 MWh more across the boiler outlet and loses that increment before the process boundary. A purchase-only audit sees no change. A boiler-only performance test credits an improvement. Comparing simultaneous steam generation, delivery and return conditions shows why both observations can be true. Look for failed insulation, changes in venting or a return stream excluded from one boundary.

Prioritize the next measurement by its ability to change the decision. If the 60 MWh electrical gap is nearly constant overnight, a short synchronized logging campaign on the unmetered services may explain more than another boiler test. If it grows only with production, check feeder ratios against an independent reference over several load levels. Record what observation would rule out each candidate mechanism before committing resources to the test.

## Scope

Monthly totals assume aligned periods, one boiler, negligible inventory change and no exports or onsite generation. Technical heat losses are inferred from assumed efficiencies. An independent outlet measurement is needed to test them. A negative electrical residual invalidates the assumed meter hierarchy.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $E_m$ | Main electricity meter | MWh | main |
| $E_s$ | Shared electrical utility | MWh | shared |
| $f$ | Production share of shared utility | 1 | assigned |
| $F$ | Boiler gas on LHV basis | GJ | fuel |
| $\eta_b$ | Boiler efficiency | 1 | boiler |
| $\eta_d$ | Distribution delivery fraction | 1 | line |
| $E_g$ | Purchased gas equivalent | MWh | gas |
| $E_p$ | Total site purchases | MWh | purchase |
| $E_a$ | Electricity assigned to production | MWh | allocated |
| $E_o$ | Other assigned electricity | MWh | other |
| $R$ | Unassigned electricity | MWh | missing |
| $E_b$ | Heat at boiler outlet | MWh | steam |
| $Q_u$ | Heat delivered at process battery limit | MWh | useful |
| $L_b$ | Boiler losses | MWh | stack |
| $L_d$ | Distribution losses | MWh | network |
| $E_l$ | Assigned process energy at point of delivery | MWh | burden |
| $r$ | Electrical residual relative to main | % | fraction |

Gas receipts in GJ divided by 3.6 give MWh on an LHV basis. A distribution fraction multiplies steam energy, not fuel input.

$$
E_g=\frac{F}{3.6}
$$

Divide by 3.6 GJ per MWh. Gas and electricity remain separate purchases even when expressed in a common unit.

$$
E_p=E_m+E_g
$$

Sum the two external supply meters over one month. Exclude internal steam transfers.

$$
E_a=300+f\cdot E_s
$$

The line has a dedicated 300 MWh electric meter. Add only its allocated share of common electrical services.

$$
E_o=80+\left(1-f\right)\cdot E_s
$$

Offices consume 80 MWh directly and receive the rest of the shared electrical allocation.

$$
R=E_m-E_a-E_o
$$

A negative residual indicates inconsistent readings, boundaries or timing. Do not interpret it as generation.

$$
E_b=E_g\cdot \eta_b
$$

Apply the efficiency on the same lower heating value basis as the fuel meter.

$$
Q_u=E_b\cdot \eta_d
$$

The battery limit is the physical boundary of the process. Measure heat net of return enthalpy.

$$
L_b=E_g-E_b
$$

Group stack, radiation and other boiler losses at the selected boundary.

$$
L_d=E_b-Q_u
$$

Count heat lost in the supply and return network once.

$$
E_l=E_a+Q_u
$$

Combine delivered process heat and assigned electrical input for allocation only. Their downstream conversion efficiencies differ.

$$
r=\frac{100\cdot R}{E_m}
$$

Normalize by electricity alone so that a large gas purchase cannot conceal an electrical meter gap.

## Derivation

### Remove the internal transfer

Let $G$ be gas input in MWh and $B$ the net boiler output. The boiler ledger gives $G=B+L_b$ and the network gives $B=Q_u+L_d$. Add the two and cancel $B$ to obtain $G=Q_u+L_b+L_d$. This cancellation is why internal steam does not appear among external purchases.

### Combine sequential efficiencies

Write $B=\eta_bG$ and $Q_u=\eta_d B$. Substitution gives $Q_u=G\eta_b\eta_d$. The network loses $G\eta_b(1-\eta_d)$, because only boiler output enters the pipes. Multiplying the network loss fraction by gas input would expose the boiler losses to a second loss process.

### Prove allocation invariance

Sum the production and office ledgers. The common terms satisfy $fE_s+(1-f)E_s=E_s$. The electrical residual is therefore $R=E_m-300-80-E_s$ in MWh. Differentiating with respect to the allocation fraction gives zero even when individual departmental totals change considerably.

## Go deeper

### Compare proposals at constant service

Solving for purchases gives $G=Q_u/(\eta_b\eta_d)$. At fixed 540 MWh delivery, a 90% boiler with an intact 90% network requires 666.67 MWh. Relative to 750 MWh, the potential saving is 83.33 MWh. A degraded 80% network returns purchases to 750 MWh. Fixed input and fixed service answer different design questions.

### Restore an inventory term

For a hot-water store inside the distribution boundary, $B=Q_u+L_d+\Delta U$. Suppose 600 MWh enters, 540 MWh leaves for service and inventory rises by 25 MWh. Only 35 MWh is unaccounted for by service and storage. Treating the full 60 MWh as pipe loss would overstate the loss by 25 MWh.

### Test the electrical gap against instrument uncertainty

For independent standard uncertainties of 5, 3, 1 and 1 MWh on the main and three branch meters, the residual standard uncertainty is $\sqrt{25+9+1+1}=6$ MWh. The 60 MWh difference is ten such units. Investigate topology and bias before assuming ordinary random noise. Common calibration errors require a covariance calculation.

## Initial audit

The packaging line and offices share electrical utilities. Gas supplies one process steam network. Audit a month with no net inventory change.

- Main electricity meter  $E_m=500\,\text{MWh}$
- Shared electrical utility  $E_s=60\,\text{MWh}$
- Production share of shared utility  $f=0.25$
- Boiler gas on LHV basis  $F=2700\,\text{GJ}$
- Boiler efficiency  $\eta_b=0.8$
- Distribution delivery fraction  $\eta_d=0.9$

### Purchased gas equivalent

Divide by 3.6 GJ per MWh. Gas and electricity remain separate purchases even when expressed in a common unit.

$$
E_g=\frac{F}{3.6}
$$

$$
E_g\approx \frac{2700}{3.6}
$$

$$
E_g\approx 750\,\text{MWh}
$$

### Total site purchases

Sum the two external supply meters over one month. Exclude internal steam transfers.

$$
E_p=E_m+E_g
$$

$$
E_p\approx 500+750
$$

$$
E_p\approx 1250\,\text{MWh}
$$

### Electricity assigned to production

The line has a dedicated 300 MWh electric meter. Add only its allocated share of common electrical services.

$$
E_a=300+f\cdot E_s
$$

$$
E_a\approx 300+0.25\times 60
$$

$$
E_a\approx 315\,\text{MWh}
$$

### Other assigned electricity

Offices consume 80 MWh directly and receive the rest of the shared electrical allocation.

$$
E_o=80+\left(1-f\right)\cdot E_s
$$

$$
E_o\approx 80+\left(1-0.25\right)\times 60
$$

$$
E_o\approx 125\,\text{MWh}
$$

### Unassigned electricity

A negative residual indicates inconsistent readings, boundaries or timing. Do not interpret it as generation.

$$
R=E_m-E_a-E_o
$$

$$
R\approx 500-315-125
$$

$$
R\approx 60\,\text{MWh}
$$

### Heat at boiler outlet

Apply the efficiency on the same lower heating value basis as the fuel meter.

$$
E_b=E_g\cdot \eta_b
$$

$$
E_b\approx 750\times 0.8
$$

$$
E_b\approx 600\,\text{MWh}
$$

### Heat delivered at process battery limit

The battery limit is the physical boundary of the process. Measure heat net of return enthalpy.

$$
Q_u=E_b\cdot \eta_d
$$

$$
Q_u\approx 600\times 0.9
$$

$$
Q_u\approx 540\,\text{MWh}
$$

### Boiler losses

Group stack, radiation and other boiler losses at the selected boundary.

$$
L_b=E_g-E_b
$$

$$
L_b\approx 750-600
$$

$$
L_b\approx 150\,\text{MWh}
$$

### Distribution losses

Count heat lost in the supply and return network once.

$$
L_d=E_b-Q_u
$$

$$
L_d\approx 600-540
$$

$$
L_d\approx 60\,\text{MWh}
$$

### Assigned process energy at point of delivery

Combine delivered process heat and assigned electrical input for allocation only. Their downstream conversion efficiencies differ.

$$
E_l=E_a+Q_u
$$

$$
E_l\approx 315+540
$$

$$
E_l\approx 855\,\text{MWh}
$$

### Electrical residual relative to main

Normalize by electricity alone so that a large gas purchase cannot conceal an electrical meter gap.

$$
r=\frac{100\cdot R}{E_m}
$$

$$
r\approx \frac{100\times 60}{500}
$$

$$
r\approx 12\,\text{\%}
$$

A boiler delivering 600 MWh supplies 540 MWh to the process. The main meter exceeds electrical allocations by 60 MWh, or 12%. Investigate this residual separately from thermal losses.

## Improved boiler, degraded distribution

The boiler test improves to 90%, while the measured steam delivery fraction falls to 80%. Production receives a larger share of common electric costs.

- Main electricity meter  $E_m=500\,\text{MWh}$
- Shared electrical utility  $E_s=60\,\text{MWh}$
- Production share of shared utility  $f=0.75$
- Boiler gas on LHV basis  $F=2700\,\text{GJ}$
- Boiler efficiency  $\eta_b=0.9$
- Distribution delivery fraction  $\eta_d=0.8$

### Purchased gas equivalent

Divide by 3.6 GJ per MWh. Gas and electricity remain separate purchases even when expressed in a common unit.

$$
E_g=\frac{F}{3.6}
$$

$$
E_g\approx \frac{2700}{3.6}
$$

$$
E_g\approx 750\,\text{MWh}
$$

### Total site purchases

Sum the two external supply meters over one month. Exclude internal steam transfers.

$$
E_p=E_m+E_g
$$

$$
E_p\approx 500+750
$$

$$
E_p\approx 1250\,\text{MWh}
$$

### Electricity assigned to production

The line has a dedicated 300 MWh electric meter. Add only its allocated share of common electrical services.

$$
E_a=300+f\cdot E_s
$$

$$
E_a\approx 300+0.75\times 60
$$

$$
E_a\approx 345\,\text{MWh}
$$

### Other assigned electricity

Offices consume 80 MWh directly and receive the rest of the shared electrical allocation.

$$
E_o=80+\left(1-f\right)\cdot E_s
$$

$$
E_o\approx 80+\left(1-0.75\right)\times 60
$$

$$
E_o\approx 95\,\text{MWh}
$$

### Unassigned electricity

A negative residual indicates inconsistent readings, boundaries or timing. Do not interpret it as generation.

$$
R=E_m-E_a-E_o
$$

$$
R\approx 500-345-95
$$

$$
R\approx 60\,\text{MWh}
$$

### Heat at boiler outlet

Apply the efficiency on the same lower heating value basis as the fuel meter.

$$
E_b=E_g\cdot \eta_b
$$

$$
E_b\approx 750\times 0.9
$$

$$
E_b\approx 675\,\text{MWh}
$$

### Heat delivered at process battery limit

The battery limit is the physical boundary of the process. Measure heat net of return enthalpy.

$$
Q_u=E_b\cdot \eta_d
$$

$$
Q_u\approx 675\times 0.8
$$

$$
Q_u\approx 540\,\text{MWh}
$$

### Boiler losses

Group stack, radiation and other boiler losses at the selected boundary.

$$
L_b=E_g-E_b
$$

$$
L_b\approx 750-675
$$

$$
L_b\approx 75\,\text{MWh}
$$

### Distribution losses

Count heat lost in the supply and return network once.

$$
L_d=E_b-Q_u
$$

$$
L_d\approx 675-540
$$

$$
L_d\approx 135\,\text{MWh}
$$

### Assigned process energy at point of delivery

Combine delivered process heat and assigned electrical input for allocation only. Their downstream conversion efficiencies differ.

$$
E_l=E_a+Q_u
$$

$$
E_l\approx 345+540
$$

$$
E_l\approx 885\,\text{MWh}
$$

### Electrical residual relative to main

Normalize by electricity alone so that a large gas purchase cannot conceal an electrical meter gap.

$$
r=\frac{100\cdot R}{E_m}
$$

$$
r\approx \frac{100\times 60}{500}
$$

$$
r\approx 12\,\text{\%}
$$

Useful heat remains 540 MWh at unchanged gas input. Distribution losses rise from 60 to 135 MWh, cancelling the boiler gain. The 30 MWh increase in assigned line electricity reflects allocation alone. Neither change explains the electrical residual.

## Plant Reality

### The meter gap survives a boiler upgrade

An energy manager sees identical useful heating and lower total boiler losses after replacing a burner. The finance ledger still shows the original site purchases. A second dispute concerns which department owns the shared cooling plant. Sketch the electrical and steam balances separately before changing any efficiency factor.

Boiler efficiency determines how much fuel reaches the steam main. Delivery efficiency determines how much of that steam duty reaches the user. Moving an accounting boundary changes an allocated load without changing a utility reading. Neither a revised allocation nor lower total boiler losses closes an electrical meter discrepancy.

Reconcile the field readings · Case B

### Heat at boiler outlet

Apply the efficiency on the same lower heating value basis as the fuel meter.

$$
E_b=E_g\cdot \eta_b
$$

$$
E_b\approx 750\times 0.9
$$

$$
E_b\approx 675\,\text{MWh}
$$

### Heat delivered at process battery limit

The battery limit is the physical boundary of the process. Measure heat net of return enthalpy.

$$
Q_u=E_b\cdot \eta_d
$$

$$
Q_u\approx 675\times 0.8
$$

$$
Q_u\approx 540\,\text{MWh}
$$

### Distribution losses

Count heat lost in the supply and return network once.

$$
L_d=E_b-Q_u
$$

$$
L_d\approx 675-540
$$

$$
L_d\approx 135\,\text{MWh}
$$

### Unassigned electricity

A negative residual indicates inconsistent readings, boundaries or timing. Do not interpret it as generation.

$$
R=E_m-E_a-E_o
$$

$$
R\approx 500-345-95
$$

$$
R\approx 60\,\text{MWh}
$$

### What to measure

Align main and branch readings to one billing cutoff. Trend steam flow with pressure and enthalpy at dispatch and receipt. A growing difference in steam duty with steady fuel points toward a distribution problem. Check whether a shared cooling circuit was already included in a departmental register.

### Operating decision

The new boiler loses 75 MWh less within its boundary and loses 75 MWh more downstream. Credit no fuel saving at the same 540 MWh service. The separate 60 MWh electrical gap justifies a temporary meter at the remaining feeder. Require uncertainty bounds on that residual before assigning responsibility.

## Lab

Reconcile utility purchases against useful service and calculated losses. Move a shared load across the audit boundary.

Keep distribution losses at or below 90 MWh. Check useful heat independently before accepting a lower input.

Submit a marked meter tree and the next measurement that would best explain the residual.

## Check your reasoning

### What continuous missing load would explain the gap?

A 60 MWh monthly residual appears in a 30-day month.

Convert 60 MWh to 60,000 kWh. Divide by 720 hours to obtain 83.33 kW. A continuously running 50 kW service explains only 36 MWh. Another 24 MWh remains to locate.

### How much could be claimed by changing the allocation back to 25%?

Production receives 75% of a shared 60 MWh service. Its standalone meter reads 300 MWh.

The reported production figure falls from 345 to 315 MWh. Offices rise by exactly 30 MWh. The site still purchases 500 MWh, so the physical saving is zero.

### What delivery efficiency does the process measurement imply?

A process receives 540 MWh from 750 MWh of gas after an independent boiler test gives 90% efficiency.

Boiler output is 675 MWh. Divide 540 by 675 to obtain 0.80. The 135 MWh gap belongs to the distribution boundary only if return enthalpy, inventory and other users have been accounted for.

### Will reduced boiler output keep the steam main inside its loss allowance?

Start from case A. Set Boiler efficiency = 0.74, Distribution delivery fraction = 0.79. Keep distribution losses at or below 90 MWh. Check useful heat independently before accepting a lower input.

### Purchased gas equivalent

Divide by 3.6 GJ per MWh. Gas and electricity remain separate purchases even when expressed in a common unit.

$$
E_g=\frac{F}{3.6}
$$

$$
E_g\approx \frac{2700}{3.6}
$$

$$
E_g\approx 750\,\text{MWh}
$$

### Heat at boiler outlet

Apply the efficiency on the same lower heating value basis as the fuel meter.

$$
E_b=E_g\cdot \eta_b
$$

$$
E_b\approx 750\times 0.74
$$

$$
E_b\approx 555\,\text{MWh}
$$

### Heat delivered at process battery limit

The battery limit is the physical boundary of the process. Measure heat net of return enthalpy.

$$
Q_u=E_b\cdot \eta_d
$$

$$
Q_u\approx 555\times 0.79
$$

$$
Q_u\approx 438.45\,\text{MWh}
$$

### Distribution losses

Count heat lost in the supply and return network once.

$$
L_d=E_b-Q_u
$$

$$
L_d\approx 555-438.45
$$

$$
L_d\approx 116.55\,\text{MWh}
$$

Distribution losses = 116.55 MWh. Heat delivered at process battery limit = 438.45 MWh. The selected test fails. Distribution exceeds the allowance by 26.55 MWh. Only 438.45 MWh reaches the user. Check the 540 MWh service requirement before treating lower boiler output as an improvement.

### Does higher delivered heat prove a reduction in fuel use?

Start from case B. Set Boiler efficiency = 0.88, Distribution delivery fraction = 0.93. Keep distribution losses at or below 90 MWh. Check useful heat independently before accepting a lower input.

### Purchased gas equivalent

Divide by 3.6 GJ per MWh. Gas and electricity remain separate purchases even when expressed in a common unit.

$$
E_g=\frac{F}{3.6}
$$

$$
E_g\approx \frac{2700}{3.6}
$$

$$
E_g\approx 750\,\text{MWh}
$$

### Heat at boiler outlet

Apply the efficiency on the same lower heating value basis as the fuel meter.

$$
E_b=E_g\cdot \eta_b
$$

$$
E_b\approx 750\times 0.88
$$

$$
E_b\approx 660\,\text{MWh}
$$

### Heat delivered at process battery limit

The battery limit is the physical boundary of the process. Measure heat net of return enthalpy.

$$
Q_u=E_b\cdot \eta_d
$$

$$
Q_u\approx 660\times 0.93
$$

$$
Q_u\approx 613.8\,\text{MWh}
$$

### Distribution losses

Count heat lost in the supply and return network once.

$$
L_d=E_b-Q_u
$$

$$
L_d\approx 660-613.8
$$

$$
L_d\approx 46.2\,\text{MWh}
$$

Distribution losses = 46.2 MWh. Heat delivered at process battery limit = 613.8 MWh. The selected test passes. The 46.2 MWh distribution loss fits the allowance, but the user receives 613.8 MWh. Normalize input to the same useful heat before making a fuel claim.

**Pitfall** · Add generated steam to purchased gas.

Steam is an internal conversion. Cancel it when consolidating the boiler and process balances.

**Pitfall** · Allocate every unassigned MWh to losses.

A measurement gap can reflect a clock, ratio or topology problem. Investigate with coincident readings.

**Pitfall** · Rank opportunities by carrier energy alone.

Temperature grade, minimum quality and operating hours constrain what energy can actually be displaced.

### Predict the map trial

Keep all case A settings except Boiler efficiency = 0.9 and Distribution delivery fraction = 0.75. How will Distribution losses change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Boiler efficiency set to 0.65. Keep the other inputs fixed. Find Distribution losses (MWh).

1.2 · Use case A with Boiler efficiency set to 0.72. Keep the other inputs fixed. Find Distribution losses (MWh).

1.3 · Use case A with Boiler efficiency set to 0.79. Keep the other inputs fixed. Find Distribution losses (MWh).

1.4 · Use case A with Boiler efficiency set to 0.88. Keep the other inputs fixed. Find Distribution losses (MWh).

1.5 · Use case A with Boiler efficiency set to 0.95. Keep the other inputs fixed. Find Distribution losses (MWh).

## Practice 2

2.1 · Use case B with Distribution delivery fraction set to 0.7. Keep the other inputs fixed. Find Heat delivered at process battery limit (MWh).

2.2 · Use case B with Distribution delivery fraction set to 0.77. Keep the other inputs fixed. Find Heat delivered at process battery limit (MWh).

2.3 · Use case B with Distribution delivery fraction set to 0.85. Keep the other inputs fixed. Find Heat delivered at process battery limit (MWh).

2.4 · Use case B with Distribution delivery fraction set to 0.93. Keep the other inputs fixed. Find Heat delivered at process battery limit (MWh).

2.5 · Use case B with Distribution delivery fraction set to 1. Keep the other inputs fixed. Find Heat delivered at process battery limit (MWh).

## Knowledge check

1. Which reading independently checks inferred network performance?

- A. The boiler nameplate efficiency
- B. The accounting allocation percentage
- C. A duplicate gas invoice
- D. Net heat flow at the process boundary

2. Which change leaves site energy physically unchanged?

- A. Increasing a real standby load
- B. Reassigning a shared service between departments
- C. Exporting process heat in place of purchased cooling with lower pump use
- D. Charging a previously empty store from the grid

3. Why can a branch sum exceed the incoming meter?

- A. A department received a smaller share while its neighbour received the balance
- B. An unmetered light was switched on
- C. One feeder and its downstream motor were added together
- D. The gas heat value rose

4. What would make a monthly delivery gap overstate actual heat loss?

- A. Identical opening and closing inventory
- B. An unchanged allocation rule
- C. A fall in thermal inventory
- D. A rise in thermal inventory

5. Given Production share of shared utility = 0.6, Shared electrical utility = 105 MWh, find Electricity assigned to production.

- A. 363 MWh
- B. 300.0057 MWh
- C. 405 MWh
- D. 237 MWh

6. Given Purchased gas equivalent = 944.44444444 MWh, Boiler efficiency = 0.71, find Heat at boiler outlet.

- A. 670.5556 MWh
- B. 387.1454 MWh
- C. 1330.203 MWh
- D. 944.4444 MWh

7. Given Heat at boiler outlet = 810 MWh, Heat delivered at process battery limit = 680.4 MWh, find Distribution losses.

- A. 1490.4 MWh
- B. 129.6 MWh
- C. 809 MWh
- D. -679.4 MWh

8. Given Unassigned electricity = -20 MWh, Main electricity meter = 430 MWh, find Electrical residual relative to main.

- A. -2.68535 %
- B. -8.05605 %
- C. -4.651163 %
- D. 0.2325581 %

## Research extension

Construct an hourly ledger for a site with a boiler, thermal store and two electrical submeters. Inject either a time shift or a scale error. Test whether daily aggregation hides the disturbance and specify an independent reading that would distinguish the alternatives.

## References

- [US Dept. of Energy • Metering in Federal Buildings](https://www.energy.gov/cmei/femp/metering-federal-buildings)
- [US Dept. of Energy • Improving Steam System Performance](https://www.energy.gov/sites/prod/files/2014/05/f15/steamsourcebook.pdf)

# EEC02 · Interval data and utility tariffs

## Why does a short event change a monthly bill?

- Convert interval energy into a demand profile on a defined billing clock.
- Reconstruct energy, demand and fixed monthly charges from a load event.
- Locate the point where a ratchet prevents additional bill savings.
- Distinguish a change in start timing from a change in electrical service.

## Establish what the meter integrates

A production line draws an extra 600 kW while heating equipment comes online. The demand recorder integrates that pulse along with all coincident loads. A ten-minute event adds 100 kWh to the monthly energy register. Whether it adds 400 kW or 200 kW to the largest quarter-hour average depends on where the pulse falls relative to the meter clock.

A historian may store an instantaneous sample, a running average, the energy since the last poll or a cumulative register. Establish which quantity is being read before doing arithmetic. For a cumulative register, subtract consecutive valid readings. For a block energy channel, sum the records directly. For block-average power, multiply by the actual block duration before summing. The engineering units and a known operating event provide independent checks on the interpretation.

![EEC02 · Interval data and utility tariffs](EEC02_equipment.svg)

The orange line separates two meter intervals. The motor uses the same energy in A and B, but the tariff charges for the highest interval average.

## Find the actual demand window

A fixed-block meter groups one day into disjoint windows. A rolling meter may instead recompute a trailing average every few minutes. A schedule that splits one start evenly across a fixed boundary can look quite different to a rolling meter whose window captures the entire start. Obtain the service agreement and the meter configuration before using a schedule shift as an investment benefit.

At the billing point, peaks from different lines add only when they overlap. A conveyor may reach its individual maximum before a separate process heater starts. Summing individual maxima produces an upper bound that can exceed the actual coincident demand. Rebuild the total by aligning the channels and then locate its maximum. Record the start and end times of the highest few blocks so that a control proposal can be tested against the next peak as well.

![EEC02 · Interval data and utility tariffs](EEC02_detail.svg)

Moving the event saves CAD 3,600 on demand. The energy component remains CAD 36,009 in both cases.

## Reconstruct a bill in layers

First rebuild energy use within each applicable rate period. A single rate in this exercise isolates the role of demand. In a time-of-use contract, a batch moved between periods retains its energy but changes its energy cost. Apply the energy charge to integrated quantities. Next identify the highest eligible demand reading, compare it with any billing minimum and apply the unit price in CAD per billable kW.

The teaching tariff represents prior demand history with one supplied ratchet floor. A reduction below that floor buys no further demand relief this month. A new excessive demand can also raise future floors if the service agreement includes such a provision. Evaluate the full historical rule before multiplying a one-month saving by twelve. A fixed charge remains in both comparative bills and cancels from the incremental decision unless the service class changes.

![EEC02 · Interval data and utility tariffs](EEC02_study.svg)

Vary Extra start-up demand with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Audit time as carefully as energy

Use a continuous time axis to detect missing samples, then assign each interval to its local billing label. Record whether the timestamp identifies the beginning or end. A daylight-saving transition can create duplicated wall-clock labels or leave an hour absent while the meter is functioning correctly. Verify the offset before deleting an apparent duplicate. An ordinary 24-hour day has 96 quarter-hours, but the applicable settlement clock determines the count on a transition day.

A gap in an otherwise smooth period can be bounded from plant operation records. A gap during startup can conceal the very block setting the bill. The cumulative register may recover total energy across the gap, while many different profiles remain compatible with that energy. Preserve the uncertainty in the reconstructed peak. Flag estimated and corrected records separately so that a later reviewer can reproduce the raw and edited bills.

![An equal pulse can set a different peak](EEC02_principle.svg)

**Figure 4 · An equal pulse can set a different peak.** Total monthly bill falls by 3,600 CAD from A to B. The last column gives B minus A. Differences use unrounded values.

## Understand why the cost response has corners

As a short start moves across two blocks, one average rises while the other falls. The greater of the two determines the event contribution. The response therefore has a corner where both average demands coincide. A third competing peak or a ratchet can flatten the central region. Shifting an additional minute can then have zero marginal demand value.

A realistic process imposes a timing tolerance. If a nominally balanced start drifts by a minute, a 600 kW pulse moves 10 kWh between the blocks. Distributed over 0.25 hour that raises one average by 40 kW. At the assumed demand rate, a single such event can cost another 720 CAD if it sets the month’s maximum. A robust operating plan considers repeated starts and clock drift rather than the best attainable split.

![What changes the monthly bill?](EEC02_decision.svg)

**Figure 5 · What changes the monthly bill?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Keep this illustrative monthly bill within CAD 58,000 under the fixed interval tariff.

![Operating map · Total monthly bill](EEC02_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Extra start-up demand and vertically for Start-up duration. Keep this illustrative monthly bill within CAD 58,000 under the fixed interval tariff. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Separate the bill from the equipment limit

A block average describes one settlement quantity. Motors, cables and converters respond to actual current and duration. The full coincident draw during either pulse remains 1,500 kW in the simplified case. Moving a pulse across the meter boundary does nothing to reduce the instantaneous demand on those components. Examine fast records separately for equipment performance and service requirements.

When reviewing a proposed change, retain the unmodified production schedule, the revised start log and the resulting energy totals. Confirm that the same number of batches finished and quality checks passed. Report each of energy, maximum block demand and cost. If only demand cost falls, classify the improvement as tariff management. An avoided energy claim would need a physical reduction on the integrated meter.

## Scope

The synthetic tariff uses fixed non-overlapping 15-minute averages, one monthly demand maximum and a supplied ratchet floor. All other intervals are unchanged. Check tariff definitions, clock offsets, coincident charges and future ratchet periods before valuing any shift.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P_s$ | Extra start-up demand | kW | boost |
| $t_s$ | Start-up duration | min | minutes |
| $f$ | Fraction of pulse in first block | 1 | overlap |
| $c_d$ | Monthly demand price | CAD/kW | rate |
| $P_r$ | Prior demand ratchet floor | kW | prior |
| $c_e$ | Energy price | CAD/MWh | price |
| $E_s$ | Extra start energy | kWh | added |
| $P_1$ | First 15-minute average | kW | first |
| $P_2$ | Second 15-minute average | kW | second |
| $P_m$ | Largest monthly block average | kW | peak |
| $P_b$ | Billable demand | kW | billed |
| $C_e$ | Monthly energy charge | CAD | energy |
| $C_d$ | Monthly demand charge | CAD | demand |
| $C$ | Total monthly bill | CAD | bill |
| $C_s$ | Incremental cost of the pulse | CAD | extra |

Convert minutes to hours before multiplying by kW. Divide the resulting kWh by 0.25 h to recover a block demand in kW.

$$
E_s=\frac{P_s\cdot t_s}{60}
$$

Divide minutes by 60 to express the single rectangular pulse in hours.

$$
P_1=900+\frac{E_s\cdot f}{0.25}
$$

Base load in both blocks is 900 kW. Spread the first part of the pulse over a quarter-hour.

$$
P_2=900+\frac{E_s\cdot \left(1-f\right)}{0.25}
$$

The second block receives the remaining energy.

$$
P_m=\max\left(1000,\max\left(P_1,P_2\right)\right)
$$

Another 15-minute block in the month independently sets 1,000 kW.

$$
P_b=\max\left(P_r,P_m\right)
$$

Apply the illustrative ratchet as a fixed minimum for this month.

$$
C_e=\left(400+\frac{E_s}{1000}\right)\cdot c_e
$$

Base monthly energy is 400 MWh before the pulse. Convert kWh to MWh once.

$$
C_d=P_b\cdot c_d
$$

Use the highest applicable demand. The price is per kW for this billing month.

$$
C=C_e+C_d+500
$$

Add the fixed 500 CAD monthly fee. Exclude tax and other riders.

$$
C_s=\frac{E_s\cdot c_e}{1000}+\left(P_b-\max\left(1000,P_r\right)\right)\cdot c_d
$$

Subtract the bill under the same tariff without this pulse.

## Derivation

### Integrate a pulse over one block

Average power is $\bar P=(1/T)\int_0^T P(t)\,dt$. For a constant base and an increment present for a fraction $f$ of the event duration, the added block energy is $fP_s t_s/60$ kWh when $t_s$ is in minutes. Divide by $T=0.25$ h to obtain the block increment.

### Minimize the larger interval

The two added averages share the factor $E_s/T$. Their largest fraction is $\max(f,1-f)=0.5+\lvert f-0.5\rvert$. This quantity is smallest at an equal split. The existing monthly maximum and the ratchet then impose a lower bound on the billed result.

### Subtract the no-event bill

Let $D_0$ denote the higher of the ratchet and the independent peak. The base fee and the original 400 MWh cancel. The extra payment is $\Delta C=c_e E_s/1000+c_d(P_b-D_0)$. The factor 1,000 converts kWh to MWh for the quoted energy price.

## Go deeper

### Bound an unobserved demand peak

Two missing adjacent quarter-hours contain a combined 600 kWh. Their combined half-hour average is 1,200 kW, so at least one block reached that level. If each must draw at least 900 kW, the smaller block used at least 225 kWh. The other could then reach 375 kWh or 1,500 kW. Energy closure alone leaves a 300 kW demand range.

### Distinguish rolling and fixed demand

With a ten-minute event and a continuously sliding fifteen-minute window, there is a five-minute range of window starts that captures the entire pulse. The maximum remains 1,300 kW even when the fixed blocks show 1,100 kW. A discrete rolling calculation requires checking the actual update times.

### Estimate timing sensitivity

While one block sets demand above the floor, moving one minute of the event changes its average by $P_s/15$ kW. At 600 kW this is 40 kW per minute. A proposed controller with two minutes of uncertainty should be evaluated over a band spanning up to 80 kW above the best split.

## Start within a billing block

One monthly start adds 600 kW for ten minutes wholly within one 15-minute interval. Other starts stay below the independent monthly peak.

- Extra start-up demand  $P_s=600\,\text{kW}$
- Start-up duration  $t_s=10\,\text{min}$
- Fraction of pulse in first block  $f=1$
- Monthly demand price  $c_d=18\,\text{CAD/kW}$
- Prior demand ratchet floor  $P_r=1100\,\text{kW}$
- Energy price  $c_e=90\,\text{CAD/MWh}$

### Extra start energy

Divide minutes by 60 to express the single rectangular pulse in hours.

$$
E_s=\frac{P_s\cdot t_s}{60}
$$

$$
E_s\approx \frac{600\times 10}{60}
$$

$$
E_s\approx 100\,\text{kWh}
$$

### First 15-minute average

Base load in both blocks is 900 kW. Spread the first part of the pulse over a quarter-hour.

$$
P_1=900+\frac{E_s\cdot f}{0.25}
$$

$$
P_1\approx 900+\frac{100\times 1}{0.25}
$$

$$
P_1\approx 1300\,\text{kW}
$$

### Second 15-minute average

The second block receives the remaining energy.

$$
P_2=900+\frac{E_s\cdot \left(1-f\right)}{0.25}
$$

$$
P_2\approx 900+\frac{100\times \left(1-1\right)}{0.25}
$$

$$
P_2\approx 900\,\text{kW}
$$

### Largest monthly block average

Another 15-minute block in the month independently sets 1,000 kW.

$$
P_m=\max\left(1000,\max\left(P_1,P_2\right)\right)
$$

$$
P_m\approx \max\left(1000,\max\left(1300,900\right)\right)
$$

$$
P_m\approx 1300\,\text{kW}
$$

### Billable demand

Apply the illustrative ratchet as a fixed minimum for this month.

$$
P_b=\max\left(P_r,P_m\right)
$$

$$
P_b\approx \max\left(1100,1300\right)
$$

$$
P_b\approx 1300\,\text{kW}
$$

### Monthly energy charge

Base monthly energy is 400 MWh before the pulse. Convert kWh to MWh once.

$$
C_e=\left(400+\frac{E_s}{1000}\right)\cdot c_e
$$

$$
C_e\approx \left(400+\frac{100}{1000}\right)\times 90
$$

$$
C_e\approx 36009\,\text{CAD}
$$

### Monthly demand charge

Use the highest applicable demand. The price is per kW for this billing month.

$$
C_d=P_b\cdot c_d
$$

$$
C_d\approx 1300\times 18
$$

$$
C_d\approx 23400\,\text{CAD}
$$

### Total monthly bill

Add the fixed 500 CAD monthly fee. Exclude tax and other riders.

$$
C=C_e+C_d+500
$$

$$
C\approx 36009+23400+500
$$

$$
C\approx 59909\,\text{CAD}
$$

### Incremental cost of the pulse

Subtract the bill under the same tariff without this pulse.

$$
C_s=\frac{E_s\cdot c_e}{1000}+\left(P_b-\max\left(1000,P_r\right)\right)\cdot c_d
$$

$$
C_s\approx \frac{100\times 90}{1000}+\left(1300-\max\left(1000,1100\right)\right)\times 18
$$

$$
C_s\approx 3609\,\text{CAD}
$$

The first block reaches 1,300 kW. Just 100 kWh costs 9 CAD in energy but adds 3,600 CAD in demand above the 1,100 kW floor. The bill reaches 59,909 CAD.

## Start straddles two blocks

The same start occurs five minutes before a fixed block boundary with the other five minutes in the next block.

- Extra start-up demand  $P_s=600\,\text{kW}$
- Start-up duration  $t_s=10\,\text{min}$
- Fraction of pulse in first block  $f=0.5$
- Monthly demand price  $c_d=18\,\text{CAD/kW}$
- Prior demand ratchet floor  $P_r=1100\,\text{kW}$
- Energy price  $c_e=90\,\text{CAD/MWh}$

### Extra start energy

Divide minutes by 60 to express the single rectangular pulse in hours.

$$
E_s=\frac{P_s\cdot t_s}{60}
$$

$$
E_s\approx \frac{600\times 10}{60}
$$

$$
E_s\approx 100\,\text{kWh}
$$

### First 15-minute average

Base load in both blocks is 900 kW. Spread the first part of the pulse over a quarter-hour.

$$
P_1=900+\frac{E_s\cdot f}{0.25}
$$

$$
P_1\approx 900+\frac{100\times 0.5}{0.25}
$$

$$
P_1\approx 1100\,\text{kW}
$$

### Second 15-minute average

The second block receives the remaining energy.

$$
P_2=900+\frac{E_s\cdot \left(1-f\right)}{0.25}
$$

$$
P_2\approx 900+\frac{100\times \left(1-0.5\right)}{0.25}
$$

$$
P_2\approx 1100\,\text{kW}
$$

### Largest monthly block average

Another 15-minute block in the month independently sets 1,000 kW.

$$
P_m=\max\left(1000,\max\left(P_1,P_2\right)\right)
$$

$$
P_m\approx \max\left(1000,\max\left(1100,1100\right)\right)
$$

$$
P_m\approx 1100\,\text{kW}
$$

### Billable demand

Apply the illustrative ratchet as a fixed minimum for this month.

$$
P_b=\max\left(P_r,P_m\right)
$$

$$
P_b\approx \max\left(1100,1100\right)
$$

$$
P_b\approx 1100\,\text{kW}
$$

### Monthly energy charge

Base monthly energy is 400 MWh before the pulse. Convert kWh to MWh once.

$$
C_e=\left(400+\frac{E_s}{1000}\right)\cdot c_e
$$

$$
C_e\approx \left(400+\frac{100}{1000}\right)\times 90
$$

$$
C_e\approx 36009\,\text{CAD}
$$

### Monthly demand charge

Use the highest applicable demand. The price is per kW for this billing month.

$$
C_d=P_b\cdot c_d
$$

$$
C_d\approx 1100\times 18
$$

$$
C_d\approx 19800\,\text{CAD}
$$

### Total monthly bill

Add the fixed 500 CAD monthly fee. Exclude tax and other riders.

$$
C=C_e+C_d+500
$$

$$
C\approx 36009+19800+500
$$

$$
C\approx 56309\,\text{CAD}
$$

### Incremental cost of the pulse

Subtract the bill under the same tariff without this pulse.

$$
C_s=\frac{E_s\cdot c_e}{1000}+\left(P_b-\max\left(1000,P_r\right)\right)\cdot c_d
$$

$$
C_s\approx \frac{100\times 90}{1000}+\left(1100-\max\left(1000,1100\right)\right)\times 18
$$

$$
C_s\approx 9\,\text{CAD}
$$

Both blocks reach 1,100 kW. The floor binds and the bill falls to 56,309 CAD with identical energy. A rolling demand meter could still capture the whole event.

## Plant Reality

### A short start crosses the quarter hour

An operator delays a motor start by five minutes. The job still consumes 100 kWh above background. The invoice falls substantially despite identical production. A maintenance log gives only the minute in which the start command arrived. The actual ramp and interval boundary decide the outcome.

A fixed-window meter divides the energy in each block by a quarter hour. Two adjacent blocks can share the event, but an overlapping rolling demand window could capture it all. A previous monthly maximum can also eliminate the value of an otherwise successful shift.

Reconcile the field readings · Case B

### Extra start energy

Divide minutes by 60 to express the single rectangular pulse in hours.

$$
E_s=\frac{P_s\cdot t_s}{60}
$$

$$
E_s\approx \frac{600\times 10}{60}
$$

$$
E_s\approx 100\,\text{kWh}
$$

### First 15-minute average

Base load in both blocks is 900 kW. Spread the first part of the pulse over a quarter-hour.

$$
P_1=900+\frac{E_s\cdot f}{0.25}
$$

$$
P_1\approx 900+\frac{100\times 0.5}{0.25}
$$

$$
P_1\approx 1100\,\text{kW}
$$

### Second 15-minute average

The second block receives the remaining energy.

$$
P_2=900+\frac{E_s\cdot \left(1-f\right)}{0.25}
$$

$$
P_2\approx 900+\frac{100\times \left(1-0.5\right)}{0.25}
$$

$$
P_2\approx 1100\,\text{kW}
$$

### Billable demand

Apply the illustrative ratchet as a fixed minimum for this month.

$$
P_b=\max\left(P_r,P_m\right)
$$

$$
P_b\approx \max\left(1100,1100\right)
$$

$$
P_b\approx 1100\,\text{kW}
$$

### What to measure

Rebuild successive blocks from the meter clock and cumulative kWh register. Align local time and daylight-saving conventions with the utility record. Check for a duplicate interval before interpolating any gap. Compare the 100 kWh area with the motor feeder total as an independent check.

### Operating decision

At equal splitting the two intervals average 1,100 kW. The demand reduction relative to a single-block start is 200 kW, worth CAD 3,600 here. Confirm the actual billing rule and check every simultaneous line start before changing the batch schedule. The energy component remains unchanged between these cases.

## Lab

Reconstruct demand and energy charges. Change peak coincidence and compare the resulting bills.

Keep this illustrative monthly bill within CAD 58,000 under the fixed interval tariff.

Submit a reconciled bill and a timestamp audit for the largest charge.

## Check your reasoning

### Which demand belongs in the bill?

An interval export reports 325 kWh in one quarter-hour while a dashboard labels the row 325 kW.

Divide 325 kWh by 0.25 hour to obtain 1,300 kW. The displayed number is four times too small if interpreted as mean power. Confirm the meter channel type and its multiplier.

### How much demand benefit survives?

The event has been shifted, but a separate process reaches 1,250 kW once that month.

The old maximum is 1,300 kW. The new maximum is 1,250 kW despite two event blocks of 1,100 kW. Multiply 50 kW by 18 CAD/kW to obtain 900 CAD.

### What value does splitting the start provide this month?

The contract floor is raised to 1,350 kW and monthly energy is unchanged.

Both 1,300 and 1,100 kW fall below the floor. Each demand charge is 24,300 CAD. The immediate difference is zero. Check future ratchets and independent process benefits separately.

### Will a five-minute start raise the bill above its ratchet-based minimum?

Start from case A. Set Extra start-up demand = 375 kW, Start-up duration = 5 min. Keep this illustrative monthly bill within CAD 58,000 under the fixed interval tariff.

### Extra start energy

Divide minutes by 60 to express the single rectangular pulse in hours.

$$
E_s=\frac{P_s\cdot t_s}{60}
$$

$$
E_s\approx \frac{375\times 5}{60}
$$

$$
E_s\approx 31.25\,\text{kWh}
$$

### First 15-minute average

Base load in both blocks is 900 kW. Spread the first part of the pulse over a quarter-hour.

$$
P_1=900+\frac{E_s\cdot f}{0.25}
$$

$$
P_1\approx 900+\frac{31.25\times 1}{0.25}
$$

$$
P_1\approx 1025\,\text{kW}
$$

### Second 15-minute average

The second block receives the remaining energy.

$$
P_2=900+\frac{E_s\cdot \left(1-f\right)}{0.25}
$$

$$
P_2\approx 900+\frac{31.25\times \left(1-1\right)}{0.25}
$$

$$
P_2\approx 900\,\text{kW}
$$

### Largest monthly block average

Another 15-minute block in the month independently sets 1,000 kW.

$$
P_m=\max\left(1000,\max\left(P_1,P_2\right)\right)
$$

$$
P_m\approx \max\left(1000,\max\left(1025,900\right)\right)
$$

$$
P_m\approx 1025\,\text{kW}
$$

### Billable demand

Apply the illustrative ratchet as a fixed minimum for this month.

$$
P_b=\max\left(P_r,P_m\right)
$$

$$
P_b\approx \max\left(1100,1025\right)
$$

$$
P_b\approx 1100\,\text{kW}
$$

### Monthly energy charge

Base monthly energy is 400 MWh before the pulse. Convert kWh to MWh once.

$$
C_e=\left(400+\frac{E_s}{1000}\right)\cdot c_e
$$

$$
C_e\approx \left(400+\frac{31.25}{1000}\right)\times 90
$$

$$
C_e\approx 36002.812\,\text{CAD}
$$

### Monthly demand charge

Use the highest applicable demand. The price is per kW for this billing month.

$$
C_d=P_b\cdot c_d
$$

$$
C_d\approx 1100\times 18
$$

$$
C_d\approx 19800\,\text{CAD}
$$

### Total monthly bill

Add the fixed 500 CAD monthly fee. Exclude tax and other riders.

$$
C=C_e+C_d+500
$$

$$
C\approx 36002.812+19800+500
$$

$$
C\approx 56302.812\,\text{CAD}
$$

Total monthly bill = 56302.8 CAD. Extra start energy = 31.25 kWh. The selected test passes. The 1,025 kW block remains below the 1,100 kW ratchet. The 31.25 kWh pulse adds just CAD 2.81 in energy charges. Another shift in timing alone has little value this month.

### How much room remains in the monthly budget after an eleven-minute split pulse?

Start from case B. Set Extra start-up demand = 800 kW, Start-up duration = 11 min. Keep this illustrative monthly bill within CAD 58,000 under the fixed interval tariff.

### Extra start energy

Divide minutes by 60 to express the single rectangular pulse in hours.

$$
E_s=\frac{P_s\cdot t_s}{60}
$$

$$
E_s\approx \frac{800\times 11}{60}
$$

$$
E_s\approx 146.66667\,\text{kWh}
$$

### First 15-minute average

Base load in both blocks is 900 kW. Spread the first part of the pulse over a quarter-hour.

$$
P_1=900+\frac{E_s\cdot f}{0.25}
$$

$$
P_1\approx 900+\frac{146.66667\times 0.5}{0.25}
$$

$$
P_1\approx 1193.3333\,\text{kW}
$$

### Second 15-minute average

The second block receives the remaining energy.

$$
P_2=900+\frac{E_s\cdot \left(1-f\right)}{0.25}
$$

$$
P_2\approx 900+\frac{146.66667\times \left(1-0.5\right)}{0.25}
$$

$$
P_2\approx 1193.3333\,\text{kW}
$$

### Largest monthly block average

Another 15-minute block in the month independently sets 1,000 kW.

$$
P_m=\max\left(1000,\max\left(P_1,P_2\right)\right)
$$

$$
P_m\approx \max\left(1000,\max\left(1193.3333,1193.3333\right)\right)
$$

$$
P_m\approx 1193.3333\,\text{kW}
$$

### Billable demand

Apply the illustrative ratchet as a fixed minimum for this month.

$$
P_b=\max\left(P_r,P_m\right)
$$

$$
P_b\approx \max\left(1100,1193.3333\right)
$$

$$
P_b\approx 1193.3333\,\text{kW}
$$

### Monthly energy charge

Base monthly energy is 400 MWh before the pulse. Convert kWh to MWh once.

$$
C_e=\left(400+\frac{E_s}{1000}\right)\cdot c_e
$$

$$
C_e\approx \left(400+\frac{146.66667}{1000}\right)\times 90
$$

$$
C_e\approx 36013.2\,\text{CAD}
$$

### Monthly demand charge

Use the highest applicable demand. The price is per kW for this billing month.

$$
C_d=P_b\cdot c_d
$$

$$
C_d\approx 1193.3333\times 18
$$

$$
C_d\approx 21480\,\text{CAD}
$$

### Total monthly bill

Add the fixed 500 CAD monthly fee. Exclude tax and other riders.

$$
C=C_e+C_d+500
$$

$$
C\approx 36013.2+21480+500
$$

$$
C\approx 57993.2\,\text{CAD}
$$

Total monthly bill = 57993.2 CAD. Extra start energy = 146.667 kWh. The selected test passes. The equal split still produces two 1,193.33 kW averages. Only CAD 6.80 remains in the budget. A small timing error can invalidate the result, so verify the interval clock before promising compliance.

**Pitfall** · Sum individual machine peak demands.

Align measurements before summing. Different machines can peak at different times.

**Pitfall** · Replace a missing peak interval with a daily mean.

Use meter totals and process constraints to bound demand. Flag the unresolved billing range.

**Pitfall** · Treat a lower peak as saved energy.

Integrate both profiles at equal service. The split start still uses 100 kWh.

### Predict the map trial

Keep all case A settings except Extra start-up demand = 250 kW and Start-up duration = 3 min. How will Total monthly bill change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Extra start-up demand set to 100 kW. Keep the other inputs fixed. Find Total monthly bill (CAD).

1.2 · Use case A with Extra start-up demand set to 325 kW. Keep the other inputs fixed. Find Total monthly bill (CAD).

1.3 · Use case A with Extra start-up demand set to 550 kW. Keep the other inputs fixed. Find Total monthly bill (CAD).

1.4 · Use case A with Extra start-up demand set to 775 kW. Keep the other inputs fixed. Find Total monthly bill (CAD).

1.5 · Use case A with Extra start-up demand set to 1000 kW. Keep the other inputs fixed. Find Total monthly bill (CAD).

## Practice 2

2.1 · Use case B with Start-up duration set to 1 min. Keep the other inputs fixed. Find Extra start energy (kWh).

2.2 · Use case B with Start-up duration set to 4 min. Keep the other inputs fixed. Find Extra start energy (kWh).

2.3 · Use case B with Start-up duration set to 7 min. Keep the other inputs fixed. Find Extra start energy (kWh).

2.4 · Use case B with Start-up duration set to 12 min. Keep the other inputs fixed. Find Extra start energy (kWh).

2.5 · Use case B with Start-up duration set to 15 min. Keep the other inputs fixed. Find Extra start energy (kWh).

## Knowledge check

1. What remains unchanged by splitting this pulse across two billing windows?

- A. Timestamp of the start
- B. Highest fixed-block demand
- C. Demand charge in every tariff
- D. Pulse energy

2. Which record identifies a clock alignment problem?

- A. A known startup appears one full interval late across all channels
- B. One chiller has lower seasonal COP
- C. A motor has lower rated speed
- D. The energy rate rises

3. When can reducing the event peak have zero immediate demand benefit?

- A. The pulse duration is measured in minutes
- B. A higher ratchet already determines billing demand
- C. The event remains the sole peak above every floor
- D. A fixed fee is collected

4. What can a cumulative register recover across a missing interval sequence?

- A. The power factor in every missing block
- B. Every quarter-hour maximum
- C. Combined energy over the gap
- D. Start order of two motors

5. Given Extra start energy = 20 kWh, Fraction of pulse in first block = 0.95, find First 15-minute average.

- A. 904.75 kW
- B. 563.4939 kW
- C. 824 kW
- D. 976 kW

6. Given Extra start energy = 122.5 kWh, Energy price = 65 CAD/MWh, find Monthly energy charge.

- A. 23643.6 CAD
- B. 15015.7 CAD
- C. 26007.96 CAD
- D. 45047.11 CAD

7. Given Monthly energy charge = 32013.066667 CAD, Monthly demand charge = 36648 CAD, find Total monthly bill.

- A. 69161.07 CAD
- B. -4134.933 CAD
- C. 37149 CAD
- D. 32514.07 CAD

8. Given Extra start energy = 50 kWh, Energy price = 55 CAD/MWh, Billable demand = 1290 kW, Prior demand ratchet floor = 1290 kW, Monthly demand price = 5 CAD/kW, find Incremental cost of the pulse.

- A. 1.587713 CAD
- B. 2.75 CAD
- C. 2.5 CAD
- D. 4.76314 CAD

## Research extension

Generate one month of interval data with clock drift, a duplicated timestamp and one missing peak. Compare fixed and rolling billing rules. Bound the disputed payment and identify which additional record would narrow the range most.

## References

- [BC Hydro • Understand your demand](https://www.bchydro.com/news/conservation/2019/demand-charges-explained.html)
- [US Dept. of Energy • Metering in Federal Buildings](https://www.energy.gov/cmei/femp/metering-federal-buildings)

# EEC03 · Energy performance indicators

## Can output alone explain a falling energy intensity?

- Decompose metered use into overhead, idle and production-dependent components.
- Construct an indicator corrected for throughput and product mix.
- Distinguish process deterioration from lower material yield using independent measurements.
- Select a denominator consistent with product quality and the audit objective.

## Start with the product that crossed the boundary

A tonne entering a dryer, a tonne discharged and a tonne accepted by the customer are different measures. The first includes water that will be evaporated. The second may include rejected material. The third defines the service that pays for the process. A change in feed moisture or rejection criteria can alter an intensity ratio before any equipment setting changes. Record product identity and composition alongside production mass.

Choose a time boundary that connects the energy and production records. A batch completed at midnight may have consumed most of its heat on the previous shift. At low throughput, a single such transfer can dominate daily intensity. Reconcile work in progress and finished inventory before describing a shipment-based ratio as a production indicator. When product specifications vary, define what a tonne of equivalent product means physically.

![EEC03 · Energy performance indicators](EEC03_equipment.svg)

The feed and accepted product coincide only at zero rejection. The model uses accepted tonnes for the performance indicator.

## Follow the load into an idle period

A plant consumes energy to maintain hot vessels, circulate utilities, power controls and ventilate occupied rooms. Much of that draw continues when the production counter stops. Separate the overhead associated with a given reporting period from additional standby consumption caused by idle time. In this teaching model a period contains a fixed running overhead plus a distinct 200 kW load during extra idle hours. A real meter cannot tell whether the same equipment has already entered both categories.

A time plot around shutdown helps identify the terms. A step down when feed stops may represent line power. An exponential tail can represent stored heat leaving equipment and the response of temperature controls. A stable plateau after cooldown can identify permanent building loads. Estimate these contributions over several events, and note whether an idle hour displaces an operating hour or extends the paid schedule.

![EEC03 · Energy performance indicators](EEC03_detail.svg)

Compare actual use with the energy required for the same product mix and quantity. A lower raw intensity is insufficient evidence of an improvement.

## Why a falling ratio can hide rising losses

Plot energy against output with a positive intercept. The slope of the line is the added energy for the next tonne under fixed conditions. The slope of the ray from the origin to any observation is average energy per tonne. Those two slopes coincide only when the intercept vanishes. Increasing output spreads overhead over more tonnes, causing the ray to rotate toward the production slope.

Near zero output, the average ratio becomes extremely sensitive to small counting errors. During a complete shutdown report idle kW and total kWh instead of manufacturing a denominator. At high utilization another mechanism may appear. A second compressor or an additional drying train can introduce a new intercept and slope. A single straight line fitted over both operating regions may conceal the change in equipment configuration.

![EEC03 · Energy performance indicators](EEC03_study.svg)

Vary Total good production with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Construct a physically weighted mix

Grade A requires 0.30 MWh per processed tonne and grade B requires 0.70. If a plant runs a single line sequentially, the reference variable energy is the sum of each mass multiplied by its own requirement. The average coefficient therefore changes when the intensive grade’s mass fraction changes. Holding total output constant is inadequate for comparing two months in which the recipes differ.

Weight the grades using an independently established reference. Estimating new weights from the same month being assessed can absorb the very deterioration under investigation. Check whether the supposed grade effect actually follows another variable such as initial moisture. An equivalent-tonne indicator is useful for planning variable loads when the weights are stable, but it does not remove fixed overhead or explain yield losses.

![Separate volume from process losses](EEC03_principle.svg)

**Figure 4 · Separate volume from process losses.** Raw specific energy falls by 106.67 kWh/t from A to B. The last column gives B minus A. Differences use unrounded values. Differences in % rows are percentage points.

## Locate missing material before assigning a process fault

If rejects arise after the complete energy-intensive step, every rejected tonne has consumed approximately the full processing requirement. A 10% reject fraction means processing 1.111 tonnes for every accepted tonne. Material rejected upstream of the dryer would carry a different penalty. A recycle loop changes both throughput and the energy required on each pass. Treat the simple full-pass assumption as a hypothesis that can be challenged by material tracking.

A high variable energy per accepted tonne can therefore reflect a hotter dryer, fewer acceptable units or both. Compare energy per processed tonne with the ratio of accepted to processed material. If the first remains unchanged while the second falls, investigate quality loss and recovery first. A single energy meter and a shipping record do not identify these two mechanisms separately.

![Which inputs change energy use per accepted tonne?](EEC03_decision.svg)

**Figure 5 · Which inputs change energy use per accepted tonne?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require actual consumption no higher than the service-adjusted reference, an index of 100 or less. Use the operating map to check the decision criteria.

![Operating map · Raw specific energy](EEC03_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Total good production and vertically for Mass fraction of grade B. Require actual consumption no higher than the service-adjusted reference, an index of 100 or less. All sampled points pass this test.

## Decide which differences deserve adjustment

Here the reference uses actual good production, actual mix and the observed standby hours, while assuming full yield and a healthy process. The residual includes deterioration and rejection but deliberately removes the cost of extra idle time from the comparison. That definition answers a question about production performance at a given schedule. It would be unsuitable for a project intended to shorten idle periods.

Maintain a second reference with a planned standby schedule when evaluating scheduling changes. Report the adjusted energy gap, the raw consumption and the accepted output together. Check that the chosen denominator still describes equivalent quality. A percentage alone cannot communicate whether an improvement came from reduced physical requirements, a shift in products sold, a change in plant utilization or an accounting adjustment.

## Scope

Assume equal yield across grades, constant variable requirements within each grade, no rework and separately metered standby demand. Matching actual idle time removes its effect from the performance gap. Use a target schedule to assess avoidable idle time.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $M$ | Total good production | t | tonnes |
| $f$ | Mass fraction of grade B | 1 | mix |
| $E_0$ | Fixed running overhead | MWh | fixed |
| $t_i$ | Additional idle hours | h | idle |
| $d$ | Variable energy penalty | % | loss |
| $r$ | Fraction rejected before shipment | 1 | reject |
| $E_i$ | Additional idle consumption | MWh | hours |
| $e_m$ | Reference energy per processed tonne | MWh/t | unit |
| $M_p$ | Total processed mass | t | feed |
| $E_b$ | Expected energy at observed mix and good output | MWh | reference |
| $E_v$ | Measured variable energy in teaching case | MWh | variable |
| $E$ | Total metered energy | MWh | actual |
| $I$ | Raw specific energy | kWh/t | intensity |
| $D$ | Excess over adjusted reference | MWh | variance |
| $J$ | Adjusted energy index | % | index |
| $M_e$ | Equivalent grade A output | t | standard |

MWh per tonne becomes kWh per tonne after multiplication by 1,000. An index in percent is a ratio of two energies.

$$
E_i=0.2\cdot t_i
$$

A 200 kW standby load runs only in the specified idle windows. Fixed overhead excludes this load.

$$
e_m=0.3\cdot \left(1-f\right)+0.7\cdot f
$$

Reference process requirements are 0.30 MWh/t for A and 0.70 MWh/t for B. Weight by processed mass.

$$
M_p=\frac{M}{1-r}
$$

The rejection fraction is defined on processed mass. Both grades have the same yield.

$$
E_b=E_0+E_i+M\cdot e_m
$$

Compare against a zero-reject reference at the observed idle hours and output.

$$
E_v=M_p\cdot e_m\cdot \left(1+\frac{d}{100}\right)
$$

Apply the operating penalty only to process energy per processed tonne. Negative values represent an improvement.

$$
E=E_0+E_i+E_v
$$

Add idle consumption and fixed overhead to operating consumption.

$$
I=\frac{1000\cdot E}{M}
$$

Convert MWh to kWh per tonne of accepted production.

$$
D=E-E_b
$$

Positive values measure excess energy including the effect of rejects.

$$
J=\frac{100\cdot E}{E_b}
$$

A value above 100% signals use above the selected reference.

$$
M_e=\frac{M\cdot e_m}{0.3}
$$

Convert good output to tonnes requiring equivalent variable energy at the grade A reference.

## Derivation

### Relate a fixed cost to average intensity

For constant mix and idle time, write $E=A+eM$ where $A$ contains all fixed contributions. Then $I=E/M=A/M+e$ and $dI/dM=-A/M^2$. A positive overhead guarantees falling average intensity as throughput rises within the linear regime, even at constant marginal energy.

### Normalize two grades

Let $M_A=(1-f)M$ and $M_B=fM$. Variable reference use is $e_AM_A+e_BM_B=M[e_A+(e_B-e_A)f]$. Dividing this expression by $e_A$ gives equivalent tonnes of grade A. Each B tonne carries the weight $0.7/0.3=2.333$.

### Expose the yield multiplier

If rejected fraction is $r$, processed mass satisfies $M=(1-r)M_p$. Including a fractional process penalty $p$, the ratio of actual to expected variable consumption is $(1+p)/(1-r)$. Subtract one and multiply by $Me_m$ to obtain the variable energy gap. The overhead cancels only under a matched schedule.

## Go deeper

### Resolve an identification problem

Suppose the variable energy ratio is 1.10. With perfect yield it indicates a 10% penalty. With no penalty the same observation gives $r=1-1/1.10=0.0909$. Both explanations agree with the energy register. A reject counter or a second material balance is needed to separate them.

### Allocate an interaction explicitly

At a reference variable demand of 500 MWh, 10% extra energy and 10% rejection together require $500(1.1)/0.9=611.11$ MWh. Individually the penalties are 50 and 55.56 MWh. The additional 5.56 MWh is energy deterioration acting on rejected production. Report this interaction or state the attribution order.

### Check whether the data identify separate grade coefficients

A regression with an intercept and two grade masses requires independent variation in their production. If every shift makes equal quantities of both, the two predictor columns are identical. Only the sum of the coefficients can be estimated. Schedule representative observations with changing grade proportions before predicting an unfamiliar mix.

## Balanced production

The plant ships 1,000 tonnes, split equally between standard and intensive grades. Both run at reference conditions.

- Total good production  $M=1000\,\text{t}$
- Mass fraction of grade B  $f=0.5$
- Fixed running overhead  $E_0=120\,\text{MWh}$
- Additional idle hours  $t_i=100\,\text{h}$
- Variable energy penalty  $d=0\,\text{\%}$
- Fraction rejected before shipment  $r=0$

### Additional idle consumption

A 200 kW standby load runs only in the specified idle windows. Fixed overhead excludes this load.

$$
E_i=0.2\cdot t_i
$$

$$
E_i\approx 0.2\times 100
$$

$$
E_i\approx 20\,\text{MWh}
$$

### Reference energy per processed tonne

Reference process requirements are 0.30 MWh/t for A and 0.70 MWh/t for B. Weight by processed mass.

$$
e_m=0.3\cdot \left(1-f\right)+0.7\cdot f
$$

$$
e_m\approx 0.3\times \left(1-0.5\right)+0.7\times 0.5
$$

$$
e_m\approx 0.5\,\text{MWh/t}
$$

### Total processed mass

The rejection fraction is defined on processed mass. Both grades have the same yield.

$$
M_p=\frac{M}{1-r}
$$

$$
M_p\approx \frac{1000}{1-0}
$$

$$
M_p\approx 1000\,\text{t}
$$

### Expected energy at observed mix and good output

Compare against a zero-reject reference at the observed idle hours and output.

$$
E_b=E_0+E_i+M\cdot e_m
$$

$$
E_b\approx 120+20+1000\times 0.5
$$

$$
E_b\approx 640\,\text{MWh}
$$

### Measured variable energy in teaching case

Apply the operating penalty only to process energy per processed tonne. Negative values represent an improvement.

$$
E_v=M_p\cdot e_m\cdot \left(1+\frac{d}{100}\right)
$$

$$
E_v\approx 1000\times 0.5\times \left(1+\frac{0}{100}\right)
$$

$$
E_v\approx 500\,\text{MWh}
$$

### Total metered energy

Add idle consumption and fixed overhead to operating consumption.

$$
E=E_0+E_i+E_v
$$

$$
E\approx 120+20+500
$$

$$
E\approx 640\,\text{MWh}
$$

### Raw specific energy

Convert MWh to kWh per tonne of accepted production.

$$
I=\frac{1000\cdot E}{M}
$$

$$
I\approx \frac{1000\times 640}{1000}
$$

$$
I\approx 640\,\text{kWh/t}
$$

### Excess over adjusted reference

Positive values measure excess energy including the effect of rejects.

$$
D=E-E_b
$$

$$
D\approx 640-640
$$

$$
D\approx 0\,\text{MWh}
$$

### Adjusted energy index

A value above 100% signals use above the selected reference.

$$
J=\frac{100\cdot E}{E_b}
$$

$$
J\approx \frac{100\times 640}{640}
$$

$$
J\approx 100\,\text{\%}
$$

### Equivalent grade A output

Convert good output to tonnes requiring equivalent variable energy at the grade A reference.

$$
M_e=\frac{M\cdot e_m}{0.3}
$$

$$
M_e\approx \frac{1000\times 0.5}{0.3}
$$

$$
M_e\approx 1666.6667\,\text{t}
$$

The plant uses 640 MWh, or 640 kWh/t, exactly matching the adjusted baseline. Treat this as a reference only for the specified service and operating conditions.

## Higher volume with a lighter mix

The plant ships 1,500 tonnes with just 25% of the intensive grade. A process fault raises variable energy per processed tonne by 10%.

- Total good production  $M=1500\,\text{t}$
- Mass fraction of grade B  $f=0.25$
- Fixed running overhead  $E_0=120\,\text{MWh}$
- Additional idle hours  $t_i=100\,\text{h}$
- Variable energy penalty  $d=10\,\text{\%}$
- Fraction rejected before shipment  $r=0$

### Additional idle consumption

A 200 kW standby load runs only in the specified idle windows. Fixed overhead excludes this load.

$$
E_i=0.2\cdot t_i
$$

$$
E_i\approx 0.2\times 100
$$

$$
E_i\approx 20\,\text{MWh}
$$

### Reference energy per processed tonne

Reference process requirements are 0.30 MWh/t for A and 0.70 MWh/t for B. Weight by processed mass.

$$
e_m=0.3\cdot \left(1-f\right)+0.7\cdot f
$$

$$
e_m\approx 0.3\times \left(1-0.25\right)+0.7\times 0.25
$$

$$
e_m\approx 0.4\,\text{MWh/t}
$$

### Total processed mass

The rejection fraction is defined on processed mass. Both grades have the same yield.

$$
M_p=\frac{M}{1-r}
$$

$$
M_p\approx \frac{1500}{1-0}
$$

$$
M_p\approx 1500\,\text{t}
$$

### Expected energy at observed mix and good output

Compare against a zero-reject reference at the observed idle hours and output.

$$
E_b=E_0+E_i+M\cdot e_m
$$

$$
E_b\approx 120+20+1500\times 0.4
$$

$$
E_b\approx 740\,\text{MWh}
$$

### Measured variable energy in teaching case

Apply the operating penalty only to process energy per processed tonne. Negative values represent an improvement.

$$
E_v=M_p\cdot e_m\cdot \left(1+\frac{d}{100}\right)
$$

$$
E_v\approx 1500\times 0.4\times \left(1+\frac{10}{100}\right)
$$

$$
E_v\approx 660\,\text{MWh}
$$

### Total metered energy

Add idle consumption and fixed overhead to operating consumption.

$$
E=E_0+E_i+E_v
$$

$$
E\approx 120+20+660
$$

$$
E\approx 800\,\text{MWh}
$$

### Raw specific energy

Convert MWh to kWh per tonne of accepted production.

$$
I=\frac{1000\cdot E}{M}
$$

$$
I\approx \frac{1000\times 800}{1500}
$$

$$
I\approx 533.33333\,\text{kWh/t}
$$

### Excess over adjusted reference

Positive values measure excess energy including the effect of rejects.

$$
D=E-E_b
$$

$$
D\approx 800-740
$$

$$
D\approx 60\,\text{MWh}
$$

### Adjusted energy index

A value above 100% signals use above the selected reference.

$$
J=\frac{100\cdot E}{E_b}
$$

$$
J\approx \frac{100\times 800}{740}
$$

$$
J\approx 108.10811\,\text{\%}
$$

### Equivalent grade A output

Convert good output to tonnes requiring equivalent variable energy at the grade A reference.

$$
M_e=\frac{M\cdot e_m}{0.3}
$$

$$
M_e\approx \frac{1500\times 0.4}{0.3}
$$

$$
M_e\approx 2000\,\text{t}
$$

Raw intensity falls to 533.33 kWh/t. Expected energy is 740 MWh but actual energy is 800 MWh, an 8.11% excess on the total baseline. Investigate variable loads despite the apparent improvement.

## Plant Reality

### An efficient-looking month hides a process loss

The monthly report shows 533 kWh per tonne against 640 previously. The plant also shifted toward the easier grade and increased output by half. Production wants to treat the change as evidence that the new recipe saves energy. The audit team asks for accepted mass by grade and hours spent idling.

The fixed utility load is spread over more tonnes. Meanwhile the variable requirement of the new mix is lower even with the old equipment. A fair reference runs the old process at the new service. Rejects would increase actual feed without changing the order shipped.

Reconcile the field readings · Case B

### Reference energy per processed tonne

Reference process requirements are 0.30 MWh/t for A and 0.70 MWh/t for B. Weight by processed mass.

$$
e_m=0.3\cdot \left(1-f\right)+0.7\cdot f
$$

$$
e_m\approx 0.3\times \left(1-0.25\right)+0.7\times 0.25
$$

$$
e_m\approx 0.4\,\text{MWh/t}
$$

### Expected energy at observed mix and good output

Compare against a zero-reject reference at the observed idle hours and output.

$$
E_b=E_0+E_i+M\cdot e_m
$$

$$
E_b\approx 120+20+1500\times 0.4
$$

$$
E_b\approx 740\,\text{MWh}
$$

### Total metered energy

Add idle consumption and fixed overhead to operating consumption.

$$
E=E_0+E_i+E_v
$$

$$
E\approx 120+20+660
$$

$$
E\approx 800\,\text{MWh}
$$

### Excess over adjusted reference

Positive values measure excess energy including the effect of rejects.

$$
D=E-E_b
$$

$$
D\approx 800-740
$$

$$
D\approx 60\,\text{MWh}
$$

### What to measure

Reconcile order records with the finished-goods scale and moisture certificates. Separate changeovers from powered idle time. Inspect the residual within each grade. A residual that appears only after a particular recipe change is more useful diagnostically than a site-wide monthly average.

### Operating decision

The new mix should require 740 MWh, yet the register shows 800 MWh. Investigate the 60 MWh overrun even though the raw intensity fell. If meters are shared, allocate the baseline and current utilities on the same convention and check the result against an unchanged production line.

## Lab

Separate the standing load from the marginal energy required for production. Compare two operating periods.

Require actual consumption no higher than the service-adjusted reference, an index of 100 or less.

Choose an indicator that remains interpretable when the product mix changes.

## Check your reasoning

### What intensity follows without changing any process efficiency?

The line ships 1,500 tonnes at the original 50% mix, with 140 MWh of fixed and idle use.

Variable use is 1,500 times 0.50, or 750 MWh. Add 140 MWh and divide by output to get 593.33 kWh/t. The decline from 640 kWh/t follows from volume alone.

### Can the whole excess be explained by rejects?

Only 900 tonnes pass inspection from 1,000 processed tonnes at the balanced mix. Variable energy is 500 MWh.

The reference for 900 accepted tonnes is 450 MWh. The 100 rejected tonnes consumed 50 MWh at reference performance. Energy per processed tonne is unchanged, so no additional deterioration is required to explain the gap.

### Which indicator exposes the scheduling penalty?

Two equal-output months differ by 75 hours of idle operation at 200 kW.

The longer schedule adds 15 MWh. An indicator adjusted to observed idle time removes this difference. Use the original standby allowance in a separate schedule comparison to retain the 15 MWh opportunity.

### Can a different grade mix explain all of the apparent change in intensity?

Start from case A. Set Total good production = 1100 t, Mass fraction of grade B = 0.3. Require actual consumption no higher than the service-adjusted reference, an index of 100 or less.

### Additional idle consumption

A 200 kW standby load runs only in the specified idle windows. Fixed overhead excludes this load.

$$
E_i=0.2\cdot t_i
$$

$$
E_i\approx 0.2\times 100
$$

$$
E_i\approx 20\,\text{MWh}
$$

### Reference energy per processed tonne

Reference process requirements are 0.30 MWh/t for A and 0.70 MWh/t for B. Weight by processed mass.

$$
e_m=0.3\cdot \left(1-f\right)+0.7\cdot f
$$

$$
e_m\approx 0.3\times \left(1-0.3\right)+0.7\times 0.3
$$

$$
e_m\approx 0.42\,\text{MWh/t}
$$

### Total processed mass

The rejection fraction is defined on processed mass. Both grades have the same yield.

$$
M_p=\frac{M}{1-r}
$$

$$
M_p\approx \frac{1100}{1-0}
$$

$$
M_p\approx 1100\,\text{t}
$$

### Expected energy at observed mix and good output

Compare against a zero-reject reference at the observed idle hours and output.

$$
E_b=E_0+E_i+M\cdot e_m
$$

$$
E_b\approx 120+20+1100\times 0.42
$$

$$
E_b\approx 602\,\text{MWh}
$$

### Measured variable energy in teaching case

Apply the operating penalty only to process energy per processed tonne. Negative values represent an improvement.

$$
E_v=M_p\cdot e_m\cdot \left(1+\frac{d}{100}\right)
$$

$$
E_v\approx 1100\times 0.42\times \left(1+\frac{0}{100}\right)
$$

$$
E_v\approx 462\,\text{MWh}
$$

### Total metered energy

Add idle consumption and fixed overhead to operating consumption.

$$
E=E_0+E_i+E_v
$$

$$
E\approx 120+20+462
$$

$$
E\approx 602\,\text{MWh}
$$

### Raw specific energy

Convert MWh to kWh per tonne of accepted production.

$$
I=\frac{1000\cdot E}{M}
$$

$$
I\approx \frac{1000\times 602}{1100}
$$

$$
I\approx 547.27273\,\text{kWh/t}
$$

### Adjusted energy index

A value above 100% signals use above the selected reference.

$$
J=\frac{100\cdot E}{E_b}
$$

$$
J\approx \frac{100\times 602}{602}
$$

$$
J\approx 100\,\text{\%}
$$

Raw specific energy = 547.273 kWh/t. Expected energy at observed mix and good output = 602 MWh. The selected test passes. The reference and the meter both read 602 MWh. An index of 100 indicates performance at baseline. A lower raw intensity alone cannot demonstrate a process improvement.

### How much consumption remains unexplained after adjusting for the heavier product mix?

Start from case B. Set Total good production = 1800 t, Mass fraction of grade B = 0.75. Require actual consumption no higher than the service-adjusted reference, an index of 100 or less.

### Additional idle consumption

A 200 kW standby load runs only in the specified idle windows. Fixed overhead excludes this load.

$$
E_i=0.2\cdot t_i
$$

$$
E_i\approx 0.2\times 100
$$

$$
E_i\approx 20\,\text{MWh}
$$

### Reference energy per processed tonne

Reference process requirements are 0.30 MWh/t for A and 0.70 MWh/t for B. Weight by processed mass.

$$
e_m=0.3\cdot \left(1-f\right)+0.7\cdot f
$$

$$
e_m\approx 0.3\times \left(1-0.75\right)+0.7\times 0.75
$$

$$
e_m\approx 0.6\,\text{MWh/t}
$$

### Total processed mass

The rejection fraction is defined on processed mass. Both grades have the same yield.

$$
M_p=\frac{M}{1-r}
$$

$$
M_p\approx \frac{1800}{1-0}
$$

$$
M_p\approx 1800\,\text{t}
$$

### Expected energy at observed mix and good output

Compare against a zero-reject reference at the observed idle hours and output.

$$
E_b=E_0+E_i+M\cdot e_m
$$

$$
E_b\approx 120+20+1800\times 0.6
$$

$$
E_b\approx 1220\,\text{MWh}
$$

### Measured variable energy in teaching case

Apply the operating penalty only to process energy per processed tonne. Negative values represent an improvement.

$$
E_v=M_p\cdot e_m\cdot \left(1+\frac{d}{100}\right)
$$

$$
E_v\approx 1800\times 0.6\times \left(1+\frac{10}{100}\right)
$$

$$
E_v\approx 1188\,\text{MWh}
$$

### Total metered energy

Add idle consumption and fixed overhead to operating consumption.

$$
E=E_0+E_i+E_v
$$

$$
E\approx 120+20+1188
$$

$$
E\approx 1328\,\text{MWh}
$$

### Raw specific energy

Convert MWh to kWh per tonne of accepted production.

$$
I=\frac{1000\cdot E}{M}
$$

$$
I\approx \frac{1000\times 1328}{1800}
$$

$$
I\approx 737.77778\,\text{kWh/t}
$$

### Adjusted energy index

A value above 100% signals use above the selected reference.

$$
J=\frac{100\cdot E}{E_b}
$$

$$
J\approx \frac{100\times 1328}{1220}
$$

$$
J\approx 108.85246\,\text{\%}
$$

Raw specific energy = 737.778 kWh/t. Expected energy at observed mix and good output = 1220 MWh. The selected test fails. The 1,328 MWh meter total exceeds the 1,220 MWh adjusted reference by 108 MWh. Investigate the excess at the actual grade mix before attributing it to production growth.

**Pitfall** · Use shipped mass without an inventory correction.

Align energy with completed accepted production. A warehouse drawdown can inflate the apparent production rate.

**Pitfall** · Credit a product-mix shift to maintenance.

Compare each grade with a reference for the same specification and service.

**Pitfall** · Normalize away the project objective.

A standby reduction project needs a counterfactual schedule. Adjusting the baseline to the new idle hours can erase its benefit.

### Predict the map trial

Keep all case A settings except Total good production = 1950 t and Mass fraction of grade B = 0.15. How will Raw specific energy change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Total good production set to 600 t. Keep the other inputs fixed. Find Raw specific energy (kWh/t).

1.2 · Use case A with Total good production set to 1050 t. Keep the other inputs fixed. Find Raw specific energy (kWh/t).

1.3 · Use case A with Total good production set to 1450 t. Keep the other inputs fixed. Find Raw specific energy (kWh/t).

1.4 · Use case A with Total good production set to 1800 t. Keep the other inputs fixed. Find Raw specific energy (kWh/t).

1.5 · Use case A with Total good production set to 2200 t. Keep the other inputs fixed. Find Raw specific energy (kWh/t).

## Practice 2

2.1 · Use case B with Mass fraction of grade B set to 0. Keep the other inputs fixed. Find Expected energy at observed mix and good output (MWh).

2.2 · Use case B with Mass fraction of grade B set to 0.3. Keep the other inputs fixed. Find Expected energy at observed mix and good output (MWh).

2.3 · Use case B with Mass fraction of grade B set to 0.55. Keep the other inputs fixed. Find Expected energy at observed mix and good output (MWh).

2.4 · Use case B with Mass fraction of grade B set to 0.75. Keep the other inputs fixed. Find Expected energy at observed mix and good output (MWh).

2.5 · Use case B with Mass fraction of grade B set to 1. Keep the other inputs fixed. Find Expected energy at observed mix and good output (MWh).

## Knowledge check

1. Why can average intensity decline at constant process efficiency?

- A. Fixed consumption is shared across more output
- B. The marginal requirement must fall
- C. The intensive grade necessarily disappears
- D. The meter always underreads at high output

2. Which pair helps separate reduced yield from equipment losses?

- A. Monthly bill and demand price
- B. Floor area and employee count
- C. Processed and accepted mass at a known mix
- D. Number of installed motors and tariff code

3. What does a grade weight of 2.333 mean here?

- A. Total overhead triples during B production
- B. One B tonne needs the reference variable energy of 2.333 A tonnes
- C. B has 2.333 times the sale price
- D. A has the larger heat requirement

4. What is an appropriate shutdown metric?

- A. Total annual revenue per motor
- B. A zero intensity assigned by convention
- C. Energy per zero shipped tonnes
- D. Average standby kW over documented idle hours

5. Given Mass fraction of grade B = 0.65, find Reference energy per processed tonne.

- A. 0.56 MWh/t
- B. -0.35 MWh/t
- C. 1.312143 MWh/t
- D. 0.95 MWh/t

6. Given Fixed running overhead = 245 MWh, Additional idle consumption = 31 MWh, Measured variable energy in teaching case = 1041.6774194 MWh, find Total metered energy.

- A. 1073.677 MWh
- B. 1317.677 MWh
- C. -765.6774 MWh
- D. 1255.677 MWh

7. Given Total metered energy = 1131.9285714 MWh, Expected energy at observed mix and good output = 943 MWh, find Excess over adjusted reference.

- A. -942 MWh
- B. 1130.929 MWh
- C. 2074.929 MWh
- D. 188.9286 MWh

8. Given Total good production = 1650 t, Reference energy per processed tonne = 0.7 MWh/t, find Equivalent grade A output.

- A. 346.5 t
- B. 7857.143 t
- C. 3850 t
- D. 5500 t

## Research extension

Fit separate fixed, standby and grade-dependent terms to a synthetic production history. Hide one high-reject week from the fit. Test whether a material balance detects the cause more reliably than an energy-only indicator.

## References

- [US Dept. of Energy • Determine performance metrics](https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html)
- [US Dept. of Energy • Establish baselines](https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_8.html)

# EEC04 · Baselines and weather normalization

## How much energy would the old plant use today?

- Estimate production and heating coefficients conditional on a candidate balance point.
- Demonstrate how equally accurate calibration fits produce different savings.
- Explain why validation days must be kept separate from calibration and reporting data.
- Identify predictions outside the temperature and production range of the baseline data.

## Construct the question that the baseline must answer

An electrical meter shows consumption after a retrofit. The missing quantity is consumption under the former equipment and controls while serving the reporting period’s production and weather. That hypothetical quantity cannot be read from an instrument. The baseline supplies an estimate. Each assumption about production, schedules and weather therefore enters the savings result, even when the reporting meter is exact.

Write the comparison in words before selecting predictors. For a boiler retrofit, outdoor temperature and accepted product mass can be independent service requirements. Steam flow may itself fall after an insulation project. Adjusting the reference to the new steam flow would then remove part of the intended saving. Classify variables according to how the intervention affects them and retain a record of that classification.

![EEC04 · Baselines and weather normalization](EEC04_equipment.svg)

Each marker is the reporting day. Both fitted lines can reproduce the sparse calibration data, so test a day outside the fit.

## Follow heating demand to the balance point

A conditioned space loses heat through its envelope and air exchange. At steady conditions those losses rise approximately with the indoor-to-outdoor temperature difference. People, motors and solar radiation supply some heat internally. Heating starts when losses exceed useful internal gains. The outdoor temperature at which this happens is the balance point. It can be well below the indoor thermostat setpoint.

Below the balance point, each additional degree of outdoor cooling creates another increment of heating demand. Above it, the heating term is zero in a simple change-point model. This creates a continuous line with a change in slope. A colder building with the same envelope, different hours or different internal gains may need a different hinge. An industrial shift change can alter internal gains enough to make the heating slope appear production-dependent.

![EEC04 · Baselines and weather normalization](EEC04_detail.svg)

Do not refit with the withheld observation before scoring it. The reporting day is separate and uses 23 MWh at 50 tonnes.

## Design observations that isolate the coefficients

Two 20 °C days differ in production but need no heating under either proposed hinge. Subtracting their totals removes the fixed daily term, leaving energy associated with 40 additional tonnes. The resulting slope expresses a marginal requirement under the observed production mode. With that slope known, the remaining energy on the lower-output day estimates an intercept. Extrapolating that intercept to a real shutdown would require evidence that the same services remain on.

One cold day at the smaller output isolates a weather increment. Its energy difference from the matching warm day is known. Its heating exposure depends on the assumed balance point. Lowering the hinge shortens the assumed heating range. The coefficient must grow to produce the same observed cold-day demand. The example deliberately leaves many such combinations consistent with the calibration data.

![EEC04 · Baselines and weather normalization](EEC04_study.svg)

Vary Reporting day output with the remaining inputs fixed at A or B. Markers show the two specified cases.

## A perfect fit can leave the decision unresolved

Three calibration readings determine three coefficients once a hinge is supplied. There are no replicated operating conditions to reveal normal scatter. A small training error is therefore inevitable for this construction. A second candidate hinge can produce exactly the same fitted values at all three observations yet a different prediction between them. The practical consequence is uncertainty in avoided energy where the plant spends many operating days.

The fourth observation, collected before any retrofit and held outside calibration, tests a shoulder-season prediction. Evaluate each candidate without adjusting its coefficients to that observation. Once this day has influenced the model choice, it is a selection observation. Reserve another independent period for a final check. Reusing one favourable day as both selection and final proof understates uncertainty.

![The fourth reading tests the model](EEC04_principle.svg)

**Figure 4 · The fourth reading tests the model.** Adjusted reporting baseline falls by 3 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Read residuals as a process engineer

Define residual as measured use minus predicted use. Plot residuals against outdoor temperature, output, day of week and time. A systematic bend near the heating threshold suggests a poor hinge or changing internal gains. A recurring positive residual on sanitation days can reveal an omitted hot-water service. A cluster of adjacent errors after shutdown can reflect the thermal mass of a vessel reheating over several days.

An unexplained shift exactly at the reporting boundary requires investigation. The retrofit may have coincided with a new production recipe, changed metering, altered operating hours or an additional building. Establish the date and quantify the independent change from separate evidence. Document a non-routine adjustment with a sign and uncertainty. Fitting a new intercept to the reporting readings would conceal a persistent retrofit effect.

![What shifts the adjusted baseline?](EEC04_decision.svg)

**Figure 5 · What shifts the adjusted baseline?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require a nonnegative estimated saving and absolute holdout error no larger than 2 MWh. Check extrapolation separately. Use the operating map to check the decision criteria.

![Operating map · Adjusted reporting baseline](EEC04_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Reporting day output and vertically for Reporting day mean temperature. Require a nonnegative estimated saving and absolute holdout error no larger than 2 MWh. Check extrapolation separately. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Test the domain of a prediction

A temperature and a production rate can each lie within their separate historical ranges while their combination remains unobserved. Here the coldest day has only 40 tonnes of output. An 80-tonne day at the same temperature assumes the warm-day production coefficient applies under cold conditions. The simulation’s two range flags cannot detect all such combinations. Plot the joint predictor cloud and identify unsupported regions.

For deployment, use chronological blocks of pre-retrofit observations that span all relevant seasons and operating modes. Freeze the model version, the retained records and the rule for excluded days. Apply that model to reporting conditions without inspecting the desired saving first. When a new operating regime has no comparable observations, report the uncovered fraction and estimate it separately with an engineering model or additional measurement.

## Scope

This deliberately saturated fit illustrates non-identifiability. Three observations estimate three coefficients conditional on a chosen hinge and leave zero residual degrees of freedom. No uncertainty interval can be inferred from this fit. Collect replicated days across seasons and operating modes.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $T_b$ | Candidate heating balance point | °C | breakpoint |
| $T$ | Reporting day mean temperature | °C | outdoor |
| $M$ | Reporting day output | t | outputmass |
| $E_c$ | Cold calibration day use | MWh | cold |
| $E_r$ | Reporting day reading | MWh | observed |
| $b$ | Production coefficient | MWh/t | slope |
| $a$ | Daily intercept | MWh | fixed |
| $c$ | Heat response per degree-day | MWh/(K d) | weather |
| $E_v$ | Predicted validation consumption | MWh | check |
| $e_v$ | Validation residual | MWh | error |
| $D$ | Reporting heating exposure | K d | exposure |
| $E_b$ | Adjusted reporting baseline | MWh | baseline |
| $S$ | Apparent avoided energy | MWh | saving |
| $d_T$ | Temperature outside training range | K | outside |
| $d_M$ | Output outside training range | t | excess |

A degree difference times the heating slope adds MWh for the same observation period. The production slope carries MWh per tonne.

$$
b=\frac{28-20}{80-40}
$$

Two 20 °C days use 20 and 28 MWh for 40 and 80 tonnes respectively. These days require no heating in the model.

$$
a=20-40\cdot b
$$

Remove the production term from the first warm day. The intercept is a fitted quantity.

$$
c=\frac{E_c-a-40\cdot b}{T_b-4}
$$

The third calibration day has 40 tonnes at 4 °C. Divide excess energy by the positive daily heating exposure.

$$
E_v=a+60\cdot b+c\cdot \max\left(0,T_b-12\right)
$$

A separate day at 12 °C and 60 tonnes was excluded from the fit.

$$
e_v=28-E_v
$$

The independent reading was 28 MWh. Positive residual means underprediction.

$$
D=\max\left(0,T_b-T\right)
$$

Use the temperature difference below the balance point for one day.

$$
E_b=a+b\cdot M+c\cdot D
$$

Evaluate the frozen model at actual reporting conditions.

$$
S=E_b-E_r
$$

Subtract reporting use. A positive result requires validation before attribution.

$$
d_T=\max\left(0,\max\left(4-T,T-20\right)\right)
$$

Measure how far the weather predictor extends beyond the calibration extrema of 4 and 20 °C.

$$
d_M=\max\left(0,\max\left(40-M,M-80\right)\right)
$$

Flag output beyond the warm-day production range. Even inside separate ranges, joint coverage can be poor.

## Derivation

### Derive the heating hinge from a balance

Let $K$ be the total heat-loss coefficient in kW/K, $T_i$ the indoor target and $G$ the useful internal gain in kW. Heating rate is $\max(0,K(T_i-T)-G)$. Factoring out positive $K$ gives $K\max(0,T_b-T)$ with $T_b=T_i-G/K$. Constant gains and steady losses justify this approximation.

### Eliminate the intercept

For two warm observations, $E_2-E_1=b(M_2-M_1)$. Thus $b=(28-20)/(80-40)=0.20$ MWh/t. Substitute into the first equation to obtain $a=20-40(0.20)=12$ MWh per day. On the cold day $c=(E_c-20)/(T_b-4)$ on a one-day basis.

### Project the unobserved counterfactual

For reporting conditions use $E_b=a+bM+c\max(0,T_b-T)$. At 50 t and 10 °C the base and production terms sum to 22 MWh. Heating adds 6 MWh for one fit and 3 MWh for the other. Subtract the same observed 23 MWh to obtain two different saving estimates.

## Go deeper

### Explain the valley of equivalent fits

At the calibration conditions every pair satisfying $c(T_b-4)=12$ reproduces the 32 MWh cold observation. Within the admissible hinge range, a continuum of models has zero training error. An additional cold observation at another temperature can estimate the slope separately if the production effect is stable.

### Quantify the cost of temporal aggregation

For twelve hours at 8 °C and twelve at 20 °C, a 16 °C hinge gives $0.5(16-8)+0=4$ degree-days. Using the daily mean of 14 °C gives only two. Averaging before applying the positive part misses heating during cold hours. Refit the coefficient at the chosen time resolution.

### Build a defensible model comparison

For each candidate hinge, fit coefficients on earlier blocks and score later pre-retrofit days with $\mathrm{RMSE}=\sqrt{\sum e_i^2/n}$. Also inspect the signed sum of errors. Two models can give identical RMSE while one systematically overpredicts heating use. Use withheld periods long enough to contain the dominant weather cycles.

## A 16 °C heating hinge

Fit a three-coefficient daily model at a chosen heating balance point of 16 °C. Validate it at 12 °C before evaluating a separate reporting day.

- Candidate heating balance point  $T_b=16\,\text{°C}$
- Reporting day mean temperature  $T=10\,\text{°C}$
- Reporting day output  $M=50\,\text{t}$
- Cold calibration day use  $E_c=32\,\text{MWh}$
- Reporting day reading  $E_r=23\,\text{MWh}$

### Production coefficient

Two 20 °C days use 20 and 28 MWh for 40 and 80 tonnes respectively. These days require no heating in the model.

$$
b=\frac{28-20}{80-40}
$$

$$
b\approx \frac{28-20}{80-40}
$$

$$
b\approx 0.2\,\text{MWh/t}
$$

### Daily intercept

Remove the production term from the first warm day. The intercept is a fitted quantity.

$$
a=20-40\cdot b
$$

$$
a\approx 20-40\times 0.2
$$

$$
a\approx 12\,\text{MWh}
$$

### Heat response per degree-day

The third calibration day has 40 tonnes at 4 °C. Divide excess energy by the positive daily heating exposure.

$$
c=\frac{E_c-a-40\cdot b}{T_b-4}
$$

$$
c\approx \frac{32-12-40\times 0.2}{16-4}
$$

$$
c\approx 1\,\text{MWh/(K d)}
$$

### Predicted validation consumption

A separate day at 12 °C and 60 tonnes was excluded from the fit.

$$
E_v=a+60\cdot b+c\cdot \max\left(0,T_b-12\right)
$$

$$
E_v\approx 12+60\times 0.2+1\times \max\left(0,16-12\right)
$$

$$
E_v\approx 28\,\text{MWh}
$$

### Validation residual

The independent reading was 28 MWh. Positive residual means underprediction.

$$
e_v=28-E_v
$$

$$
e_v\approx 28-28
$$

$$
e_v\approx 0\,\text{MWh}
$$

### Reporting heating exposure

Use the temperature difference below the balance point for one day.

$$
D=\max\left(0,T_b-T\right)
$$

$$
D\approx \max\left(0,16-10\right)
$$

$$
D\approx 6\,\text{K d}
$$

### Adjusted reporting baseline

Evaluate the frozen model at actual reporting conditions.

$$
E_b=a+b\cdot M+c\cdot D
$$

$$
E_b\approx 12+0.2\times 50+1\times 6
$$

$$
E_b\approx 28\,\text{MWh}
$$

### Apparent avoided energy

Subtract reporting use. A positive result requires validation before attribution.

$$
S=E_b-E_r
$$

$$
S\approx 28-23
$$

$$
S\approx 5\,\text{MWh}
$$

### Temperature outside training range

Measure how far the weather predictor extends beyond the calibration extrema of 4 and 20 °C.

$$
d_T=\max\left(0,\max\left(4-T,T-20\right)\right)
$$

$$
d_T\approx \max\left(0,\max\left(4-10,10-20\right)\right)
$$

$$
d_T\approx 0\,\text{K}
$$

### Output outside training range

Flag output beyond the warm-day production range. Even inside separate ranges, joint coverage can be poor.

$$
d_M=\max\left(0,\max\left(40-M,M-80\right)\right)
$$

$$
d_M\approx \max\left(0,\max\left(40-50,50-80\right)\right)
$$

$$
d_M\approx 0\,\text{t}
$$

The fitted weather slope is 1 MWh per degree-day. The validation residual is zero. The adjusted baseline of 28 MWh exceeds the reporting reading by 5 MWh. One validation day provides weak evidence.

## A 12 °C hinge with the same training fit

Retain all three calibration days and lower the assumed balance point to 12 °C. Use the same validation and reporting observations.

- Candidate heating balance point  $T_b=12\,\text{°C}$
- Reporting day mean temperature  $T=10\,\text{°C}$
- Reporting day output  $M=50\,\text{t}$
- Cold calibration day use  $E_c=32\,\text{MWh}$
- Reporting day reading  $E_r=23\,\text{MWh}$

### Production coefficient

Two 20 °C days use 20 and 28 MWh for 40 and 80 tonnes respectively. These days require no heating in the model.

$$
b=\frac{28-20}{80-40}
$$

$$
b\approx \frac{28-20}{80-40}
$$

$$
b\approx 0.2\,\text{MWh/t}
$$

### Daily intercept

Remove the production term from the first warm day. The intercept is a fitted quantity.

$$
a=20-40\cdot b
$$

$$
a\approx 20-40\times 0.2
$$

$$
a\approx 12\,\text{MWh}
$$

### Heat response per degree-day

The third calibration day has 40 tonnes at 4 °C. Divide excess energy by the positive daily heating exposure.

$$
c=\frac{E_c-a-40\cdot b}{T_b-4}
$$

$$
c\approx \frac{32-12-40\times 0.2}{12-4}
$$

$$
c\approx 1.5\,\text{MWh/(K d)}
$$

### Predicted validation consumption

A separate day at 12 °C and 60 tonnes was excluded from the fit.

$$
E_v=a+60\cdot b+c\cdot \max\left(0,T_b-12\right)
$$

$$
E_v\approx 12+60\times 0.2+1.5\times \max\left(0,12-12\right)
$$

$$
E_v\approx 24\,\text{MWh}
$$

### Validation residual

The independent reading was 28 MWh. Positive residual means underprediction.

$$
e_v=28-E_v
$$

$$
e_v\approx 28-24
$$

$$
e_v\approx 4\,\text{MWh}
$$

### Reporting heating exposure

Use the temperature difference below the balance point for one day.

$$
D=\max\left(0,T_b-T\right)
$$

$$
D\approx \max\left(0,12-10\right)
$$

$$
D\approx 2\,\text{K d}
$$

### Adjusted reporting baseline

Evaluate the frozen model at actual reporting conditions.

$$
E_b=a+b\cdot M+c\cdot D
$$

$$
E_b\approx 12+0.2\times 50+1.5\times 2
$$

$$
E_b\approx 25\,\text{MWh}
$$

### Apparent avoided energy

Subtract reporting use. A positive result requires validation before attribution.

$$
S=E_b-E_r
$$

$$
S\approx 25-23
$$

$$
S\approx 2\,\text{MWh}
$$

### Temperature outside training range

Measure how far the weather predictor extends beyond the calibration extrema of 4 and 20 °C.

$$
d_T=\max\left(0,\max\left(4-T,T-20\right)\right)
$$

$$
d_T\approx \max\left(0,\max\left(4-10,10-20\right)\right)
$$

$$
d_T\approx 0\,\text{K}
$$

### Output outside training range

Flag output beyond the warm-day production range. Even inside separate ranges, joint coverage can be poor.

$$
d_M=\max\left(0,\max\left(40-M,M-80\right)\right)
$$

$$
d_M\approx \max\left(0,\max\left(40-50,50-80\right)\right)
$$

$$
d_M\approx 0\,\text{t}
$$

The new weather slope of 1.5 still fits every training observation. It misses validation by 4 MWh and gives only 2 MWh of apparent savings. Collect more shoulder-season data before choosing a model.

## Plant Reality

### A plausible balance point fails a mild day

A contractor calibrates a weather adjustment from two warm runs and one cold run. Both proposed breakpoints reproduce those observations. The colder breakpoint implies a steeper heating slope. Which baseline should govern settlement on a mild production day?

The warm pair identifies the standing and output terms, leaving a single cold residual to determine the product of heating slope and exposure. Several hinges can fit that product exactly. An intermediate day exercises a different portion of the fitted curve and can distinguish these models.

Reconcile the field readings · Case B

### Production coefficient

Two 20 °C days use 20 and 28 MWh for 40 and 80 tonnes respectively. These days require no heating in the model.

$$
b=\frac{28-20}{80-40}
$$

$$
b\approx \frac{28-20}{80-40}
$$

$$
b\approx 0.2\,\text{MWh/t}
$$

### Heat response per degree-day

The third calibration day has 40 tonnes at 4 °C. Divide excess energy by the positive daily heating exposure.

$$
c=\frac{E_c-a-40\cdot b}{T_b-4}
$$

$$
c\approx \frac{32-12-40\times 0.2}{12-4}
$$

$$
c\approx 1.5\,\text{MWh/(K d)}
$$

### Predicted validation consumption

A separate day at 12 °C and 60 tonnes was excluded from the fit.

$$
E_v=a+60\cdot b+c\cdot \max\left(0,T_b-12\right)
$$

$$
E_v\approx 12+60\times 0.2+1.5\times \max\left(0,12-12\right)
$$

$$
E_v\approx 24\,\text{MWh}
$$

### Validation residual

The independent reading was 28 MWh. Positive residual means underprediction.

$$
e_v=28-E_v
$$

$$
e_v\approx 28-24
$$

$$
e_v\approx 4\,\text{MWh}
$$

### What to measure

Confirm the outdoor sensor is shielded and record the same averaging window as the meter. Retrieve independent mild days at several production rates. Examine error versus both weather and load. A single held-out observation is a useful rejection test but a weak basis for certifying the surviving model.

### Operating decision

The 12 °C alternative predicts 24 MWh for a measured 28 MWh. Its 4 MWh miss exceeds the 2 MWh teaching allowance. Freeze a candidate only after additional blocked validation. Retain the failed model as an indication of how strongly a claimed saving depends on the assumed hinge.

## Lab

Partition weather and throughput effects. Compare predicted demand with measured energy under a frozen baseline.

Require a nonnegative estimated saving and absolute holdout error no larger than 2 MWh. Check extrapolation separately.

Document a model, its training range and its performance on an unseen period.

## Check your reasoning

### What residual variance can be reported from those observations?

The three calibration residuals are all zero.

Three observations minus three fitted coefficients leaves zero residual degrees of freedom conditional on the hinge. The variance estimator would divide zero by zero. Obtain additional independent observations before quantifying scatter.

### Can the predicted consumption be accepted automatically?

A cold reporting day has 40 t of output and outdoor temperature 0 °C under the 16 °C model.

The estimate is 12 plus 8 plus 16, or 36 MWh. The temperature lies 4 K below the coldest calibration day. Check backup heating and control changes before accepting the extrapolation.

### What distinguishes the two proposed fits?

The 12 °C validation day uses 28 MWh for 60 tonnes.

Both give 24 MWh before heating. The 16 °C model adds 4 MWh and the 12 °C model adds zero. The latter underpredicts by 4 MWh on a day excluded from calibration. More such observations are needed to verify generalization.

### Does the cold reporting day support a preliminary saving after validation?

Start from case A. Set Reporting day output = 46 t, Reporting day mean temperature = 8 °C. Require a nonnegative estimated saving and absolute holdout error no larger than 2 MWh. Check extrapolation separately.

### Production coefficient

Two 20 °C days use 20 and 28 MWh for 40 and 80 tonnes respectively. These days require no heating in the model.

$$
b=\frac{28-20}{80-40}
$$

$$
b\approx \frac{28-20}{80-40}
$$

$$
b\approx 0.2\,\text{MWh/t}
$$

### Daily intercept

Remove the production term from the first warm day. The intercept is a fitted quantity.

$$
a=20-40\cdot b
$$

$$
a\approx 20-40\times 0.2
$$

$$
a\approx 12\,\text{MWh}
$$

### Heat response per degree-day

The third calibration day has 40 tonnes at 4 °C. Divide excess energy by the positive daily heating exposure.

$$
c=\frac{E_c-a-40\cdot b}{T_b-4}
$$

$$
c\approx \frac{32-12-40\times 0.2}{16-4}
$$

$$
c\approx 1\,\text{MWh/(K d)}
$$

### Predicted validation consumption

A separate day at 12 °C and 60 tonnes was excluded from the fit.

$$
E_v=a+60\cdot b+c\cdot \max\left(0,T_b-12\right)
$$

$$
E_v\approx 12+60\times 0.2+1\times \max\left(0,16-12\right)
$$

$$
E_v\approx 28\,\text{MWh}
$$

### Validation residual

The independent reading was 28 MWh. Positive residual means underprediction.

$$
e_v=28-E_v
$$

$$
e_v\approx 28-28
$$

$$
e_v\approx 0\,\text{MWh}
$$

### Reporting heating exposure

Use the temperature difference below the balance point for one day.

$$
D=\max\left(0,T_b-T\right)
$$

$$
D\approx \max\left(0,16-8\right)
$$

$$
D\approx 8\,\text{K d}
$$

### Adjusted reporting baseline

Evaluate the frozen model at actual reporting conditions.

$$
E_b=a+b\cdot M+c\cdot D
$$

$$
E_b\approx 12+0.2\times 46+1\times 8
$$

$$
E_b\approx 29.2\,\text{MWh}
$$

### Apparent avoided energy

Subtract reporting use. A positive result requires validation before attribution.

$$
S=E_b-E_r
$$

$$
S\approx 29.2-23
$$

$$
S\approx 6.2\,\text{MWh}
$$

Adjusted reporting baseline = 29.2 MWh. Apparent avoided energy = 6.2 MWh. The selected test passes. The validation residual is zero and the adjusted saving is 6.2 MWh. This is evidence from one held-out point. Repeat the test on independent shifts and weather regimes.

### Can a positive estimate survive both the mild-day check and the production-range test?

Start from case B. Set Reporting day output = 82 t, Reporting day mean temperature = 19 °C. Require a nonnegative estimated saving and absolute holdout error no larger than 2 MWh. Check extrapolation separately.

### Production coefficient

Two 20 °C days use 20 and 28 MWh for 40 and 80 tonnes respectively. These days require no heating in the model.

$$
b=\frac{28-20}{80-40}
$$

$$
b\approx \frac{28-20}{80-40}
$$

$$
b\approx 0.2\,\text{MWh/t}
$$

### Daily intercept

Remove the production term from the first warm day. The intercept is a fitted quantity.

$$
a=20-40\cdot b
$$

$$
a\approx 20-40\times 0.2
$$

$$
a\approx 12\,\text{MWh}
$$

### Heat response per degree-day

The third calibration day has 40 tonnes at 4 °C. Divide excess energy by the positive daily heating exposure.

$$
c=\frac{E_c-a-40\cdot b}{T_b-4}
$$

$$
c\approx \frac{32-12-40\times 0.2}{12-4}
$$

$$
c\approx 1.5\,\text{MWh/(K d)}
$$

### Predicted validation consumption

A separate day at 12 °C and 60 tonnes was excluded from the fit.

$$
E_v=a+60\cdot b+c\cdot \max\left(0,T_b-12\right)
$$

$$
E_v\approx 12+60\times 0.2+1.5\times \max\left(0,12-12\right)
$$

$$
E_v\approx 24\,\text{MWh}
$$

### Validation residual

The independent reading was 28 MWh. Positive residual means underprediction.

$$
e_v=28-E_v
$$

$$
e_v\approx 28-24
$$

$$
e_v\approx 4\,\text{MWh}
$$

### Reporting heating exposure

Use the temperature difference below the balance point for one day.

$$
D=\max\left(0,T_b-T\right)
$$

$$
D\approx \max\left(0,12-19\right)
$$

$$
D\approx 0\,\text{K d}
$$

### Adjusted reporting baseline

Evaluate the frozen model at actual reporting conditions.

$$
E_b=a+b\cdot M+c\cdot D
$$

$$
E_b\approx 12+0.2\times 82+1.5\times 0
$$

$$
E_b\approx 28.4\,\text{MWh}
$$

### Apparent avoided energy

Subtract reporting use. A positive result requires validation before attribution.

$$
S=E_b-E_r
$$

$$
S\approx 28.4-23
$$

$$
S\approx 5.4\,\text{MWh}
$$

Adjusted reporting baseline = 28.4 MWh. Apparent avoided energy = 5.4 MWh. The selected test fails. The 5.4 MWh point saving depends on a model that misses validation by 4 MWh. Production also exceeds the calibration range by 2 t. Withhold the claim until both issues are resolved.

**Pitfall** · Choose the hinge that maximizes reported savings.

Select and freeze candidates using pre-retrofit evidence and physically plausible controls.

**Pitfall** · Assume the balance point equals the thermostat setting.

Internal gains and heat loss determine when external heating must begin.

**Pitfall** · Treat zero in-sample error as proof of accuracy.

Check degrees of freedom, chronological validation and coverage of reporting conditions.

### Predict the map trial

Keep all case A settings except Reporting day output = 88 t and Reporting day mean temperature = 4 °C. How will Adjusted reporting baseline change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Reporting day output set to 20 t. Keep the other inputs fixed. Find Adjusted reporting baseline (MWh).

1.2 · Use case A with Reporting day output set to 40 t. Keep the other inputs fixed. Find Adjusted reporting baseline (MWh).

1.3 · Use case A with Reporting day output set to 62 t. Keep the other inputs fixed. Find Adjusted reporting baseline (MWh).

1.4 · Use case A with Reporting day output set to 80 t. Keep the other inputs fixed. Find Adjusted reporting baseline (MWh).

1.5 · Use case A with Reporting day output set to 100 t. Keep the other inputs fixed. Find Adjusted reporting baseline (MWh).

## Practice 2

2.1 · Use case B with Reporting day mean temperature set to 0 °C. Keep the other inputs fixed. Find Apparent avoided energy (MWh).

2.2 · Use case B with Reporting day mean temperature set to 2 °C. Keep the other inputs fixed. Find Apparent avoided energy (MWh).

2.3 · Use case B with Reporting day mean temperature set to 5 °C. Keep the other inputs fixed. Find Apparent avoided energy (MWh).

2.4 · Use case B with Reporting day mean temperature set to 9 °C. Keep the other inputs fixed. Find Apparent avoided energy (MWh).

2.5 · Use case B with Reporting day mean temperature set to 25 °C. Keep the other inputs fixed. Find Apparent avoided energy (MWh).

## Knowledge check

1. What causes a lower heating balance point at fixed loss coefficient and setpoint?

- A. Greater useful internal gains
- B. A shorter reporting period alone
- C. A larger metering multiplier
- D. A higher electricity tariff

2. Which observation best separates the candidate hinges in this example?

- A. A third identical 20 °C day at 40 tonnes
- B. A day near the heating transition with known production
- C. Another exact copy of the 4 °C calibration day
- D. A gas price observation

3. Why might steam use be an inappropriate predictor for an insulation project?

- A. Insulation can change steam demand directly
- B. Steam always has fixed enthalpy
- C. Steam cannot be metered
- D. Regression accepts weather only

4. What does a positive validation residual mean?

- A. The production sensor is certainly wrong
- B. The model predicted too little energy
- C. The model overpredicted use
- D. A retrofit has saved energy

5. Given Cold calibration day use = 29.5 MWh, Daily intercept = 12 MWh, Production coefficient = 0.2 MWh/t, Candidate heating balance point = 11 °C, find Heat response per degree-day.

- A. 4.785714 MWh/(K d)
- B. -26.07143 MWh/(K d)
- C. 3.642857 MWh/(K d)
- D. 1.357143 MWh/(K d)

6. Given Adjusted reporting baseline = 18.8 MWh, Reporting day reading = 18.5 MWh, find Apparent avoided energy.

- A. 0.5196152 MWh
- B. 0.2727273 MWh
- C. 0.3 MWh
- D. 0.1732051 MWh

7. Given Daily intercept = 12 MWh, Production coefficient = 0.2 MWh/t, Reporting day output = 90 t, Heat response per degree-day = 1.3703703704 MWh/(K d), Reporting heating exposure = 0 K d, find Adjusted reporting baseline.

- A. 19 MWh
- B. -6 MWh
- C. 12.00222 MWh
- D. 30 MWh

8. Given Reporting day output = 98 t, find Output outside training range.

- A. 39 t
- B. 138 t
- C. 18 t
- D. 178 t

## Research extension

Fit a heating hinge on a year of daily data. Compare chronological and random validation, inspect residuals by operating mode and test a production-dependent balance point. Identify observations that would reverse the selected model.

## References

- [US Dept. of Energy • Analysis of Pre-Retrofit Building and Utility Data](https://www1.eere.energy.gov/buildings/publications/pdfs/building_america/analysis-pre-building-utility-data.pdf)
- [NIST • Assessing model fit](https://itl.nist.gov/div898/handbook/pmd/section4/pmd44.htm)
- [US Dept. of Energy • Establish baselines](https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_8.html)

# EEC05 · Monitoring and fault detection

## Is a persistent deviation a fault or a meter offset?

- Construct signed residuals from a frozen energy baseline.
- Calculate a one-sided cumulative score and the first threshold crossing.
- Distinguish a continuous measurement offset from a load tied to operating hours.
- Design an idle-period check and describe how to test an alarm for false alarms on healthy data.

## Separate a physical event from its indication

A compressed-air leak downstream of a production isolation valve consumes power only when the process branch is live. A positive meter offset can remain throughout the week. The utility dashboard aggregates both effects into the same weekly number. The first task is to identify a period when one mechanism should disappear and the other should remain. In this example the planned idle interval provides that contrast.

A physical load is not necessarily a fault. Additional sanitation or an unusually wet feed may require more energy to provide the agreed service. Compare indications with a baseline that accounts for routine production and weather variation. Retain a separate record of exceptional events. A persistent residual is evidence of disagreement between the model and the observed system. Locating the cause requires another measurement.

![EEC05 · Monitoring and fault detection](EEC05_equipment.svg)

The area under each trace is excess energy. For illustration, the week puts all production before the dashed line. The process loss stops at shutdown. The meter offset accrues through all 168 hours.

## Give residuals a sign and a clock

Use indicated consumption minus expected consumption. A positive difference then points toward an apparent excess. Apply the same convention throughout the reporting pipeline, including annotations on trend plots. A reversed convention can make a successful retrofit look like persistent waste. Avoid summing power samples as if they were energies. Multiply by interval duration and preserve the applicable time zone.

A fixed weekly schedule makes two mechanisms difficult to distinguish. At 100 operating hours a 10 kW process fault contributes 1,000 kWh. A 6 kW measurement offset contributes 1,008 kWh over 168 hours. Increasing the number of identical weeks adds little diagnostic information when the eight-kWh difference is small relative to ordinary variation. A change in operating hours produces a much larger and more discriminating signal.

![EEC05 · Monitoring and fault detection](EEC05_detail.svg)

The trajectories nearly coincide. A small difference between cumulative totals is a weak diagnostic. Compare simultaneous readings during idle operation.

## Interpret a one-sided detector

A signed cumulative plot adds positive and negative deviations without restriction. Its slope reveals persistent disagreement and its endpoint records the net energy discrepancy. A one-sided positive CUSUM answers a different question. It retains evidence for excess use, subtracts an allowance each week and drops the evidence back to zero when accumulated negative contributions dominate.

The allowance controls which shifts build sustained evidence. If a typical observation exceeds the allowance by 600 kWh, the detector climbs by 600 kWh per uninterrupted week. A threshold controls how much evidence is needed to launch an investigation. These settings have distinct effects. Increasing the threshold delays a sustained alarm. Raising the allowance to exceed the typical change can stop sustained accumulation altogether. Neither setting changes the underlying physical energy demand.

![EEC05 · Monitoring and fault detection](EEC05_study.svg)

Vary Persistent extra load with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Follow a sequence through recovery

The first week of case A contributes 1,000 kWh above expected use. Deducting 400 kWh leaves a score of 600. The exceptional second week subtracts 800 kWh from the ordinary residual. Measured consumption is still 200 kWh above expected, yet the detector falls because that excess is smaller than its allowance. The weekly residual and the change in detector score can therefore have opposite signs.

Plot each intermediate score when reconstructing an alarm. A high score early in the period can disappear before the end. The maximum retained by the simulator determines whether the recording crossed the criterion at any time. In an operating system, document whether an alarm latches, how the evidence is stored and when an authorized reset begins a fresh sequence.

![Two residuals that look alike](EEC05_principle.svg)

**Figure 4 · Two residuals that look alike.** Week four positive CUSUM rises by 32 kWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Choose a measurement that separates hypotheses

Compare a synchronized independent reference with the suspect meter in low-load and high-load periods. A nearly constant kW difference over both periods supports an offset. A difference proportional to power suggests a ratio or scaling error. If the meters agree but consumption remains above baseline only when a branch operates, investigate the physical branch and the predictor for its service.

An idle comparison is reliable only when the real standby load is understood. An air compressor cycling to maintain header pressure, a heater protecting an outdoor line or a scheduled refrigeration defrost may be entirely absent from the production schedule. Trace independent signals such as valve state, pressure and compressor current. Check whether a residual persists in a known, stable operating state before assigning it to instrumentation.

![What pushes the four-week score up?](EEC05_decision.svg)

**Figure 5 · What pushes the four-week score up?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Investigate if any weekly cumulative statistic reaches the threshold. Passing means an investigation is triggered. Use the operating map to check the decision criteria.

![Operating map · Week four positive CUSUM](EEC05_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Persistent extra load and vertically for Main meter offset. Investigate if any weekly cumulative statistic reaches the threshold. Passing means an investigation is triggered. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Set the threshold from operational consequences

A low threshold finds small disturbances quickly but can dispatch staff during ordinary variation. A high threshold reduces nuisance investigations at the cost of longer unnoticed operation. Back-test candidate settings on a healthy period with no known faults. Retain seasonal structure and runs of correlated errors. Separately inject realistic shifts and calculate the fraction found within an operationally useful period.

The most useful alarm report names the earliest crossing, the affected service, the cumulative energy discrepancy and the next discriminating measurement. After correction, compare the residual with independent healthy behaviour before resetting the detector. Updating the baseline automatically while a fault is active can train the system to treat waste as an expected part of operation.

## Scope

This deterministic four-week detector isolates two fault signatures. Assume no daylight-saving transition, an unchanged baseline and a continuous additive meter bias. Select thresholds using independent healthy histories and validate time to detection under representative faults.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $L$ | Persistent extra load | kW | waste |
| $b$ | Main meter offset | kW | bias |
| $t$ | Production hours per week | h | hours |
| $k$ | Weekly allowance | kWh | allow |
| $H$ | Investigation threshold | kWh | threshold |
| $u$ | Week two exceptional residual | kWh | event |
| $E_p$ | Physical excess per week | kWh | process |
| $E_m$ | Apparent meter excess per week | kWh | instrument |
| $r$ | Ordinary weekly residual | kWh | normal |
| $C_1$ | Week one positive CUSUM | kWh | first |
| $C_2$ | Week two positive CUSUM | kWh | second |
| $C_3$ | Week three positive CUSUM | kWh | third |
| $C_4$ | Week four positive CUSUM | kWh | fourth |
| $D$ | Four-week maximum above threshold | kWh | margin |
| $R$ | Four-week signed residual | kWh | total |
| $R_o$ | Weekly offset during idle time | kWh | off |

A continuous kW offset acts over 168 hours weekly. Each detector score, allowance and alert threshold must be in kWh.

$$
E_p=L\cdot t
$$

The extra process load is present only while the line runs.

$$
E_m=168\cdot b
$$

A continuous indication offset acts for all 168 hours of a normal seven-day week.

$$
r=E_p+E_m
$$

Subtract the frozen baseline from the indicated total. Both physical and instrument effects survive.

$$
C_1=\max\left(0,r-k\right)
$$

Start the one-sided detector at zero and deduct its weekly allowance.

$$
C_2=\max\left(0,C_1+r+u-k\right)
$$

The exceptional residual is additive only in week two. Reset a negative running score to zero.

$$
C_3=\max\left(0,C_2+r-k\right)
$$

Restore normal residual conditions and keep the detector running.

$$
C_4=\max\left(0,C_3+r-k\right)
$$

Continue scoring without an alarm reset for this retrospective comparison.

$$
D=\max\left(\max\left(C_1,C_2\right),\max\left(C_3,C_4\right)\right)-H
$$

A nonnegative margin calls for investigation at the first week reaching the threshold.

$$
R=4\cdot r+u
$$

Sum raw deviations before the allowance and detector resets. This figure includes measurement error.

$$
R_o=b\cdot \left(168-t\right)
$$

An independent idle-period comparison can expose a continuous offset if all real base loads are accounted for.

## Derivation

### Build the weekly observation

An extra load $L$ for $t$ hours contributes $Lt$. A constant bias $b$ contributes $168b$. The residual for week $j$ is $r_j=Lt+168b+u_j$ where only the second week has a supplied exceptional term. A signed total over four weeks is $4(Lt+168b)+u_2$.

### Derive the reset rule

Consider all recent runs ending this week and choose the largest sum of residuals after subtracting $k$ per observation. The best nonempty run extends the best prior run or begins now. Including the empty run gives $C_j=\max(0,C_{j-1}+r_j-k)$ with $C_0=0$. A reset discards earlier negative history.

### Predict the first crossing

For a constant residual $r>k$ without noise, $C_j=j(r-k)$ and the first threshold crossing is $\lceil H/(r-k)\rceil$. At 1,000 kWh per week with a 400 kWh allowance and a 1,800 kWh threshold, three ordinary weeks suffice. Insert the exceptional observation and recalculate the path.

## Go deeper

### Break a measurement ambiguity experimentally

For two schedules, $r_1-r_2=L(t_1-t_2)$ when bias is unchanged. At 100 and 60 hours, residuals of 1,000 and 600 kWh imply 10 kW of process loss and zero offset. Equal residuals of 1,008 kWh imply zero extra operating load and a 6 kW bias under this two-cause model.

### Compare exponential smoothing

An exponentially weighted moving average follows $Z_j=\lambda r_j+(1-\lambda)Z_{j-1}$. At a constant shift $r$ from zero, $Z_j=r[1-(1-\lambda)^j]$. With a weight of 0.2, four weeks reveal 59.04% of a sustained shift. This smoother estimates a level, whereas the CUSUM score can grow without bound.

### Calibrate the false-alarm burden

Divide a long healthy residual history into blocks long enough to preserve correlated runs. Resample blocks into synthetic years, start the detector at zero and record the first crossing in each year. Estimate the probability of at least one alarm. Repeat after injecting a known shift and compare the distribution of delay. Four teaching observations cannot estimate these operating characteristics.

## Persistent line loss

An additional 10 kW runs for 100 hours per week. An exceptional −800 kWh residual occurs in week two. The billing meter has no offset.

- Persistent extra load  $L=10\,\text{kW}$
- Main meter offset  $b=0\,\text{kW}$
- Production hours per week  $t=100\,\text{h}$
- Weekly allowance  $k=400\,\text{kWh}$
- Investigation threshold  $H=1800\,\text{kWh}$
- Week two exceptional residual  $u=-800\,\text{kWh}$

### Physical excess per week

The extra process load is present only while the line runs.

$$
E_p=L\cdot t
$$

$$
E_p\approx 10\times 100
$$

$$
E_p\approx 1000\,\text{kWh}
$$

### Apparent meter excess per week

A continuous indication offset acts for all 168 hours of a normal seven-day week.

$$
E_m=168\cdot b
$$

$$
E_m\approx 168\times 0
$$

$$
E_m\approx 0\,\text{kWh}
$$

### Ordinary weekly residual

Subtract the frozen baseline from the indicated total. Both physical and instrument effects survive.

$$
r=E_p+E_m
$$

$$
r\approx 1000+0
$$

$$
r\approx 1000\,\text{kWh}
$$

### Week one positive CUSUM

Start the one-sided detector at zero and deduct its weekly allowance.

$$
C_1=\max\left(0,r-k\right)
$$

$$
C_1\approx \max\left(0,1000-400\right)
$$

$$
C_1\approx 600\,\text{kWh}
$$

### Week two positive CUSUM

The exceptional residual is additive only in week two. Reset a negative running score to zero.

$$
C_2=\max\left(0,C_1+r+u-k\right)
$$

$$
C_2\approx \max\left(0,600+1000+(-800)-400\right)
$$

$$
C_2\approx 400\,\text{kWh}
$$

### Week three positive CUSUM

Restore normal residual conditions and keep the detector running.

$$
C_3=\max\left(0,C_2+r-k\right)
$$

$$
C_3\approx \max\left(0,400+1000-400\right)
$$

$$
C_3\approx 1000\,\text{kWh}
$$

### Week four positive CUSUM

Continue scoring without an alarm reset for this retrospective comparison.

$$
C_4=\max\left(0,C_3+r-k\right)
$$

$$
C_4\approx \max\left(0,1000+1000-400\right)
$$

$$
C_4\approx 1600\,\text{kWh}
$$

### Four-week maximum above threshold

A nonnegative margin calls for investigation at the first week reaching the threshold.

$$
D=\max\left(\max\left(C_1,C_2\right),\max\left(C_3,C_4\right)\right)-H
$$

$$
D\approx \max\left(\max\left(600,400\right),\max\left(1000,1600\right)\right)-1800
$$

$$
D\approx -200\,\text{kWh}
$$

### Four-week signed residual

Sum raw deviations before the allowance and detector resets. This figure includes measurement error.

$$
R=4\cdot r+u
$$

$$
R\approx 4\times 1000+(-800)
$$

$$
R\approx 3200\,\text{kWh}
$$

### Weekly offset during idle time

An independent idle-period comparison can expose a continuous offset if all real base loads are accounted for.

$$
R_o=b\cdot \left(168-t\right)
$$

$$
R_o\approx 0\times \left(168-100\right)
$$

$$
R_o\approx 0\,\text{kWh}
$$

Scores are 600, 400, 1,000 and 1,600 kWh. The 1,800 kWh threshold is never reached even though the added load consumes 4,000 kWh. A quiet alarm cannot rule out waste.

## An offset that imitates a fault

Remove the extra process load and add a continuous 6 kW meter offset. Keep the same exceptional week and schedule.

- Persistent extra load  $L=0\,\text{kW}$
- Main meter offset  $b=6\,\text{kW}$
- Production hours per week  $t=100\,\text{h}$
- Weekly allowance  $k=400\,\text{kWh}$
- Investigation threshold  $H=1800\,\text{kWh}$
- Week two exceptional residual  $u=-800\,\text{kWh}$

### Physical excess per week

The extra process load is present only while the line runs.

$$
E_p=L\cdot t
$$

$$
E_p\approx 0\times 100
$$

$$
E_p\approx 0\,\text{kWh}
$$

### Apparent meter excess per week

A continuous indication offset acts for all 168 hours of a normal seven-day week.

$$
E_m=168\cdot b
$$

$$
E_m\approx 168\times 6
$$

$$
E_m\approx 1008\,\text{kWh}
$$

### Ordinary weekly residual

Subtract the frozen baseline from the indicated total. Both physical and instrument effects survive.

$$
r=E_p+E_m
$$

$$
r\approx 0+1008
$$

$$
r\approx 1008\,\text{kWh}
$$

### Week one positive CUSUM

Start the one-sided detector at zero and deduct its weekly allowance.

$$
C_1=\max\left(0,r-k\right)
$$

$$
C_1\approx \max\left(0,1008-400\right)
$$

$$
C_1\approx 608\,\text{kWh}
$$

### Week two positive CUSUM

The exceptional residual is additive only in week two. Reset a negative running score to zero.

$$
C_2=\max\left(0,C_1+r+u-k\right)
$$

$$
C_2\approx \max\left(0,608+1008+(-800)-400\right)
$$

$$
C_2\approx 416\,\text{kWh}
$$

### Week three positive CUSUM

Restore normal residual conditions and keep the detector running.

$$
C_3=\max\left(0,C_2+r-k\right)
$$

$$
C_3\approx \max\left(0,416+1008-400\right)
$$

$$
C_3\approx 1024\,\text{kWh}
$$

### Week four positive CUSUM

Continue scoring without an alarm reset for this retrospective comparison.

$$
C_4=\max\left(0,C_3+r-k\right)
$$

$$
C_4\approx \max\left(0,1024+1008-400\right)
$$

$$
C_4\approx 1632\,\text{kWh}
$$

### Four-week maximum above threshold

A nonnegative margin calls for investigation at the first week reaching the threshold.

$$
D=\max\left(\max\left(C_1,C_2\right),\max\left(C_3,C_4\right)\right)-H
$$

$$
D\approx \max\left(\max\left(608,416\right),\max\left(1024,1632\right)\right)-1800
$$

$$
D\approx -168\,\text{kWh}
$$

### Four-week signed residual

Sum raw deviations before the allowance and detector resets. This figure includes measurement error.

$$
R=4\cdot r+u
$$

$$
R\approx 4\times 1008+(-800)
$$

$$
R\approx 3232\,\text{kWh}
$$

### Weekly offset during idle time

An independent idle-period comparison can expose a continuous offset if all real base loads are accounted for.

$$
R_o=b\cdot \left(168-t\right)
$$

$$
R_o\approx 6\times \left(168-100\right)
$$

$$
R_o\approx 408\,\text{kWh}
$$

The detector ends at 1,632 kWh with no alarm, almost matching case A. Check the 408 kWh weekly idle discrepancy against an independent meter. The four-week residual alone cannot identify the cause.

## Plant Reality

### The line is off and the deviation continues

A four-week chart almost reaches its alert threshold. The shift supervisor suspects an extra 10 kW load while production runs. Instrument maintenance suspects a constant 6 kW bias. Over 100 operating hours in a 168-hour week, those explanations give almost identical weekly totals.

A one-sided cumulative detector discounts ordinary scatter and resets when a negative excursion exhausts accumulated evidence. It deliberately loses some information about when the excess occurred. An independent trace during the quiet hours restores that timing information.

Reconcile the field readings · Case B

### Ordinary weekly residual

Subtract the frozen baseline from the indicated total. Both physical and instrument effects survive.

$$
r=E_p+E_m
$$

$$
r\approx 0+1008
$$

$$
r\approx 1008\,\text{kWh}
$$

### Week two positive CUSUM

The exceptional residual is additive only in week two. Reset a negative running score to zero.

$$
C_2=\max\left(0,C_1+r+u-k\right)
$$

$$
C_2\approx \max\left(0,608+1008+(-800)-400\right)
$$

$$
C_2\approx 416\,\text{kWh}
$$

### Week four positive CUSUM

Continue scoring without an alarm reset for this retrospective comparison.

$$
C_4=\max\left(0,C_3+r-k\right)
$$

$$
C_4\approx \max\left(0,1024+1008-400\right)
$$

$$
C_4\approx 1632\,\text{kWh}
$$

### Weekly offset during idle time

An independent idle-period comparison can expose a continuous offset if all real base loads are accounted for.

$$
R_o=b\cdot \left(168-t\right)
$$

$$
R_o\approx 6\times \left(168-100\right)
$$

$$
R_o\approx 408\,\text{kWh}
$$

### What to measure

Find the 68 idle hours using production status rather than a calendar assumption. Compare an independent portable register against the installed meter. Real cooling or tracing can also continue through shutdown. A discrepancy between meters on the same feeder is stronger evidence of bias than a nonzero nighttime load alone.

### Operating decision

The bias case predicts 408 kWh of false idle energy per week. A run-only excess predicts zero in that window. Investigate this low-cost discriminator before authorizing equipment work. Document the exceptional second week separately and keep the alarm threshold fixed during the investigation.

## Lab

Trace the accumulation of small errors and design a diagnostic check before sending a maintenance team.

Investigate if any weekly cumulative statistic reaches the threshold. Passing means an investigation is triggered.

Define the alarm, an independent confirmation test and a reset rule.

## Check your reasoning

### Which idle discrepancy should a reference meter reveal?

A 6 kW offset persists across all 68 idle hours.

Multiply 6 kW by 68 hours to get 408 kWh. Compare matched readings after accounting for actual idle demand. A genuine operating-only load contributes zero in those hours.

### Why does the score fall when the meter still reads high?

The detector starts at 600 kWh and this week the raw excess is 200 kWh.

Deduct the 400 kWh allowance to get a −200 kWh increment. Add it to 600 kWh for a new score of 400 kWh. The energy ledger still records a positive 200 kWh residual.

### Which energy should be used for the repair estimate?

Four weeks each contain a 10 kW loss over 100 hours. In week two only, a separate event contributes −800 kWh. Start the detector at zero and allow 400 kWh per week.

The physical fault consumes 4,000 kWh. The signed residual is 3,200 kWh and the final detector score is 1,600 kWh. Estimate repair savings from the independently verified load and schedule.

### When should the team investigate, and what evidence persists with production off?

Start from case A. Set Persistent extra load = 8 kW, Main meter offset = 4.5 kW. Investigate if any weekly cumulative statistic reaches the threshold. Passing means an investigation is triggered.

### Physical excess per week

The extra process load is present only while the line runs.

$$
E_p=L\cdot t
$$

$$
E_p\approx 8\times 100
$$

$$
E_p\approx 800\,\text{kWh}
$$

### Apparent meter excess per week

A continuous indication offset acts for all 168 hours of a normal seven-day week.

$$
E_m=168\cdot b
$$

$$
E_m\approx 168\times 4.5
$$

$$
E_m\approx 756\,\text{kWh}
$$

### Ordinary weekly residual

Subtract the frozen baseline from the indicated total. Both physical and instrument effects survive.

$$
r=E_p+E_m
$$

$$
r\approx 800+756
$$

$$
r\approx 1556\,\text{kWh}
$$

### Week one positive CUSUM

Start the one-sided detector at zero and deduct its weekly allowance.

$$
C_1=\max\left(0,r-k\right)
$$

$$
C_1\approx \max\left(0,1556-400\right)
$$

$$
C_1\approx 1156\,\text{kWh}
$$

### Week two positive CUSUM

The exceptional residual is additive only in week two. Reset a negative running score to zero.

$$
C_2=\max\left(0,C_1+r+u-k\right)
$$

$$
C_2\approx \max\left(0,1156+1556+(-800)-400\right)
$$

$$
C_2\approx 1512\,\text{kWh}
$$

### Week three positive CUSUM

Restore normal residual conditions and keep the detector running.

$$
C_3=\max\left(0,C_2+r-k\right)
$$

$$
C_3\approx \max\left(0,1512+1556-400\right)
$$

$$
C_3\approx 2668\,\text{kWh}
$$

### Week four positive CUSUM

Continue scoring without an alarm reset for this retrospective comparison.

$$
C_4=\max\left(0,C_3+r-k\right)
$$

$$
C_4\approx \max\left(0,2668+1556-400\right)
$$

$$
C_4\approx 3824\,\text{kWh}
$$

### Four-week maximum above threshold

A nonnegative margin calls for investigation at the first week reaching the threshold.

$$
D=\max\left(\max\left(C_1,C_2\right),\max\left(C_3,C_4\right)\right)-H
$$

$$
D\approx \max\left(\max\left(1156,1512\right),\max\left(2668,3824\right)\right)-1800
$$

$$
D\approx 2024\,\text{kWh}
$$

### Weekly offset during idle time

An independent idle-period comparison can expose a continuous offset if all real base loads are accounted for.

$$
R_o=b\cdot \left(168-t\right)
$$

$$
R_o\approx 4.5\times \left(168-100\right)
$$

$$
R_o\approx 306\,\text{kWh}
$$

Week four positive CUSUM = 3824 kWh. Weekly offset during idle time = 306 kWh. The selected test passes. The statistic crosses 1,800 kWh in week three. A 306 kWh idle discrepancy survives even with production off. Compare against an independent meter before sending a repair crew.

### How early does the combined process and meter discrepancy trigger a review?

Start from case B. Set Persistent extra load = 19 kW, Main meter offset = 11.5 kW. Investigate if any weekly cumulative statistic reaches the threshold. Passing means an investigation is triggered.

### Physical excess per week

The extra process load is present only while the line runs.

$$
E_p=L\cdot t
$$

$$
E_p\approx 19\times 100
$$

$$
E_p\approx 1900\,\text{kWh}
$$

### Apparent meter excess per week

A continuous indication offset acts for all 168 hours of a normal seven-day week.

$$
E_m=168\cdot b
$$

$$
E_m\approx 168\times 11.5
$$

$$
E_m\approx 1932\,\text{kWh}
$$

### Ordinary weekly residual

Subtract the frozen baseline from the indicated total. Both physical and instrument effects survive.

$$
r=E_p+E_m
$$

$$
r\approx 1900+1932
$$

$$
r\approx 3832\,\text{kWh}
$$

### Week one positive CUSUM

Start the one-sided detector at zero and deduct its weekly allowance.

$$
C_1=\max\left(0,r-k\right)
$$

$$
C_1\approx \max\left(0,3832-400\right)
$$

$$
C_1\approx 3432\,\text{kWh}
$$

### Week two positive CUSUM

The exceptional residual is additive only in week two. Reset a negative running score to zero.

$$
C_2=\max\left(0,C_1+r+u-k\right)
$$

$$
C_2\approx \max\left(0,3432+3832+(-800)-400\right)
$$

$$
C_2\approx 6064\,\text{kWh}
$$

### Week three positive CUSUM

Restore normal residual conditions and keep the detector running.

$$
C_3=\max\left(0,C_2+r-k\right)
$$

$$
C_3\approx \max\left(0,6064+3832-400\right)
$$

$$
C_3\approx 9496\,\text{kWh}
$$

### Week four positive CUSUM

Continue scoring without an alarm reset for this retrospective comparison.

$$
C_4=\max\left(0,C_3+r-k\right)
$$

$$
C_4\approx \max\left(0,9496+3832-400\right)
$$

$$
C_4\approx 12928\,\text{kWh}
$$

### Four-week maximum above threshold

A nonnegative margin calls for investigation at the first week reaching the threshold.

$$
D=\max\left(\max\left(C_1,C_2\right),\max\left(C_3,C_4\right)\right)-H
$$

$$
D\approx \max\left(\max\left(3432,6064\right),\max\left(9496,12928\right)\right)-1800
$$

$$
D\approx 11128\,\text{kWh}
$$

### Weekly offset during idle time

An independent idle-period comparison can expose a continuous offset if all real base loads are accounted for.

$$
R_o=b\cdot \left(168-t\right)
$$

$$
R_o\approx 11.5\times \left(168-100\right)
$$

$$
R_o\approx 782\,\text{kWh}
$$

Week four positive CUSUM = 12928 kWh. Weekly offset during idle time = 782 kWh. The selected test passes. The first week alone reaches 3,432 kWh. The idle offset accounts for 782 kWh per week. Calibrate the meter and recompute the remaining deviation to separate the physical loss.

**Pitfall** · Value a CUSUM score as energy saved.

Allowances and resets alter the score. Reconstruct the energy balance separately.

**Pitfall** · Automatically refit immediately after an alarm.

An active fault can become embedded in expected consumption. Investigate first.

**Pitfall** · Assume meter bias disappears on shutdown.

Check the independent reference during idle periods as well as during operation.

### Predict the map trial

Keep all case A settings except Persistent extra load = 21 kW and Main meter offset = 12.5 kW. How will Week four positive CUSUM change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Persistent extra load set to 4 kW. Keep the other inputs fixed. Find Week four positive CUSUM (kWh).

1.2 · Use case A with Persistent extra load set to 9 kW. Keep the other inputs fixed. Find Week four positive CUSUM (kWh).

1.3 · Use case A with Persistent extra load set to 15 kW. Keep the other inputs fixed. Find Week four positive CUSUM (kWh).

1.4 · Use case A with Persistent extra load set to 20 kW. Keep the other inputs fixed. Find Week four positive CUSUM (kWh).

1.5 · Use case A with Persistent extra load set to 25 kW. Keep the other inputs fixed. Find Week four positive CUSUM (kWh).

## Practice 2

2.1 · Use case B with Main meter offset set to 0.5 kW. Keep the other inputs fixed. Find Weekly offset during idle time (kWh).

2.2 · Use case B with Main meter offset set to 4 kW. Keep the other inputs fixed. Find Weekly offset during idle time (kWh).

2.3 · Use case B with Main meter offset set to 8 kW. Keep the other inputs fixed. Find Weekly offset during idle time (kWh).

2.4 · Use case B with Main meter offset set to 11.5 kW. Keep the other inputs fixed. Find Weekly offset during idle time (kWh).

2.5 · Use case B with Main meter offset set to 15 kW. Keep the other inputs fixed. Find Weekly offset during idle time (kWh).

## Knowledge check

1. Which condition produces increasing evidence week after week in a noiseless positive CUSUM?

- A. A constant residual above the allowance
- B. A constant residual equal to the allowance
- C. A negative residual
- D. A zero residual

2. What distinguishes the two simulated mechanisms most directly?

- A. An independent measurement during idle hours
- B. The number of installed motors
- C. A plot of the month number
- D. The common billing rate

3. Why retain the maximum historical score?

- A. The final residual must equal the maximum
- B. Only the maximum equals true waste
- C. A prior crossing can be followed by a falling score
- D. The maximum identifies the faulty component

4. What is a risk of randomly shuffling healthy weekly residuals before calibration?

- A. It changes every residual’s sign
- B. It increases the measured energy total
- C. It destroys runs of correlated observations
- D. It guarantees an earlier alarm

5. Given Main meter offset = 7 kW, find Apparent meter excess per week.

- A. 168 kWh
- B. 1176 kWh
- C. 2036.892 kWh
- D. 678.9639 kWh

6. Given Week two positive CUSUM = 5914 kWh, Ordinary weekly residual = 4032 kWh, Weekly allowance = 750 kWh, find Week three positive CUSUM.

- A. 1132 kWh
- B. 3283 kWh
- C. 10696 kWh
- D. 9196 kWh

7. Given Week one positive CUSUM = 1836 kWh, Week two positive CUSUM = 4272 kWh, Week three positive CUSUM = 6108 kWh, Week four positive CUSUM = 7944 kWh, Investigation threshold = 2150 kWh, find Four-week maximum above threshold.

- A. 10094 kWh
- B. 5794 kWh
- C. 3958 kWh
- D. 7943 kWh

8. Given Main meter offset = 7 kW, Production hours per week = 100 h, find Weekly offset during idle time.

- A. 1169 kWh
- B. 68 kWh
- C. 1876 kWh
- D. 476 kWh

## Research extension

Compare signed cumulative totals, one-sided CUSUM and exponential smoothing under meter drift and a persistent process loss. Estimate false alarms and median detection delay on withheld data. Specify the independent signal required before authorizing a repair.

## References

- [NIST • CUSUM control chart](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/cusum.htm)
- [NIST • Autocorrelation plot](https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm)

# EEC06 · Motors and variable-speed drives

## Would a smaller motor save energy on this duty?

- Reconstruct shaft duty from simultaneous speed and torque measurements.
- Identify the fixed and load-dependent components of motor loss.
- Integrate motor, drive and standby demand over a duty cycle.
- Select a replacement subject to peak torque and thermal limits.

## Begin with what the shaft must deliver

A production line uses the same motor for mixing and transfer. Torque rises as a batch thickens, then falls after dilution. The plant records one nameplate rating, yet the operating point travels across a wide range. Over a small angular displacement the shaft supplies work equal to torque times the angle in radians. Dividing by elapsed time gives shaft power. A slow shaft carrying substantial torque may draw relatively little mechanical power while still heating the windings.

Define equivalent service before assigning any savings. In the laboratory comparison, both packages must deliver the same duration at each of two shaft loads. The drive provides control but receives no credit for reducing the required mechanical work. A proposal to reduce speed needs a separate test of mixing time, suspension, product quality or flow. Without this separation an attractive equipment comparison can quietly incorporate a production cut.

![EEC06 · Motors and variable-speed drives](EEC06_equipment.svg)

Case A at low load. Subtract converter and motor losses from the electrical input. Add stopped controls separately when estimating annual use.

## Where the rotor gets its torque

Three-phase stator currents establish a rotating magnetic field. A four-pole winding supplied at 60 Hz has a synchronous field speed of 1,800 revolutions per minute. A rotor turning at 1,764 revolutions per minute slips by 2%. The relative motion induces rotor current. Interaction with the field develops torque. As shaft load increases, slip usually increases over the stable low-slip operating range.

Air-gap power splits between rotor copper heating and converted mechanical power. At 2% slip, 2% of air-gap power becomes rotor copper heat in the elementary induction model. Stator losses occur upstream of this split. Bearing and windage losses occur before power reaches the coupling. A rotor speed measurement therefore cannot by itself establish wire-to-shaft efficiency. A change in supply frequency also moves the synchronous reference against which slip is measured.

![EEC06 · Motors and variable-speed drives](EEC06_detail.svg)

The replacement changes capacity, drive efficiency and standby consumption together. A nameplate comparison cannot isolate their annual cost.

## Why the part-load curve bends

The magnetic circuit consumes energy through hysteresis and induced currents in the iron while ventilation and bearings impose additional losses. At approximately fixed flux and speed these components persist even under light mechanical load. Winding heating depends on resistance and the square of current. At fixed speed the torque-producing component of current roughly follows shaft output. These observations motivate a constant plus quadratic loss model.

The model coefficients here describe a hypothetical motor family. For a 50 kW unit the fixed term is 0.8 kW. Moving to a 100 kW unit doubles this term while halving the quadratic loss coefficient. At 15 kW output, saving a fraction of one kilowatt in copper loss cannot recover the full additional fixed loss. The two motor losses become equal only at 57.7 kW, which is above the 50 kW rating of the smaller motor. For this pair the balance does not reverse within the rated range. The location of the crossover depends on the motor family and the ratings being compared.

![EEC06 · Motors and variable-speed drives](EEC06_study.svg)

Vary New motor shaft rating with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points.

## Follow electricity through the drive

The rectifier, intermediate DC circuit and inverter all dissipate heat. The drive input must cover both useful shaft output and all of the loss accumulated downstream. A drive operating at 98% efficiency and a motor at 94% produce a combined efficiency of 92.12%. The motor efficiency applies to the power arriving at its terminals. Using grid input as that denominator would include the converter twice in the calculation.

Take real power measurements at the grid side of the drive when reconciling a bill. A meter intended for a sinusoidal supply can misrepresent the pulsed output of an inverter. Current alone is also a weak estimator at low load because magnetizing current can remain appreciable. Compare speed, torque, measured input and operating state on a common clock. If speed varies substantially, fit losses against speed as well as torque.

Measuring power at a drive means work near energized parts and a rotating shaft. Drive capacitors can hold a dangerous charge after switch-off. Only qualified electrical workers may open the drive or fit meters, under the site lockout and arc-flash procedures.

![Trace part-load losses through the drive](EEC06_principle.svg)

**Figure 4 · Trace part-load losses through the drive.** Annual net reduction falls by 7.767 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## The importance of operating hours

Two motors may provide identical mean shaft power and incur different energy losses. Squaring the load before averaging preserves the contribution from high-current intervals. Squaring an average suppresses it. In this duty cycle, 80% at 15 kW and 20% at 45 kW gives a mean of 21 kW but a mean square of 585 squared kilowatts, compared with 441 from the square of the mean.

The discrepancy in predicted losses grows with duty variability. A multiday energy total cannot identify whether the motor was idling, repeatedly starting or delivering torque throughout. Classify the history into running, energized idle and isolated intervals. Here each non-running hour draws only stopped control power. An existing starter with an energized unloaded motor would need its own idle bin. Reconcile the bin totals with the upstream meter before extrapolating to a year.

![Where does the replacement motor save electricity?](EEC06_decision.svg)

**Figure 5 · Where does the replacement motor save electricity?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require nonnegative annual electricity savings at the given shaft duties.

![Operating map · Annual net reduction](EEC06_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for New motor shaft rating and vertically for Low-duty shaft load. Require nonnegative annual electricity savings at the given shaft duties. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## A motor that saves energy may lack torque

The closer-sized machine must sustain 45 kW at the coupling and accelerate the connected inertia. A thermal average does not demonstrate starting torque. A shaft-mounted fan also moves less air as speed falls, reducing cooling precisely when a constant-torque load may still demand high current. Obtain the permissible torque envelope over frequency and evaluate the most demanding start and sustained low-speed operation separately.

The practical selection follows two checks. First eliminate infeasible equipment using torque, acceleration time, ambient temperature, starts per hour and mechanical speed limits. Then compare annual grid energy and uncertainty for the remaining packages. A small calculated benefit may vanish with a few extra percentage points of converter loss. A trial that records only the high-load stage misses most of the operating hours in this example.

## Scope

Two constant shaft duties, fixed equivalent running efficiencies for the drive and a fitted motor family. This screen cannot certify starts, overloads, harmonic heating, cooling or performance outside the measured speed range.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P_{r}$ | New motor shaft rating | kW | rating |
| $P_{l}$ | Low-duty shaft load | kW | shaft |
| $f$ | Low-duty fraction of running hours | 1 | share |
| $t$ | Running hours per year | h | hours |
| $\eta_d$ | Running drive efficiency | 1 | drive |
| $P_{sb}$ | New stopped controls draw | kW | standby |
| $P_{o,l}$ | Old input at low duty | kW | low |
| $P_{o,h}$ | Old input at high duty | kW | high |
| $E_o$ | Original annual electricity | MWh | old |
| $L_0$ | New constant motor loss | kW | fixed |
| $P_{m,l}$ | New low-duty motor input | kW | motor |
| $\eta_{l}$ | New low-duty motor efficiency | 1 | eff |
| $P_{n,l}$ | New low-duty grid input | kW | newlow |
| $P_{n,h}$ | New high-duty grid input | kW | newhigh |
| $E_{sb}$ | Stopped annual electricity | MWh | idle |
| $E_n$ | New annual electricity | MWh | annual |
| $S$ | Annual net reduction | MWh | saving |

Weight the two input powers by running hours. Standby uses the remaining hours and the sum is divided by 1,000 for MWh.

$$
P_{o,l}=P_{l}+1.8+0.00048\cdot {P_{l}}^{2}
$$

The original 75 kW motor loses 1.8 kW whenever running and 0.00048 kW per squared kW of shaft load.

$$
P_{o,h}=45+1.8+0.00048\cdot {45}^{2}
$$

Use the same measured loss law for the 45 kW production stage.

$$
E_o=\frac{t\cdot \left(f\cdot P_{o,l}+\left(1-f\right)\cdot P_{o,h}\right)}{1000}
$$

The old starter is isolated outside running hours. Divide kWh by 1,000.

$$
L_0=0.016\cdot P_{r}
$$

Use the family’s fitted no-load loss at the selected rating.

$$
P_{m,l}=P_{l}+L_0+\frac{0.024\cdot {P_{l}}^{2}}{P_{r}}
$$

Variable loss is 2.4% of rating times the square of fractional load.

$$
\eta_{l}=\frac{P_{l}}{P_{m,l}}
$$

Divide shaft work rate by motor terminal power before including the drive.

$$
P_{n,l}=\frac{P_{m,l}}{\eta_d}
$$

The inverter draws additional power to deliver the required terminal input.

$$
P_{n,h}=\frac{45+L_0+\frac{0.024\cdot {45}^{2}}{P_{r}}}{\eta_d}
$$

Preserve the high-duty 45 kW shaft service.

$$
E_{sb}=\frac{\left(8760-t\right)\cdot P_{sb}}{1000}
$$

Charge the new controls for stopped hours in a 365-day year.

$$
E_n=\frac{t\cdot \left(f\cdot P_{n,l}+\left(1-f\right)\cdot P_{n,h}\right)}{1000}+E_{sb}
$$

Weight inputs by running time and then add stopped consumption.

$$
S=E_o-E_n
$$

A negative value means the proposed package consumes more electricity at the same shaft service.

## Derivation

### From torque to rated load

If the shaft turns at $n$ revolutions per minute under torque $\tau$ in N m, then $\omega=2\pi n/60$ and $P=\tau\omega/1000$ in kW. Dividing by rating $R$ gives the load fraction $z=P/R$.

### Separate the loss components

Set the loss fraction of rated power to $a+bz^2$. Multiplying by $R$ yields $L=aR+bP^2/R$. The electrical input at the motor is $P+L$. Divide this sum by drive efficiency to move the boundary to the supply.

### Integrate the duty bins

With low-load fraction $f$, the mean square is $A=fP_l^2+(1-f)P_h^2$. Running energy in kWh is $t[\bar P+aR+bA/R]/\eta_d$. Add $(8760-t)P_{sb}$ before subtracting from the original annual input.

## Go deeper

### An unconstrained optimum

Holding the drive fixed gives $dL_{\rm avg}/dR=a-bA/R^2$. The positive minimizing rating is $\sqrt{bA/a}$. With $A=585$ it is 29.62 kW, below the required 45 kW peak. Constraining the choice changes the engineering recommendation.

### Fit the family with measurements

For observations at fixed rating regress measured loss against squared shaft power. A residual correlated with speed indicates missing windage or flux effects. Reserve an entire batch for validation because adjacent samples share temperature history.

### Break-even converter performance

Let $E_m$ denote annual motor terminal energy in MWh. The drive must exceed $E_m/(E_o-E_{sb})$ for a net benefit when the denominator is positive. For case A, $E_m=132.48$ MWh and the threshold is approximately 96.05%. Test this near the actual low-load point.

## A closely sized replacement

The line draws 15 kW at the shaft for four fifths of running time and 45 kW otherwise. A 50 kW motor and 98% drive replace a 75 kW direct starter package.

- New motor shaft rating  $P_{r}=50\,\text{kW}$
- Low-duty shaft load  $P_{l}=15\,\text{kW}$
- Low-duty fraction of running hours  $f=0.8$
- Running hours per year  $t=6000\,\text{h}$
- Running drive efficiency  $\eta_d=0.98$
- New stopped controls draw  $P_{sb}=0.2\,\text{kW}$

### Old input at low duty

The original 75 kW motor loses 1.8 kW whenever running and 0.00048 kW per squared kW of shaft load.

$$
P_{o,l}=P_{l}+1.8+0.00048\cdot {P_{l}}^{2}
$$

$$
P_{o,l}\approx 15+1.8+0.00048\times {15}^{2}
$$

$$
P_{o,l}\approx 16.908\,\text{kW}
$$

### Old input at high duty

Use the same measured loss law for the 45 kW production stage.

$$
P_{o,h}=45+1.8+0.00048\cdot {45}^{2}
$$

$$
P_{o,h}\approx 45+1.8+0.00048\times {45}^{2}
$$

$$
P_{o,h}\approx 47.772\,\text{kW}
$$

### Original annual electricity

The old starter is isolated outside running hours. Divide kWh by 1,000.

$$
E_o=\frac{t\cdot \left(f\cdot P_{o,l}+\left(1-f\right)\cdot P_{o,h}\right)}{1000}
$$

$$
E_o\approx \frac{6000\times \left(0.8\times 16.908+\left(1-0.8\right)\times 47.772\right)}{1000}
$$

$$
E_o\approx 138.4848\,\text{MWh}
$$

### New constant motor loss

Use the family’s fitted no-load loss at the selected rating.

$$
L_0=0.016\cdot P_{r}
$$

$$
L_0\approx 0.016\times 50
$$

$$
L_0\approx 0.8\,\text{kW}
$$

### New low-duty motor input

Variable loss is 2.4% of rating times the square of fractional load.

$$
P_{m,l}=P_{l}+L_0+\frac{0.024\cdot {P_{l}}^{2}}{P_{r}}
$$

$$
P_{m,l}\approx 15+0.8+\frac{0.024\times {15}^{2}}{50}
$$

$$
P_{m,l}\approx 15.908\,\text{kW}
$$

### New low-duty motor efficiency

Divide shaft work rate by motor terminal power before including the drive.

$$
\eta_{l}=\frac{P_{l}}{P_{m,l}}
$$

$$
\eta_{l}\approx \frac{15}{15.908}
$$

$$
\eta_{l}\approx 0.9429218
$$

### New low-duty grid input

The inverter draws additional power to deliver the required terminal input.

$$
P_{n,l}=\frac{P_{m,l}}{\eta_d}
$$

$$
P_{n,l}\approx \frac{15.908}{0.98}
$$

$$
P_{n,l}\approx 16.232653\,\text{kW}
$$

### New high-duty grid input

Preserve the high-duty 45 kW shaft service.

$$
P_{n,h}=\frac{45+L_0+\frac{0.024\cdot {45}^{2}}{P_{r}}}{\eta_d}
$$

$$
P_{n,h}\approx \frac{45+0.8+\frac{0.024\times {45}^{2}}{50}}{0.98}
$$

$$
P_{n,h}\approx 47.726531\,\text{kW}
$$

### Stopped annual electricity

Charge the new controls for stopped hours in a 365-day year.

$$
E_{sb}=\frac{\left(8760-t\right)\cdot P_{sb}}{1000}
$$

$$
E_{sb}\approx \frac{\left(8760-6000\right)\times 0.2}{1000}
$$

$$
E_{sb}\approx 0.552\,\text{MWh}
$$

### New annual electricity

Weight inputs by running time and then add stopped consumption.

$$
E_n=\frac{t\cdot \left(f\cdot P_{n,l}+\left(1-f\right)\cdot P_{n,h}\right)}{1000}+E_{sb}
$$

$$
E_n\approx \frac{6000\times \left(0.8\times 16.232653+\left(1-0.8\right)\times 47.726531\right)}{1000}+0.552
$$

$$
E_n\approx 135.74057\,\text{MWh}
$$

### Annual net reduction

A negative value means the proposed package consumes more electricity at the same shaft service.

$$
S=E_o-E_n
$$

$$
S\approx 138.4848-135.74057
$$

$$
S\approx 2.7442286\,\text{MWh}
$$

Annual purchased energy falls from 138.48 to 135.74 MWh. The 2.74 MWh margin is small enough to warrant measuring drive losses and hours before approval.

## Extra capacity for future production

A supplier offers a 100 kW motor, 96% drive and higher standby consumption for the same mechanical duty.

- New motor shaft rating  $P_{r}=100\,\text{kW}$
- Low-duty shaft load  $P_{l}=15\,\text{kW}$
- Low-duty fraction of running hours  $f=0.8$
- Running hours per year  $t=6000\,\text{h}$
- Running drive efficiency  $\eta_d=0.96$
- New stopped controls draw  $P_{sb}=0.5\,\text{kW}$

### Old input at low duty

The original 75 kW motor loses 1.8 kW whenever running and 0.00048 kW per squared kW of shaft load.

$$
P_{o,l}=P_{l}+1.8+0.00048\cdot {P_{l}}^{2}
$$

$$
P_{o,l}\approx 15+1.8+0.00048\times {15}^{2}
$$

$$
P_{o,l}\approx 16.908\,\text{kW}
$$

### Old input at high duty

Use the same measured loss law for the 45 kW production stage.

$$
P_{o,h}=45+1.8+0.00048\cdot {45}^{2}
$$

$$
P_{o,h}\approx 45+1.8+0.00048\times {45}^{2}
$$

$$
P_{o,h}\approx 47.772\,\text{kW}
$$

### Original annual electricity

The old starter is isolated outside running hours. Divide kWh by 1,000.

$$
E_o=\frac{t\cdot \left(f\cdot P_{o,l}+\left(1-f\right)\cdot P_{o,h}\right)}{1000}
$$

$$
E_o\approx \frac{6000\times \left(0.8\times 16.908+\left(1-0.8\right)\times 47.772\right)}{1000}
$$

$$
E_o\approx 138.4848\,\text{MWh}
$$

### New constant motor loss

Use the family’s fitted no-load loss at the selected rating.

$$
L_0=0.016\cdot P_{r}
$$

$$
L_0\approx 0.016\times 100
$$

$$
L_0\approx 1.6\,\text{kW}
$$

### New low-duty motor input

Variable loss is 2.4% of rating times the square of fractional load.

$$
P_{m,l}=P_{l}+L_0+\frac{0.024\cdot {P_{l}}^{2}}{P_{r}}
$$

$$
P_{m,l}\approx 15+1.6+\frac{0.024\times {15}^{2}}{100}
$$

$$
P_{m,l}\approx 16.654\,\text{kW}
$$

### New low-duty motor efficiency

Divide shaft work rate by motor terminal power before including the drive.

$$
\eta_{l}=\frac{P_{l}}{P_{m,l}}
$$

$$
\eta_{l}\approx \frac{15}{16.654}
$$

$$
\eta_{l}\approx 0.90068452
$$

### New low-duty grid input

The inverter draws additional power to deliver the required terminal input.

$$
P_{n,l}=\frac{P_{m,l}}{\eta_d}
$$

$$
P_{n,l}\approx \frac{16.654}{0.96}
$$

$$
P_{n,l}\approx 17.347917\,\text{kW}
$$

### New high-duty grid input

Preserve the high-duty 45 kW shaft service.

$$
P_{n,h}=\frac{45+L_0+\frac{0.024\cdot {45}^{2}}{P_{r}}}{\eta_d}
$$

$$
P_{n,h}\approx \frac{45+1.6+\frac{0.024\times {45}^{2}}{100}}{0.96}
$$

$$
P_{n,h}\approx 49.047917\,\text{kW}
$$

### Stopped annual electricity

Charge the new controls for stopped hours in a 365-day year.

$$
E_{sb}=\frac{\left(8760-t\right)\cdot P_{sb}}{1000}
$$

$$
E_{sb}\approx \frac{\left(8760-6000\right)\times 0.5}{1000}
$$

$$
E_{sb}\approx 1.38\,\text{MWh}
$$

### New annual electricity

Weight inputs by running time and then add stopped consumption.

$$
E_n=\frac{t\cdot \left(f\cdot P_{n,l}+\left(1-f\right)\cdot P_{n,h}\right)}{1000}+E_{sb}
$$

$$
E_n\approx \frac{6000\times \left(0.8\times 17.347917+\left(1-0.8\right)\times 49.047917\right)}{1000}+1.38
$$

$$
E_n\approx 143.5075\,\text{MWh}
$$

### Annual net reduction

A negative value means the proposed package consumes more electricity at the same shaft service.

$$
S=E_o-E_n
$$

$$
S\approx 138.4848-143.5075
$$

$$
S\approx -5.0227\,\text{MWh}
$$

Annual use rises to 143.51 MWh. The 5.02 MWh penalty combines larger constant loss, lower converter efficiency and standby. Change one input at a time to separate these causes.

## Plant Reality

### The premium motor runs at a fraction of rating

A replacement motor meets the peak shaft duty with a comfortable reserve. The line spends 80% of its running time near 15 kW. The new drive remains awake between shifts. Procurement expects the nominal efficiency improvement to cover the cost of both additions.

A large frame can reduce current-dependent losses while increasing the magnetized iron and no-load losses paid through the entire shift. Converter losses apply to motor input. Standby demand persists outside the running hours, so a small auxiliary reading can erase a marginal annual advantage.

Reconcile the field readings · Case B

### New constant motor loss

Use the family’s fitted no-load loss at the selected rating.

$$
L_0=0.016\cdot P_{r}
$$

$$
L_0\approx 0.016\times 100
$$

$$
L_0\approx 1.6\,\text{kW}
$$

### New low-duty grid input

The inverter draws additional power to deliver the required terminal input.

$$
P_{n,l}=\frac{P_{m,l}}{\eta_d}
$$

$$
P_{n,l}\approx \frac{16.654}{0.96}
$$

$$
P_{n,l}\approx 17.347917\,\text{kW}
$$

### Stopped annual electricity

Charge the new controls for stopped hours in a 365-day year.

$$
E_{sb}=\frac{\left(8760-t\right)\cdot P_{sb}}{1000}
$$

$$
E_{sb}\approx \frac{\left(8760-6000\right)\times 0.5}{1000}
$$

$$
E_{sb}\approx 1.38\,\text{MWh}
$$

### Annual net reduction

A negative value means the proposed package consumes more electricity at the same shaft service.

$$
S=E_o-E_n
$$

$$
S\approx 138.4848-143.5075
$$

$$
S\approx -5.0227\,\text{MWh}
$$

### What to measure

Compare shaft torque and speed with true electrical kW upstream of the converter. Only qualified electrical workers may fit the meters, under the site lockout and arc-flash procedures. Use a matched production sequence and separate off, enabled and loaded states. If current alone suggests a large efficiency gain, check voltage, true power factor and harmonics before accepting the result.

### Operating decision

The 100 kW choice adds about 5.02 MWh per year at this duty. Verify starting torque, insulation compatibility and cooling at low speed before accepting the smaller option. Test the standby schedule as a separate measure so that changing two variables does not obscure the source of savings.

## Lab

Compare electrical losses across a duty cycle at the same shaft service. Include the drive penalty.

Require nonnegative annual electricity savings at the given shaft duties.

Recommend an operating or replacement strategy with annual energy and peak torque checks.

## Check your reasoning

### What efficiency does the boundary imply?

At 1,750 rpm a torque transducer reads 120 N m and the line meter shows 24 kW.

Angular speed is $2\pi(1750)/60=183.26$ rad/s. Shaft output is 21.99 kW. Divide by 24 to obtain 91.63% combined efficiency. A second power reading at the drive output is needed to separate the losses.

### How much does using mean load understate old motor loss?

The logged load alternates equally between 10 and 40 kW.

The mean square is 850 against $25^2=625$. The missed variable loss is $0.00048(225)=0.108$ kW. Over 6,000 hours this adds 648 kWh to the estimate.

### How many annual running hours are needed?

The replacement saves 0.4 kW when running but adds 0.5 kW in standby.

Equate $0.4t=0.5(8760-t)$. The crossover is 4,866.7 h. A 4,000 h schedule loses 780 kWh annually, so verify the stopped state.

### Would a small increase in standby draw erase the benefit of the 80 kW package?

Start from case A. Set New motor shaft rating = 80 kW, Low-duty shaft load = 14 kW. Require nonnegative annual electricity savings at the given shaft duties.

### Old input at low duty

The original 75 kW motor loses 1.8 kW whenever running and 0.00048 kW per squared kW of shaft load.

$$
P_{o,l}=P_{l}+1.8+0.00048\cdot {P_{l}}^{2}
$$

$$
P_{o,l}\approx 14+1.8+0.00048\times {14}^{2}
$$

$$
P_{o,l}\approx 15.89408\,\text{kW}
$$

### Old input at high duty

Use the same measured loss law for the 45 kW production stage.

$$
P_{o,h}=45+1.8+0.00048\cdot {45}^{2}
$$

$$
P_{o,h}\approx 45+1.8+0.00048\times {45}^{2}
$$

$$
P_{o,h}\approx 47.772\,\text{kW}
$$

### Original annual electricity

The old starter is isolated outside running hours. Divide kWh by 1,000.

$$
E_o=\frac{t\cdot \left(f\cdot P_{o,l}+\left(1-f\right)\cdot P_{o,h}\right)}{1000}
$$

$$
E_o\approx \frac{6000\times \left(0.8\times 15.89408+\left(1-0.8\right)\times 47.772\right)}{1000}
$$

$$
E_o\approx 133.61798\,\text{MWh}
$$

### New constant motor loss

Use the family’s fitted no-load loss at the selected rating.

$$
L_0=0.016\cdot P_{r}
$$

$$
L_0\approx 0.016\times 80
$$

$$
L_0\approx 1.28\,\text{kW}
$$

### New low-duty motor input

Variable loss is 2.4% of rating times the square of fractional load.

$$
P_{m,l}=P_{l}+L_0+\frac{0.024\cdot {P_{l}}^{2}}{P_{r}}
$$

$$
P_{m,l}\approx 14+1.28+\frac{0.024\times {14}^{2}}{80}
$$

$$
P_{m,l}\approx 15.3388\,\text{kW}
$$

### New low-duty grid input

The inverter draws additional power to deliver the required terminal input.

$$
P_{n,l}=\frac{P_{m,l}}{\eta_d}
$$

$$
P_{n,l}\approx \frac{15.3388}{0.98}
$$

$$
P_{n,l}\approx 15.651837\,\text{kW}
$$

### New high-duty grid input

Preserve the high-duty 45 kW shaft service.

$$
P_{n,h}=\frac{45+L_0+\frac{0.024\cdot {45}^{2}}{P_{r}}}{\eta_d}
$$

$$
P_{n,h}\approx \frac{45+1.28+\frac{0.024\times {45}^{2}}{80}}{0.98}
$$

$$
P_{n,h}\approx 47.844388\,\text{kW}
$$

### Stopped annual electricity

Charge the new controls for stopped hours in a 365-day year.

$$
E_{sb}=\frac{\left(8760-t\right)\cdot P_{sb}}{1000}
$$

$$
E_{sb}\approx \frac{\left(8760-6000\right)\times 0.2}{1000}
$$

$$
E_{sb}\approx 0.552\,\text{MWh}
$$

### New annual electricity

Weight inputs by running time and then add stopped consumption.

$$
E_n=\frac{t\cdot \left(f\cdot P_{n,l}+\left(1-f\right)\cdot P_{n,h}\right)}{1000}+E_{sb}
$$

$$
E_n\approx \frac{6000\times \left(0.8\times 15.651837+\left(1-0.8\right)\times 47.844388\right)}{1000}+0.552
$$

$$
E_n\approx 133.09408\,\text{MWh}
$$

### Annual net reduction

A negative value means the proposed package consumes more electricity at the same shaft service.

$$
S=E_o-E_n
$$

$$
S\approx 133.61798-133.09408
$$

$$
S\approx 0.52390237\,\text{MWh}
$$

Annual net reduction = 0.523902 MWh. New annual electricity = 133.094 MWh. The selected test passes. The forecast advantage is only about 524 kWh per year. An additional 0.19 kW over the 2,760 stopped hours would erase it. Meter standby consumption before committing.

### Does spare shaft capacity justify the larger motor on the observed operating profile?

Start from case B. Set New motor shaft rating = 125 kW, Low-duty shaft load = 28 kW. Require nonnegative annual electricity savings at the given shaft duties.

### Old input at low duty

The original 75 kW motor loses 1.8 kW whenever running and 0.00048 kW per squared kW of shaft load.

$$
P_{o,l}=P_{l}+1.8+0.00048\cdot {P_{l}}^{2}
$$

$$
P_{o,l}\approx 28+1.8+0.00048\times {28}^{2}
$$

$$
P_{o,l}\approx 30.17632\,\text{kW}
$$

### Old input at high duty

Use the same measured loss law for the 45 kW production stage.

$$
P_{o,h}=45+1.8+0.00048\cdot {45}^{2}
$$

$$
P_{o,h}\approx 45+1.8+0.00048\times {45}^{2}
$$

$$
P_{o,h}\approx 47.772\,\text{kW}
$$

### Original annual electricity

The old starter is isolated outside running hours. Divide kWh by 1,000.

$$
E_o=\frac{t\cdot \left(f\cdot P_{o,l}+\left(1-f\right)\cdot P_{o,h}\right)}{1000}
$$

$$
E_o\approx \frac{6000\times \left(0.8\times 30.17632+\left(1-0.8\right)\times 47.772\right)}{1000}
$$

$$
E_o\approx 202.17274\,\text{MWh}
$$

### New constant motor loss

Use the family’s fitted no-load loss at the selected rating.

$$
L_0=0.016\cdot P_{r}
$$

$$
L_0\approx 0.016\times 125
$$

$$
L_0\approx 2\,\text{kW}
$$

### New low-duty motor input

Variable loss is 2.4% of rating times the square of fractional load.

$$
P_{m,l}=P_{l}+L_0+\frac{0.024\cdot {P_{l}}^{2}}{P_{r}}
$$

$$
P_{m,l}\approx 28+2+\frac{0.024\times {28}^{2}}{125}
$$

$$
P_{m,l}\approx 30.150528\,\text{kW}
$$

### New low-duty grid input

The inverter draws additional power to deliver the required terminal input.

$$
P_{n,l}=\frac{P_{m,l}}{\eta_d}
$$

$$
P_{n,l}\approx \frac{30.150528}{0.96}
$$

$$
P_{n,l}\approx 31.4068\,\text{kW}
$$

### New high-duty grid input

Preserve the high-duty 45 kW shaft service.

$$
P_{n,h}=\frac{45+L_0+\frac{0.024\cdot {45}^{2}}{P_{r}}}{\eta_d}
$$

$$
P_{n,h}\approx \frac{45+2+\frac{0.024\times {45}^{2}}{125}}{0.96}
$$

$$
P_{n,h}\approx 49.363333\,\text{kW}
$$

### Stopped annual electricity

Charge the new controls for stopped hours in a 365-day year.

$$
E_{sb}=\frac{\left(8760-t\right)\cdot P_{sb}}{1000}
$$

$$
E_{sb}\approx \frac{\left(8760-6000\right)\times 0.5}{1000}
$$

$$
E_{sb}\approx 1.38\,\text{MWh}
$$

### New annual electricity

Weight inputs by running time and then add stopped consumption.

$$
E_n=\frac{t\cdot \left(f\cdot P_{n,l}+\left(1-f\right)\cdot P_{n,h}\right)}{1000}+E_{sb}
$$

$$
E_n\approx \frac{6000\times \left(0.8\times 31.4068+\left(1-0.8\right)\times 49.363333\right)}{1000}+1.38
$$

$$
E_n\approx 211.36864\,\text{MWh}
$$

### Annual net reduction

A negative value means the proposed package consumes more electricity at the same shaft service.

$$
S=E_o-E_n
$$

$$
S\approx 202.17274-211.36864
$$

$$
S\approx -9.195904\,\text{MWh}
$$

Annual net reduction = -9.1959 MWh. New annual electricity = 211.369 MWh. The selected test fails. The proposal adds about 9.20 MWh annually. Evaluate the lost light-load efficiency against any independently documented future capacity requirement.

**Pitfall** · Use rated motor power as a meter reading.

Nameplate power describes a shaft capability. Reconstruct actual operating points before estimating annual consumption.

**Pitfall** · Credit reduced speed without checking the product.

A slower batch may require additional running hours. Compare energy per accepted batch under equal quality constraints.

**Pitfall** · Use motor efficiency twice.

Identify the power meter boundary. A combined wire-to-shaft test already includes the drive.

### Predict the map trial

Keep all case A settings except New motor shaft rating = 135 kW and Low-duty shaft load = 30 kW. How will Annual net reduction change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with New motor shaft rating set to 55 kW. Keep the other inputs fixed. Find Annual net reduction (MWh).

1.2 · Use case A with New motor shaft rating set to 80 kW. Keep the other inputs fixed. Find Annual net reduction (MWh).

1.3 · Use case A with New motor shaft rating set to 105 kW. Keep the other inputs fixed. Find Annual net reduction (MWh).

1.4 · Use case A with New motor shaft rating set to 125 kW. Keep the other inputs fixed. Find Annual net reduction (MWh).

1.5 · Use case A with New motor shaft rating set to 150 kW. Keep the other inputs fixed. Find Annual net reduction (MWh).

## Practice 2

2.1 · Use case B with Low-duty shaft load set to 5 kW. Keep the other inputs fixed. Find New annual electricity (MWh).

2.2 · Use case B with Low-duty shaft load set to 12 kW. Keep the other inputs fixed. Find New annual electricity (MWh).

2.3 · Use case B with Low-duty shaft load set to 20 kW. Keep the other inputs fixed. Find New annual electricity (MWh).

2.4 · Use case B with Low-duty shaft load set to 28 kW. Keep the other inputs fixed. Find New annual electricity (MWh).

2.5 · Use case B with Low-duty shaft load set to 35 kW. Keep the other inputs fixed. Find New annual electricity (MWh).

## Knowledge check

1. Which measurement pair identifies shaft power?

- A. Rated speed and housing temperature
- B. Voltage and frequency
- C. Torque and rotational speed
- D. Line current and resistance

2. Why can oversizing increase light-duty electricity?

- A. Bearing friction always disappears.
- B. The shaft demand must increase.
- C. Persistent losses can rise with frame rating.
- D. Slip must become zero.

3. Which statistic controls the quadratic loss term at fixed speed?

- A. Mean load alone
- B. Time-weighted mean squared load
- C. Peak voltage
- D. Number of shifts

4. What can defeat a favourable energy screen for a constant-torque process?

- A. Inadequate low-speed cooling
- B. A lower purchased kWh total
- C. A larger data sample
- D. Measurement of shaft torque

5. Given Running hours per year = 1300 h, Low-duty fraction of running hours = 0, Old input at low duty = 37.388 kW, Old input at high duty = 47.772 kW, find Original annual electricity.

- A. -62.1036 MWh
- B. 48.6044 MWh
- C. 35.85553 MWh
- D. 62.1036 MWh

6. Given New low-duty motor input = 27.174981818 kW, Running drive efficiency = 0.935, find New low-duty grid input.

- A. 27.17498 kW
- B. 29.06415 kW
- C. 1.069519 kW
- D. 25.40861 kW

7. Given Running hours per year = 7600 h, New stopped controls draw = 1.1 kW, find Stopped annual electricity.

- A. 1.054545 MWh
- B. 9.6349 MWh
- C. 17.996 MWh
- D. 1.276 MWh

8. Given Original annual electricity = 190.9440768 MWh, New annual electricity = 192.71117844 MWh, find Annual net reduction.

- A. -1.767102 MWh
- B. -1.606456 MWh
- C. -3.06071 MWh
- D. -1.020237 MWh

## Research extension

Fit a two-variable torque and speed loss surface using measured or synthetic batches. Hold one batch out and compare predicted grid energy against the simpler two-bin model. Report whether rating choice changes under a thermal constraint.

## References

- [US DOE · Motor systems and assessment tools](https://www.energy.gov/cmei/ito/motor-systems)
- [US DOE · Improving Motor and Drive System Performance](https://www.energy.gov/sites/default/files/2014/04/f15/amo_motors_sourcebook_web.pdf)

# EEC07 · Pump and fan systems

## Does a slower pump still deliver the required flow?

- Construct a system curve from measured lift and a design flow point.
- Locate the operating point of a speed-controlled centrifugal machine.
- Compare throttling and speed control at equal delivered flow.
- Reject operating points that fail hydraulic or equipment constraints.

## Read both curves before reading the motor meter

A pump discharges water through a control valve to a receiving tank. The motor turns the impeller, but the operator cannot independently prescribe flow and head. The head developed by the impeller at the actual speed must equal the head required by the network at the same flow. The intersection changes whenever a valve moves, a filter plugs or the tank level rises.

Begin with measurements on both sides of the pump. The pressure difference expressed as metres of liquid must include velocity and elevation corrections where tap diameters or heights differ. A gauge located downstream of the throttling valve may conceal substantial head dissipated at the valve. That omission makes a wasteful operating point look like an inefficient pump. Confirm the gauge positions on the piping drawing before calculating efficiency.

![EEC07 · Pump and fan systems](EEC07_equipment.svg)

Case B with the valve throttled. To open the valve and keep 48 L/s, reduce the speed only to 90.6% of full speed.

## A lift and a circulation loop store different information

The elevation and surface-pressure difference between two large reservoirs creates a static requirement. Once established, this requirement persists at vanishing flow. In a completely filled closed circulation loop, elevation gains and losses around the circuit cancel. The pump must still overcome friction and equipment resistance. A tall building can therefore contain a loop with very little static pumping head even though the lower pipes carry high absolute pressure.

In turbulent operation with nearly fixed resistance coefficients, pressure loss scales approximately with velocity squared. With constant pipe area, velocity follows flow. In this exercise each system is fitted through the same reference point, 60 L/s and 40 m. Raising lift from zero to 30 m therefore reduces the design friction component from 40 m to 10 m. These are two networks. Simulating rising tank level in a single network would hold its friction coefficient fixed.

![EEC07 · Pump and fan systems](EEC07_detail.svg)

The pump curve is identical in both drawings. The system curve changes. Predicting power from the speed ratio alone ignores the service shortfall.

## What a throttle actually buys

Closing a discharge valve increases system resistance. At unchanged speed the resulting lower flow often lies at a higher head on a centrifugal pump curve. The receiving process still needs only its own system head. The valve dissipates the difference, converting mechanical energy into turbulence and eventually heat. At 48 L/s in the zero-lift case the pump supplies 47.2 m while the open network requires 25.6 m.

The 21.6 m excess represents about 10.17 kW of hydraulic dissipation. This is smaller than the electrical reduction achievable here because the motor and pump require additional input to deliver the wasted hydraulic power. Conversely, comparing valve loss alone with grid savings omits the change in pump efficiency and the new converter loss. Track each boundary separately. A throttling valve may still be necessary for isolation, control authority or balancing other users.

![EEC07 · Pump and fan systems](EEC07_study.svg)

Vary Static head with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points.

## Affinity laws move an entire curve

For the same impeller and fluid at comparable flow patterns, corresponding flow scales with speed, head with speed squared and shaft power approximately with speed cubed. These relationships connect similar points on different speed curves. A centrifugal machine installed in a real network must still intersect that network. The operating points remain similar when resistance is quadratic with no static intercept and the efficiency is approximately preserved.

With 30 m of lift, a pump at 80% speed develops only 38.4 m at shutoff. It has little head left for flow-dependent losses. The original operating point at 60 L/s cannot simply be scaled to 48 L/s. Equating both curves predicts less than 32 L/s. A low meter reading at this point measures a smaller water delivery. It cannot support a claim for unchanged plant service.

![Identical speed, different flows](EEC07_principle.svg)

**Figure 4 · Identical speed, different flows.** Matched-duty saving falls by 43.97 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Find the lowest feasible speed for the required duty

With an open valve and known target flow, calculate the system head first. Then solve the scaled pump equation for speed. Using the reference efficiency at the corresponding reduced flow accounts for operation away from the best efficiency point. The teaching curve assumes that the peak efficiency stays constant. Actual manufacturer test data can show additional degradation at low speeds and smaller Reynolds numbers.

Below a critical speed, shutoff head cannot exceed lift and a functioning non-return valve prevents reverse flow. A reported zero in the simulation flags an infeasible service state. It provides no estimate of motor input or allowable operation at shutoff. Do not run a pump in this state. With no flow through the pump, the trapped liquid heats up. It can boil, destroy the seal or rupture the casing. Stop the pump or provide minimum-flow protection. Verify minimum continuous stable flow, available suction head, seal cooling and operating limits against the actual machine documentation. A feasible algebraic intersection alone cannot establish a suitable operating point.

![How much can the drive save at the required flow?](EEC07_decision.svg)

**Figure 5 · How much can the drive save at the required flow?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Can the trial speed meet or exceed required flow? The matched-duty calculation uses its own required speed. Use the operating map to check the decision criteria.

![Operating map · Annual reduction at matched service](EEC07_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Static head and vertically for Required water flow. Can the trial speed meet or exceed required flow? The matched-duty calculation uses its own required speed. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Transfer the reasoning to fans and alternative controls

A low-pressure fan also converts shaft work into fluid pressure and motion. At approximately constant air density use volumetric flow times the appropriate fan pressure rise, with a consistent static or total efficiency. Filter loading changes the system curve through the season. Holding duct pressure high while terminal dampers close can recreate the throttle loss observed in the water example.

An impeller trim can suit a persistent reduction in duty. Actual trim changes impeller geometry and clearances, so obtain a tested trimmed curve rather than substituting diameter directly for speed over a wide range. For parallel units add flows at common head and intersect the resulting combined curve with the network. Staging one unit off can move the survivor toward or away from its efficient operating range. Compare all options over the measured operating schedule.

## Scope

The simulation uses water at 1,000 kg/m³, a single pump, a check valve and a quadratic network without a bypass. Required speed assumes no imposed minimum drive speed. Verify suction margin, equipment operating range and branch constraints separately.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $H_s$ | Static head | m | lift |
| $Q_t$ | Required water flow | L/s | flow |
| $n$ | Trial speed ratio | 1 | speed |
| $\eta_m$ | Motor efficiency | 1 | motor |
| $\eta_d$ | Drive efficiency | 1 | drive |
| $t$ | Annual service hours | h | hours |
| $x$ | Target fraction of design flow | 1 | frac |
| $H_t$ | Unthrottled system head at target | m | system |
| $H_p$ | Full-speed pump head at target | m | head |
| $H_v$ | Head dissipated in throttle | m | valve |
| $n_*$ | Required open-valve speed ratio | 1 | need |
| $Q_a$ | Flow at trial speed | L/s | trial |
| $\Delta Q$ | Trial flow margin | L/s | margin |
| $\eta_o$ | Pump efficiency under throttling | 1 | baseeff |
| $\eta_n$ | Pump efficiency at matched speed | 1 | neweff |
| $P_o$ | Throttled electrical input | kW | old |
| $P_n$ | Matched-speed electrical input | kW | power |
| $S$ | Annual reduction at matched service | MWh | saving |

At a density of 1,000 kg/m³ each litre per second corresponds to one kilogram per second. Head times gravity gives joules per kilogram.

$$
x=\frac{Q_t}{60}
$$

The design point delivers 60 L/s at 40 m head.

$$
H_t=H_s+\left(40-H_s\right)\cdot {x}^{2}
$$

Each selected system passes through the same design point. Its dynamic component scales with flow squared.

$$
H_p=60-20\cdot {x}^{2}
$$

Use a quadratic pump curve with 60 m shutoff head.

$$
H_v=H_p-H_t
$$

The valve consumes the excess pump head to enforce the target flow.

$$
n_*=\sqrt{\frac{H_t+20\cdot {x}^{2}}{60}}
$$

Solve the scaled pump curve at the required flow and system head.

$$
Q_a=60\cdot \sqrt{\frac{\max\left(0,60\cdot {n}^{2}-H_s\right)}{60-H_s}}
$$

The check valve prevents reverse flow when shutoff head falls below lift. Zero flow flags a failed duty.

$$
\Delta Q=Q_a-Q_t
$$

A negative margin fails the flow requirement. Above target, reduce speed to the required ratio.

$$
\eta_o=0.8-0.5\cdot {\left(x-1\right)}^{2}
$$

Use a teaching efficiency curve peaking at the design flow.

$$
\eta_n=0.8-0.5\cdot {\left(\frac{x}{n_*}-1\right)}^{2}
$$

Map the new flow back to the reference speed before reading the efficiency curve.

$$
P_o=\frac{9.81\cdot Q_t\cdot H_p}{1000\cdot \eta_o\cdot \eta_m}
$$

For water at 1,000 kg/m³ with flow in L/s, divide the resulting watts by 1,000.

$$
P_n=\frac{9.81\cdot Q_t\cdot H_t}{1000\cdot \eta_n\cdot \eta_m\cdot \eta_d}
$$

Include drive losses at the speed that delivers exactly the required flow.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

Compare the two controls at equal flow. The trial speed only tests deliverability.

## Derivation

### Shift the characteristic

Write $x=Q/60$ for flow in L/s and $n=N/N_0$ for relative speed. Apply similarity to the reference curve. Then $H_n(x)=n^2H_1(x/n)=60n^2-20x^2$ in metres.

### Intersect machine and network

The network requires $H_s+(40-H_s)x^2$. Equating heads yields $(60-H_s)x^2=60n^2-H_s$. Take the positive root when available. A negative right-hand side flags no forward flow under this check-valve assumption.

### Enforce equivalent service

At target fraction $x_t$, rearrange to $n_*^2=[H_s+(60-H_s)x_t^2]/60$. Apply the efficiency map at $x_t/n_*$. Convert the common target to cubic metres per second and divide hydraulic power by the efficiency product for each control.

## Go deeper

### Quantify sensitivity to static head

At fixed target, $\partial n_*^2/\partial H_s=(1-x_t^2)/60$ for this family of networks. At 80% flow an extra 10 m adds 0.06 to squared speed. As the target approaches design flow, sensitivity to this redistribution of head disappears.

### Locate the false optimum

Minimizing measured kW without a delivery constraint tends toward shutdown. For a batch volume $V$, compare specific energy $P/Q$ and require $V/Q$ to satisfy the available time. Add minimum-flow recirculation to pump flow separately because it contributes no delivered product.

### Check a resistance model against measured data

For two measured open-valve duties estimate $K=(H_2-H_1)/(Q_2^2-Q_1^2)$ and $H_s=H_1-KQ_1^2$. Closely spaced flows amplify head error. Use several separated points and inspect residuals for a changing tank level or active regulating valve.

## A recirculating water loop

Reduce flow from 60 to 48 L/s in a loop with zero lift. Compare throttling and an open valve with speed control.

- Static head  $H_s=0\,\text{m}$
- Required water flow  $Q_t=48\,\text{L/s}$
- Trial speed ratio  $n=0.8$
- Motor efficiency  $\eta_m=0.92$
- Drive efficiency  $\eta_d=0.97$
- Annual service hours  $t=6000\,\text{h}$

### Target fraction of design flow

The design point delivers 60 L/s at 40 m head.

$$
x=\frac{Q_t}{60}
$$

$$
x\approx \frac{48}{60}
$$

$$
x\approx 0.8
$$

### Unthrottled system head at target

Each selected system passes through the same design point. Its dynamic component scales with flow squared.

$$
H_t=H_s+\left(40-H_s\right)\cdot {x}^{2}
$$

$$
H_t\approx 0+\left(40-0\right)\times {0.8}^{2}
$$

$$
H_t\approx 25.6\,\text{m}
$$

### Full-speed pump head at target

Use a quadratic pump curve with 60 m shutoff head.

$$
H_p=60-20\cdot {x}^{2}
$$

$$
H_p\approx 60-20\times {0.8}^{2}
$$

$$
H_p\approx 47.2\,\text{m}
$$

### Head dissipated in throttle

The valve consumes the excess pump head to enforce the target flow.

$$
H_v=H_p-H_t
$$

$$
H_v\approx 47.2-25.6
$$

$$
H_v\approx 21.6\,\text{m}
$$

### Required open-valve speed ratio

Solve the scaled pump curve at the required flow and system head.

$$
n_*=\sqrt{\frac{H_t+20\cdot {x}^{2}}{60}}
$$

$$
n_*\approx \sqrt{\frac{25.6+20\times {0.8}^{2}}{60}}
$$

$$
n_*\approx 0.8
$$

### Flow at trial speed

The check valve prevents reverse flow when shutoff head falls below lift. Zero flow flags a failed duty.

$$
Q_a=60\cdot \sqrt{\frac{\max\left(0,60\cdot {n}^{2}-H_s\right)}{60-H_s}}
$$

$$
Q_a\approx 60\times \sqrt{\frac{\max\left(0,60\times {0.8}^{2}-0\right)}{60-0}}
$$

$$
Q_a\approx 48\,\text{L/s}
$$

### Trial flow margin

A negative margin fails the flow requirement. Above target, reduce speed to the required ratio.

$$
\Delta Q=Q_a-Q_t
$$

$$
\Delta Q\approx 48-48
$$

$$
\Delta Q\approx 0\,\text{L/s}
$$

### Pump efficiency under throttling

Use a teaching efficiency curve peaking at the design flow.

$$
\eta_o=0.8-0.5\cdot {\left(x-1\right)}^{2}
$$

$$
\eta_o\approx 0.8-0.5\times {\left(0.8-1\right)}^{2}
$$

$$
\eta_o\approx 0.78
$$

### Pump efficiency at matched speed

Map the new flow back to the reference speed before reading the efficiency curve.

$$
\eta_n=0.8-0.5\cdot {\left(\frac{x}{n_*}-1\right)}^{2}
$$

$$
\eta_n\approx 0.8-0.5\times {\left(\frac{0.8}{0.8}-1\right)}^{2}
$$

$$
\eta_n\approx 0.8
$$

### Throttled electrical input

For water at 1,000 kg/m³ with flow in L/s, divide the resulting watts by 1,000.

$$
P_o=\frac{9.81\cdot Q_t\cdot H_p}{1000\cdot \eta_o\cdot \eta_m}
$$

$$
P_o\approx \frac{9.81\times 48\times 47.2}{1000\times 0.78\times 0.92}
$$

$$
P_o\approx 30.97204\,\text{kW}
$$

### Matched-speed electrical input

Include drive losses at the speed that delivers exactly the required flow.

$$
P_n=\frac{9.81\cdot Q_t\cdot H_t}{1000\cdot \eta_n\cdot \eta_m\cdot \eta_d}
$$

$$
P_n\approx \frac{9.81\times 48\times 25.6}{1000\times 0.8\times 0.92\times 0.97}
$$

$$
P_n\approx 16.884984\,\text{kW}
$$

### Annual reduction at matched service

Compare the two controls at equal flow. The trial speed only tests deliverability.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(30.97204-16.884984\right)\times 6000}{1000}
$$

$$
S\approx 84.522335\,\text{MWh}
$$

At 80% speed the service is met. Electrical demand falls from 30.97 to 16.88 kW, saving 84.52 MWh annually. The throttled reference already delivers 48 L/s.

## An elevated receiving tank

Repeat the trial with 30 m of static head on a system still designed for 60 L/s at 40 m.

- Static head  $H_s=30\,\text{m}$
- Required water flow  $Q_t=48\,\text{L/s}$
- Trial speed ratio  $n=0.8$
- Motor efficiency  $\eta_m=0.92$
- Drive efficiency  $\eta_d=0.97$
- Annual service hours  $t=6000\,\text{h}$

### Target fraction of design flow

The design point delivers 60 L/s at 40 m head.

$$
x=\frac{Q_t}{60}
$$

$$
x\approx \frac{48}{60}
$$

$$
x\approx 0.8
$$

### Unthrottled system head at target

Each selected system passes through the same design point. Its dynamic component scales with flow squared.

$$
H_t=H_s+\left(40-H_s\right)\cdot {x}^{2}
$$

$$
H_t\approx 30+\left(40-30\right)\times {0.8}^{2}
$$

$$
H_t\approx 36.4\,\text{m}
$$

### Full-speed pump head at target

Use a quadratic pump curve with 60 m shutoff head.

$$
H_p=60-20\cdot {x}^{2}
$$

$$
H_p\approx 60-20\times {0.8}^{2}
$$

$$
H_p\approx 47.2\,\text{m}
$$

### Head dissipated in throttle

The valve consumes the excess pump head to enforce the target flow.

$$
H_v=H_p-H_t
$$

$$
H_v\approx 47.2-36.4
$$

$$
H_v\approx 10.8\,\text{m}
$$

### Required open-valve speed ratio

Solve the scaled pump curve at the required flow and system head.

$$
n_*=\sqrt{\frac{H_t+20\cdot {x}^{2}}{60}}
$$

$$
n_*\approx \sqrt{\frac{36.4+20\times {0.8}^{2}}{60}}
$$

$$
n_*\approx 0.90553851
$$

### Flow at trial speed

The check valve prevents reverse flow when shutoff head falls below lift. Zero flow flags a failed duty.

$$
Q_a=60\cdot \sqrt{\frac{\max\left(0,60\cdot {n}^{2}-H_s\right)}{60-H_s}}
$$

$$
Q_a\approx 60\times \sqrt{\frac{\max\left(0,60\times {0.8}^{2}-30\right)}{60-30}}
$$

$$
Q_a\approx 31.749016\,\text{L/s}
$$

### Trial flow margin

A negative margin fails the flow requirement. Above target, reduce speed to the required ratio.

$$
\Delta Q=Q_a-Q_t
$$

$$
\Delta Q\approx 31.749016-48
$$

$$
\Delta Q\approx -16.250984\,\text{L/s}
$$

### Pump efficiency under throttling

Use a teaching efficiency curve peaking at the design flow.

$$
\eta_o=0.8-0.5\cdot {\left(x-1\right)}^{2}
$$

$$
\eta_o\approx 0.8-0.5\times {\left(0.8-1\right)}^{2}
$$

$$
\eta_o\approx 0.78
$$

### Pump efficiency at matched speed

Map the new flow back to the reference speed before reading the efficiency curve.

$$
\eta_n=0.8-0.5\cdot {\left(\frac{x}{n_*}-1\right)}^{2}
$$

$$
\eta_n\approx 0.8-0.5\times {\left(\frac{0.8}{0.90553851}-1\right)}^{2}
$$

$$
\eta_n\approx 0.79320831
$$

### Throttled electrical input

For water at 1,000 kg/m³ with flow in L/s, divide the resulting watts by 1,000.

$$
P_o=\frac{9.81\cdot Q_t\cdot H_p}{1000\cdot \eta_o\cdot \eta_m}
$$

$$
P_o\approx \frac{9.81\times 48\times 47.2}{1000\times 0.78\times 0.92}
$$

$$
P_o\approx 30.97204\,\text{kW}
$$

### Matched-speed electrical input

Include drive losses at the speed that delivers exactly the required flow.

$$
P_n=\frac{9.81\cdot Q_t\cdot H_t}{1000\cdot \eta_n\cdot \eta_m\cdot \eta_d}
$$

$$
P_n\approx \frac{9.81\times 48\times 36.4}{1000\times 0.79320831\times 0.92\times 0.97}
$$

$$
P_n\approx 24.213904\,\text{kW}
$$

### Annual reduction at matched service

Compare the two controls at equal flow. The trial speed only tests deliverability.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(30.97204-24.213904\right)\times 6000}{1000}
$$

$$
S\approx 40.548818\,\text{MWh}
$$

The same command delivers only 31.75 L/s. At the matched speed of 90.55%, electricity savings fall to 40.55 MWh per year. Specify the duty before selecting the drive.

## Plant Reality

### The drive saves power while starving the process

After commissioning, the control room sees low kW and a falling delivery-tank level. The contractor has entered the same 80% speed used successfully on a recirculation loop. This system lifts water between vessels with 30 m of static head. The service contract requires 48 L/s.

The impeller can develop only 38.4 m at shutoff at this speed. The static term consumes most of that pressure before friction or a control valve takes any share. The intersection moves to a much smaller flow. A lower shaft reading by itself cannot establish savings at the required service.

Reconcile the field readings · Case B

### Unthrottled system head at target

Each selected system passes through the same design point. Its dynamic component scales with flow squared.

$$
H_t=H_s+\left(40-H_s\right)\cdot {x}^{2}
$$

$$
H_t\approx 30+\left(40-30\right)\times {0.8}^{2}
$$

$$
H_t\approx 36.4\,\text{m}
$$

### Required open-valve speed ratio

Solve the scaled pump curve at the required flow and system head.

$$
n_*=\sqrt{\frac{H_t+20\cdot {x}^{2}}{60}}
$$

$$
n_*\approx \sqrt{\frac{36.4+20\times {0.8}^{2}}{60}}
$$

$$
n_*\approx 0.90553851
$$

### Flow at trial speed

The check valve prevents reverse flow when shutoff head falls below lift. Zero flow flags a failed duty.

$$
Q_a=60\cdot \sqrt{\frac{\max\left(0,60\cdot {n}^{2}-H_s\right)}{60-H_s}}
$$

$$
Q_a\approx 60\times \sqrt{\frac{\max\left(0,60\times {0.8}^{2}-30\right)}{60-30}}
$$

$$
Q_a\approx 31.749016\,\text{L/s}
$$

### Trial flow margin

A negative margin fails the flow requirement. Above target, reduce speed to the required ratio.

$$
\Delta Q=Q_a-Q_t
$$

$$
\Delta Q\approx 31.749016-48
$$

$$
\Delta Q\approx -16.250984\,\text{L/s}
$$

### What to measure

Compare suction and discharge pressures with elevations, tank levels, speed and calibrated flow. Use differential head rather than discharge gauge pressure alone. Plot operating points at the high and low tank levels and check suction margin, pump operating range and the downstream pressure requirement.

### Operating decision

The trial delivers only 31.75 L/s. The matched solution requires about 90.55% speed. Its estimated annual benefit is 40.55 MWh, conditional on the assumed efficiencies. Reject the 80% setting for this service and obtain the manufacturer’s curves before specifying the control envelope.

## Lab

Intersect the pump and system curves. Compare the operating point with a simple cubic estimate.

Can the trial speed meet or exceed required flow? The matched-duty calculation uses its own required speed.

Mark the minimum acceptable service and identify the first infeasible speed.

## Check your reasoning

### What portion of design head survives at zero flow?

An open-valve loop shows 15 m at 30 L/s and 30 m at 60 L/s.

The fitted resistance is $(30-15)/(3600-900)=0.00556$ metres per squared L/s. Extrapolate to $15-0.00556(900)\approx10$ m. One third of the design head is static.

### Can a 65% speed command establish forward flow?

A check valve protects a 30 m lift. Reference shutoff head is 60 m.

Shutoff head becomes $60(0.65)^2=25.35$ m. The threshold ratio is $\sqrt{30/60}=0.707$. The command fails even before friction enters.

### How much input could 150 Pa less resistance avoid at unchanged flow and efficiency?

A fan delivers 8 m³/s at 900 Pa total pressure with total fan and motor efficiency of 60%.

Original input is $8(900)/0.60=12{,}000$ W. Revised input is 10,000 W. Credit 2 kW only if control maintains the same delivery and the efficiency assumption holds.

### Can the trial speed deliver the target against 11 m of lift?

Start from case A. Set Static head = 11 m, Required water flow = 39 L/s. Can the trial speed meet or exceed required flow? The matched-duty calculation uses its own required speed.

### Target fraction of design flow

The design point delivers 60 L/s at 40 m head.

$$
x=\frac{Q_t}{60}
$$

$$
x\approx \frac{39}{60}
$$

$$
x\approx 0.65
$$

### Unthrottled system head at target

Each selected system passes through the same design point. Its dynamic component scales with flow squared.

$$
H_t=H_s+\left(40-H_s\right)\cdot {x}^{2}
$$

$$
H_t\approx 11+\left(40-11\right)\times {0.65}^{2}
$$

$$
H_t\approx 23.2525\,\text{m}
$$

### Full-speed pump head at target

Use a quadratic pump curve with 60 m shutoff head.

$$
H_p=60-20\cdot {x}^{2}
$$

$$
H_p\approx 60-20\times {0.65}^{2}
$$

$$
H_p\approx 51.55\,\text{m}
$$

### Required open-valve speed ratio

Solve the scaled pump curve at the required flow and system head.

$$
n_*=\sqrt{\frac{H_t+20\cdot {x}^{2}}{60}}
$$

$$
n_*\approx \sqrt{\frac{23.2525+20\times {0.65}^{2}}{60}}
$$

$$
n_*\approx 0.72689408
$$

### Flow at trial speed

The check valve prevents reverse flow when shutoff head falls below lift. Zero flow flags a failed duty.

$$
Q_a=60\cdot \sqrt{\frac{\max\left(0,60\cdot {n}^{2}-H_s\right)}{60-H_s}}
$$

$$
Q_a\approx 60\times \sqrt{\frac{\max\left(0,60\times {0.8}^{2}-11\right)}{60-11}}
$$

$$
Q_a\approx 44.867151\,\text{L/s}
$$

### Trial flow margin

A negative margin fails the flow requirement. Above target, reduce speed to the required ratio.

$$
\Delta Q=Q_a-Q_t
$$

$$
\Delta Q\approx 44.867151-39
$$

$$
\Delta Q\approx 5.8671508\,\text{L/s}
$$

### Pump efficiency under throttling

Use a teaching efficiency curve peaking at the design flow.

$$
\eta_o=0.8-0.5\cdot {\left(x-1\right)}^{2}
$$

$$
\eta_o\approx 0.8-0.5\times {\left(0.65-1\right)}^{2}
$$

$$
\eta_o\approx 0.73875
$$

### Pump efficiency at matched speed

Map the new flow back to the reference speed before reading the efficiency curve.

$$
\eta_n=0.8-0.5\cdot {\left(\frac{x}{n_*}-1\right)}^{2}
$$

$$
\eta_n\approx 0.8-0.5\times {\left(\frac{0.65}{0.72689408}-1\right)}^{2}
$$

$$
\eta_n\approx 0.79440483
$$

### Throttled electrical input

For water at 1,000 kg/m³ with flow in L/s, divide the resulting watts by 1,000.

$$
P_o=\frac{9.81\cdot Q_t\cdot H_p}{1000\cdot \eta_o\cdot \eta_m}
$$

$$
P_o\approx \frac{9.81\times 39\times 51.55}{1000\times 0.73875\times 0.92}
$$

$$
P_o\approx 29.018634\,\text{kW}
$$

### Matched-speed electrical input

Include drive losses at the speed that delivers exactly the required flow.

$$
P_n=\frac{9.81\cdot Q_t\cdot H_t}{1000\cdot \eta_n\cdot \eta_m\cdot \eta_d}
$$

$$
P_n\approx \frac{9.81\times 39\times 23.2525}{1000\times 0.79440483\times 0.92\times 0.97}
$$

$$
P_n\approx 12.548789\,\text{kW}
$$

### Annual reduction at matched service

Compare the two controls at equal flow. The trial speed only tests deliverability.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(29.018634-12.548789\right)\times 6000}{1000}
$$

$$
S\approx 98.819067\,\text{MWh}
$$

Annual reduction at matched service = 98.8191 MWh. Matched-speed electrical input = 12.5488 kW. The selected test passes. At 80% speed, about 44.87 L/s is available. Reduce the command toward 72.69% to deliver 39 L/s. The annual saving assumes this matched flow.

### Which speed is actually required to claim savings at 53 L/s?

Start from case B. Set Static head = 28 m, Required water flow = 53 L/s. Can the trial speed meet or exceed required flow? The matched-duty calculation uses its own required speed.

### Target fraction of design flow

The design point delivers 60 L/s at 40 m head.

$$
x=\frac{Q_t}{60}
$$

$$
x\approx \frac{53}{60}
$$

$$
x\approx 0.88333333
$$

### Unthrottled system head at target

Each selected system passes through the same design point. Its dynamic component scales with flow squared.

$$
H_t=H_s+\left(40-H_s\right)\cdot {x}^{2}
$$

$$
H_t\approx 28+\left(40-28\right)\times {0.88333333}^{2}
$$

$$
H_t\approx 37.363333\,\text{m}
$$

### Full-speed pump head at target

Use a quadratic pump curve with 60 m shutoff head.

$$
H_p=60-20\cdot {x}^{2}
$$

$$
H_p\approx 60-20\times {0.88333333}^{2}
$$

$$
H_p\approx 44.394444\,\text{m}
$$

### Required open-valve speed ratio

Solve the scaled pump curve at the required flow and system head.

$$
n_*=\sqrt{\frac{H_t+20\cdot {x}^{2}}{60}}
$$

$$
n_*\approx \sqrt{\frac{37.363333+20\times {0.88333333}^{2}}{60}}
$$

$$
n_*\approx 0.93958226
$$

### Flow at trial speed

The check valve prevents reverse flow when shutoff head falls below lift. Zero flow flags a failed duty.

$$
Q_a=60\cdot \sqrt{\frac{\max\left(0,60\cdot {n}^{2}-H_s\right)}{60-H_s}}
$$

$$
Q_a\approx 60\times \sqrt{\frac{\max\left(0,60\times {0.8}^{2}-28\right)}{60-28}}
$$

$$
Q_a\approx 34.205263\,\text{L/s}
$$

### Trial flow margin

A negative margin fails the flow requirement. Above target, reduce speed to the required ratio.

$$
\Delta Q=Q_a-Q_t
$$

$$
\Delta Q\approx 34.205263-53
$$

$$
\Delta Q\approx -18.794737\,\text{L/s}
$$

### Pump efficiency under throttling

Use a teaching efficiency curve peaking at the design flow.

$$
\eta_o=0.8-0.5\cdot {\left(x-1\right)}^{2}
$$

$$
\eta_o\approx 0.8-0.5\times {\left(0.88333333-1\right)}^{2}
$$

$$
\eta_o\approx 0.79319444
$$

### Pump efficiency at matched speed

Map the new flow back to the reference speed before reading the efficiency curve.

$$
\eta_n=0.8-0.5\cdot {\left(\frac{x}{n_*}-1\right)}^{2}
$$

$$
\eta_n\approx 0.8-0.5\times {\left(\frac{0.88333333}{0.93958226}-1\right)}^{2}
$$

$$
\eta_n\approx 0.79820804
$$

### Throttled electrical input

For water at 1,000 kg/m³ with flow in L/s, divide the resulting watts by 1,000.

$$
P_o=\frac{9.81\cdot Q_t\cdot H_p}{1000\cdot \eta_o\cdot \eta_m}
$$

$$
P_o\approx \frac{9.81\times 53\times 44.394444}{1000\times 0.79319444\times 0.92}
$$

$$
P_o\approx 31.630497\,\text{kW}
$$

### Matched-speed electrical input

Include drive losses at the speed that delivers exactly the required flow.

$$
P_n=\frac{9.81\cdot Q_t\cdot H_t}{1000\cdot \eta_n\cdot \eta_m\cdot \eta_d}
$$

$$
P_n\approx \frac{9.81\times 53\times 37.363333}{1000\times 0.79820804\times 0.92\times 0.97}
$$

$$
P_n\approx 27.271865\,\text{kW}
$$

### Annual reduction at matched service

Compare the two controls at equal flow. The trial speed only tests deliverability.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(31.630497-27.271865\right)\times 6000}{1000}
$$

$$
S\approx 26.151792\,\text{MWh}
$$

Annual reduction at matched service = 26.1518 MWh. Matched-speed electrical input = 27.2719 kW. The selected test fails. The trial gives only 34.21 L/s. The quoted energy benefit requires about 93.96% speed to reach 53 L/s. Reject the lower command even though matched-service savings remain positive.

**Pitfall** · Cube every speed reduction.

First solve the actual intersection. A network with lift breaks the direct link between speed and flow.

**Pitfall** · Use the original design power as the throttled reference.

Measure the original input at the required reduced service. Full design flow answers a different comparison.

**Pitfall** · Treat zero forward flow as zero electrical draw.

A spinning impeller can dissipate power internally. The flow screen makes no shutoff power prediction.

### Predict the map trial

Keep all case A settings except Static head = 30 m and Required water flow = 55 L/s. How will Annual reduction at matched service change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Static head set to 1 m. Keep the other inputs fixed. Find Annual reduction at matched service (MWh).

1.2 · Use case A with Static head set to 9 m. Keep the other inputs fixed. Find Annual reduction at matched service (MWh).

1.3 · Use case A with Static head set to 18 m. Keep the other inputs fixed. Find Annual reduction at matched service (MWh).

1.4 · Use case A with Static head set to 27 m. Keep the other inputs fixed. Find Annual reduction at matched service (MWh).

1.5 · Use case A with Static head set to 36 m. Keep the other inputs fixed. Find Annual reduction at matched service (MWh).

## Practice 2

2.1 · Use case B with Required water flow set to 30 L/s. Keep the other inputs fixed. Find Matched-speed electrical input (kW).

2.2 · Use case B with Required water flow set to 37 L/s. Keep the other inputs fixed. Find Matched-speed electrical input (kW).

2.3 · Use case B with Required water flow set to 44 L/s. Keep the other inputs fixed. Find Matched-speed electrical input (kW).

2.4 · Use case B with Required water flow set to 53 L/s. Keep the other inputs fixed. Find Matched-speed electrical input (kW).

2.5 · Use case B with Required water flow set to 60 L/s. Keep the other inputs fixed. Find Matched-speed electrical input (kW).

## Knowledge check

1. What equality determines steady flow through one pump and one network?

- A. Motor and valve losses
- B. Static and friction heads
- C. Machine and system heads at the same flow
- D. Speed and efficiency fractions

2. Which network most closely preserves similarity under speed variation?

- A. A fixed pressure regulator
- B. A clogged and changing filter
- C. An elevated reservoir with large lift
- D. A quadratic friction loop without lift

3. What should be added for two pumps operating in parallel?

- A. Efficiency percentages
- B. Individual flows at common head
- C. Both shutoff heads
- D. Heads at common flow

4. Which observation invalidates a claimed matched-service saving?

- A. Delivery falls below the required flow.
- B. Pump efficiency increases.
- C. The converter uses electricity.
- D. The valve loss declines.

5. Given Target fraction of design flow = 0.85, find Full-speed pump head at target.

- A. 40 m
- B. 45.55 m
- C. 74.45 m
- D. 32.31834 m

6. Given Flow at trial speed = 60 L/s, Required water flow = 37 L/s, find Trial flow margin.

- A. 23 L/s
- B. 97 L/s
- C. -36 L/s
- D. 59 L/s

7. Given Required water flow = 53 L/s, Full-speed pump head at target = 44.394444444 m, Pump efficiency under throttling = 0.79319444444, Motor efficiency = 0.9, find Throttled electrical input.

- A. 29.10006 kW
- B. 26.19005 kW
- C. 20.3428 kW
- D. 32.3334 kW

8. Given Throttled electrical input = 32.720035079 kW, Matched-speed electrical input = 20.313205019 kW, Annual service hours = 600 h, find Annual reduction at matched service.

- A. -11.58792 MWh
- B. 19.03202 MWh
- C. 7.444098 MWh
- D. 31.81994 MWh

## Research extension

Fit a pump map and system curve from three or more duties. Compare a tested impeller trim with speed control over two shift profiles. Exclude points outside the manufacturer's allowable envelope and report where the ranking reverses.

## References

- [US DOE · Pump systems and assessment tools](https://www.energy.gov/cmei/ito/pump-systems)
- [US DOE · Fan system performance](https://www.energy.gov/cmei/ito/fan-systems)

# EEC08 · Compressed air and demand losses

## Why is the compressor drawing power between shifts?

- Convert header pressure to an absolute compression ratio.
- Estimate loaded power from the pressure ratio and loaded time fraction from free-air demand.
- Separate the electricity effects of leak repair and pressure reduction.
- Test the proposed setting against critical end-use pressure.

## Define a common cubic metre

The compressor takes in air near atmospheric pressure and supplies a smaller volume of denser gas. A cubic metre at the inlet and a cubic metre at discharge contain very different masses. Pipe flow, catalogue capacity and tool consumption can therefore appear inconsistent even when the mass balance closes. Convert each flow to a common inlet state or mass basis. Record reference temperature, humidity and pressure alongside any standard volume.

For an ideal dry gas at equal temperature, a 1 m³/min actual flow at 800 kPa absolute corresponds to 8 m³/min at 100 kPa absolute. A gauge reading of 700 kPa in this example already represents a pressure above the local atmosphere. Adding that atmosphere once gives the correct pressure ratio of eight. Altitude, inlet restriction and compressor room heating all change the relationship between nameplate free-air delivery and actual mass capacity.

![EEC08 · Compressed air and demand losses](EEC08_equipment.svg)

All flows use equivalent inlet volume. Over a full cycle, 20 × 0.49375 = 9.875 m³/min. The air leaving the receiver splits between the tool and the leak.

## Why higher pressure costs twice

Compression requires work to move gas against increasing pressure. Intercooling and oil cooling can reduce gas temperature as pressure rises. A fitted polytropic path estimates how strongly the specific volume falls during compression. At prescribed inlet flow the idealized work rises with discharge ratio, even when no additional air reaches the tools.

A higher header pressure also drives more mass through unregulated paths. A small opening discharging from a high-pressure header to atmosphere can reach sonic conditions at its narrow section. At fixed upstream temperature, gas composition and geometry the choked mass flow scales with upstream absolute pressure. Lowering header pressure therefore reduces both work per unit mass and leakage mass. The two effects interact because the lower work applies to the remaining mass.

![EEC08 · Compressed air and demand losses](EEC08_detail.svg)

Measure the unloaded plateau with a power logger. At 6,000 h per year the retrofit saves 128.43 MWh in A and 95.34 MWh in B, each against its own starting condition.

## A leak survey needs an operating boundary

During a shutdown the header may still feed instrument purges, desiccant regeneration, control actuators and legitimate continuous services. A meter downstream of the dryer may omit purge air. A compressor inlet estimate includes it. Compare simultaneous flows only after locating the dryer, receiver, branch meters and known continuous users on the same drawing.

In the case model a fraction of aggregate effective leak area is removed. A 75% repair fraction leaves one quarter of the original area. Reducing absolute header pressure from 800 to 700 kPa multiplies residual leakage by another 0.875. For a starting loss of 4 m³/min the result is 0.875 m³/min. This does not imply that finding 75% of the leak locations will recover the same fraction of flow. Large openings can dominate the loss.

Compressed air stores enough energy to injure or kill. Before a leak repair, isolate the line and receiver section, lock it out and release the pressure. Confirm that the pressure is zero. Never search for a leak with bare hands, because an air jet can break the skin.

![EEC08 · Compressed air and demand losses](EEC08_study.svg)

Vary Fraction of leak area removed with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points.

## The receiver changes timing

In a load and unload system, a compressor delivers its rated free-air flow until pressure reaches a control limit. The compressor unloads while users draw down the stored air, then loads again. Over a complete cycle with the same initial and final gas inventory, average free-air production equals average consumption. A short interval ending with a fuller vessel instead credits air accumulation to apparent demand.

A larger receiver can lengthen the interval between transitions and make shutdown or sequencing strategies feasible. It does not eliminate steady leakage. If the package uses appreciable power to unload, a reduction in air use can mainly lengthen the period during which an energized machine produces little useful air. The electrical consequence depends on how far input falls when the inlet control changes state.

![Where leak repairs lose value](EEC08_principle.svg)

**Figure 4 · Where leak repairs lose value.** Annual reduction falls by 33.09 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Useful marginal power differs from average specific power

A loaded 120 kW machine with 20 m³/min delivery has a nominal specific power of 6 kW per m³/min. If unloading consumes 60 kW, shortening loaded time by one twentieth of a full cycle saves only 3 kW on average. The 60 kW common to both states remains. Multiplying every repaired leak by the full-load specific power overstates the benefit in this regime.

A plant with several compressors can behave differently. One unit may run continuously near its efficient point while another follows the residual demand. If leak repair allows a complete unit to stop, the avoided unloaded input appears as an additional step in savings. Read each motor meter and its mode flag before inferring a site response from a single package curve. Verify that the available capacity still covers the observed peak and agreed standby requirement.

![What sets annual compressor savings?](EEC08_decision.svg)

**Figure 5 · What sets annual compressor savings?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require at least 100 MWh of annual savings. Meet the pressure requirement as well. Use the operating map to check the decision criteria.

![Operating map · Annual reduction](EEC08_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Fraction of leak area removed and vertically for Unloaded fraction of full power. Require at least 100 MWh of annual savings. Meet the pressure requirement as well. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Check pressure where service is delivered

Air treatment, filters, piping and couplers consume part of the available pressure. Under transient demand the remote tool may dip below its minimum while the compressor discharge gauge remains inside its operating band. A restricted final connection can provoke a plant-wide increase in setpoint. Compare synchronized pressure traces across the suspect branch before assigning the entire deficit to the compressor.

The model assigns a fixed 60 kPa drop and a required end pressure of 500 kPa gauge. These values describe a classroom system. Even a positive steady margin can disappear during concurrent tool operation. Assess the lowest observed pressure, duration of the event, product acceptance and compressor operating limits before recommending control changes. A pressure reduction that lengthens an operation changes the annual service requirement. Confirm that critical pneumatic valves and instruments, including those that move equipment to a safe position, still work at the lower pressure before changing the setpoint.

## Scope

Fixed inlet conditions and free-air capacity, choked leakage, regulated useful demand and ideal two-state cycling. Intermediate blowdown, transitions, dryer purge, receiver temperature changes and dynamic pressure losses need separate data.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $f$ | Fraction of leak area removed | 1 | repair |
| $u$ | Unloaded fraction of full power | 1 | unload |
| $p_g$ | New header gauge pressure | kPa | pressure |
| $q_l$ | Leak flow at original pressure | m³/min | leak |
| $q_p$ | Regulated process air demand | m³/min | process |
| $t$ | Annual operating hours | h | hours |
| $\eta$ | Compression to grid efficiency factor | 1 | eff |
| $r$ | New absolute pressure ratio | 1 | ratio |
| $q_r$ | Residual free-air leakage | m³/min | after |
| $P_f$ | Original loaded power | kW | full |
| $P_l$ | Revised loaded power | kW | loaded |
| $d_o$ | Original loaded fraction | 1 | oldfrac |
| $d_n$ | Revised loaded fraction | 1 | newfrac |
| $P_o$ | Original mean grid input | kW | old |
| $P_n$ | Revised mean grid input | kW | new |
| $S$ | Annual reduction | MWh | saving |
| $G$ | End-use pressure margin | kPa | gap |

A kPa multiplied by a cubic metre is a kJ. Convert intake volume from minutes to seconds before computing power.

$$
r=\frac{p_g+100}{100}
$$

Use 100 kPa absolute inlet pressure. The original 700 kPa gauge header gives a ratio of eight.

$$
q_r=\frac{q_l\cdot \left(1-f\right)\cdot r}{8}
$$

At fixed temperature and choked flow, leak rate scales with remaining area and upstream absolute pressure.

$$
P_f=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({8}^{0.25}-1\right)}{\eta}
$$

A 20 m³/min free-air machine follows a fitted polytropic law with exponent 4/3. Convert minutes to seconds.

$$
P_l=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({r}^{0.25}-1\right)}{\eta}
$$

Use the same inlet volume flow and efficiency factor at the new pressure ratio.

$$
d_o=\frac{q_p+q_l}{20}
$$

Over complete receiver cycles the average output equals demand.

$$
d_n=\frac{q_p+q_r}{20}
$$

Use free-air volumes throughout. All slider combinations fit within capacity.

$$
P_o=P_f\cdot \left(d_o+\left(1-d_o\right)\cdot u\right)
$$

An unloaded compressor still consumes electricity.

$$
P_n=P_l\cdot \left(d_n+\left(1-d_n\right)\cdot u\right)
$$

The selected unloaded fraction applies to both pressure settings.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

Convert mean kW avoided to MWh over the operating schedule.

$$
G=p_g-60-500
$$

Allow 60 kPa distribution drop and 500 kPa minimum at the consumer. Reject a negative margin.

## Derivation

### Integrate the polytropic path

For $pv^n$ constant and specific volume $v$, write $v=v_1(p_1/p)^{1/n}$. Integrate $v\,dp$ from inlet to discharge. Multiply by mass flow to obtain $\dot W=\dot V_1p_1[n/(n-1)](r^{(n-1)/n}-1)$ before the efficiency correction.

### Close the receiver cycle

For loaded fraction $d$ and rated free-air flow $Q_f$, output over a period $T$ is $dTQ_f$. Set this equal to $T(Q_p+Q_l)$ when the receiver returns to its starting mass. Cancelling time gives the required loaded fraction.

### Convert duty to electricity

Unloaded input is $uP_f$ at the selected pressure. Time weighting gives $\bar P=P_f[u+(1-u)d]$. The sensitivity at fixed pressure is $d\bar P/dQ=P_f(1-u)/Q_f$. Keep the two pressure calculations separate when combining savings.

## Go deeper

### Test the isothermal limit

Set $z=(n-1)/n$. Then $(r^z-1)/z$ approaches $\ln r$ as $z$ tends to zero. At ratio eight and 20 m³/min, the isothermal reference is 69.31 kW before efficiency losses. Compare that value with the polytropic model on the same air basis.

### Estimate loss from a pressure decay record

For isothermal air in effective volume $V$, the free-air equivalent lost in a pressure drop $\Delta p$ is $V\Delta p/p_1$ at matching temperature. Divide by elapsed time and subtract legitimate consumption. Temperature relaxation and uncertain connected volume bias the result.

### Separate the combined saving

Calculate four scenarios using original and repaired area at original and lower pressure. Subtract their two single-project savings from the joint result. The residual includes the change in work assigned to repaired leaks. Report the order used for allocating it.

## Low unloaded power

Repair 75% of leak area and reduce header pressure from 700 to 600 kPa gauge. The compressor draws 15% of full input while unloaded.

- Fraction of leak area removed  $f=0.75$
- Unloaded fraction of full power  $u=0.15$
- New header gauge pressure  $p_g=600\,\text{kPa}$
- Leak flow at original pressure  $q_l=4\,\text{m³/min}$
- Regulated process air demand  $q_p=9\,\text{m³/min}$
- Annual operating hours  $t=6000\,\text{h}$
- Compression to grid efficiency factor  $\eta=0.76$

### New absolute pressure ratio

Use 100 kPa absolute inlet pressure. The original 700 kPa gauge header gives a ratio of eight.

$$
r=\frac{p_g+100}{100}
$$

$$
r\approx \frac{600+100}{100}
$$

$$
r\approx 7
$$

### Residual free-air leakage

At fixed temperature and choked flow, leak rate scales with remaining area and upstream absolute pressure.

$$
q_r=\frac{q_l\cdot \left(1-f\right)\cdot r}{8}
$$

$$
q_r\approx \frac{4\times \left(1-0.75\right)\times 7}{8}
$$

$$
q_r\approx 0.875\,\text{m³/min}
$$

### Original loaded power

A 20 m³/min free-air machine follows a fitted polytropic law with exponent 4/3. Convert minutes to seconds.

$$
P_f=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({8}^{0.25}-1\right)}{\eta}
$$

$$
P_f\approx \frac{100\times \frac{20}{60}\times 4\times \left({8}^{0.25}-1\right)}{0.76}
$$

$$
P_f\approx 119.61278\,\text{kW}
$$

### Revised loaded power

Use the same inlet volume flow and efficiency factor at the new pressure ratio.

$$
P_l=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({r}^{0.25}-1\right)}{\eta}
$$

$$
P_l\approx \frac{100\times \frac{20}{60}\times 4\times \left({7}^{0.25}-1\right)}{0.76}
$$

$$
P_l\approx 109.92571\,\text{kW}
$$

### Original loaded fraction

Over complete receiver cycles the average output equals demand.

$$
d_o=\frac{q_p+q_l}{20}
$$

$$
d_o\approx \frac{9+4}{20}
$$

$$
d_o\approx 0.65
$$

### Revised loaded fraction

Use free-air volumes throughout. All slider combinations fit within capacity.

$$
d_n=\frac{q_p+q_r}{20}
$$

$$
d_n\approx \frac{9+0.875}{20}
$$

$$
d_n\approx 0.49375
$$

### Original mean grid input

An unloaded compressor still consumes electricity.

$$
P_o=P_f\cdot \left(d_o+\left(1-d_o\right)\cdot u\right)
$$

$$
P_o\approx 119.61278\times \left(0.65+\left(1-0.65\right)\times 0.15\right)
$$

$$
P_o\approx 84.027976\,\text{kW}
$$

### Revised mean grid input

The selected unloaded fraction applies to both pressure settings.

$$
P_n=P_l\cdot \left(d_n+\left(1-d_n\right)\cdot u\right)
$$

$$
P_n\approx 109.92571\times \left(0.49375+\left(1-0.49375\right)\times 0.15\right)
$$

$$
P_n\approx 62.623304\,\text{kW}
$$

### Annual reduction

Convert mean kW avoided to MWh over the operating schedule.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(84.027976-62.623304\right)\times 6000}{1000}
$$

$$
S\approx 128.42803\,\text{MWh}
$$

### End-use pressure margin

Allow 60 kPa distribution drop and 500 kPa minimum at the consumer. Reject a negative margin.

$$
G=p_g-60-500
$$

$$
G\approx 600-60-500
$$

$$
G\approx 40\,\text{kPa}
$$

Annual electricity falls by 128.43 MWh. The illustrative pressure budget leaves 40 kPa at the critical end use above its minimum. Verify peak draw separately.

## High unloaded power

Apply exactly the same change to a package that draws 55% of loaded power while unloaded.

- Fraction of leak area removed  $f=0.75$
- Unloaded fraction of full power  $u=0.55$
- New header gauge pressure  $p_g=600\,\text{kPa}$
- Leak flow at original pressure  $q_l=4\,\text{m³/min}$
- Regulated process air demand  $q_p=9\,\text{m³/min}$
- Annual operating hours  $t=6000\,\text{h}$
- Compression to grid efficiency factor  $\eta=0.76$

### New absolute pressure ratio

Use 100 kPa absolute inlet pressure. The original 700 kPa gauge header gives a ratio of eight.

$$
r=\frac{p_g+100}{100}
$$

$$
r\approx \frac{600+100}{100}
$$

$$
r\approx 7
$$

### Residual free-air leakage

At fixed temperature and choked flow, leak rate scales with remaining area and upstream absolute pressure.

$$
q_r=\frac{q_l\cdot \left(1-f\right)\cdot r}{8}
$$

$$
q_r\approx \frac{4\times \left(1-0.75\right)\times 7}{8}
$$

$$
q_r\approx 0.875\,\text{m³/min}
$$

### Original loaded power

A 20 m³/min free-air machine follows a fitted polytropic law with exponent 4/3. Convert minutes to seconds.

$$
P_f=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({8}^{0.25}-1\right)}{\eta}
$$

$$
P_f\approx \frac{100\times \frac{20}{60}\times 4\times \left({8}^{0.25}-1\right)}{0.76}
$$

$$
P_f\approx 119.61278\,\text{kW}
$$

### Revised loaded power

Use the same inlet volume flow and efficiency factor at the new pressure ratio.

$$
P_l=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({r}^{0.25}-1\right)}{\eta}
$$

$$
P_l\approx \frac{100\times \frac{20}{60}\times 4\times \left({7}^{0.25}-1\right)}{0.76}
$$

$$
P_l\approx 109.92571\,\text{kW}
$$

### Original loaded fraction

Over complete receiver cycles the average output equals demand.

$$
d_o=\frac{q_p+q_l}{20}
$$

$$
d_o\approx \frac{9+4}{20}
$$

$$
d_o\approx 0.65
$$

### Revised loaded fraction

Use free-air volumes throughout. All slider combinations fit within capacity.

$$
d_n=\frac{q_p+q_r}{20}
$$

$$
d_n\approx \frac{9+0.875}{20}
$$

$$
d_n\approx 0.49375
$$

### Original mean grid input

An unloaded compressor still consumes electricity.

$$
P_o=P_f\cdot \left(d_o+\left(1-d_o\right)\cdot u\right)
$$

$$
P_o\approx 119.61278\times \left(0.65+\left(1-0.65\right)\times 0.55\right)
$$

$$
P_o\approx 100.77376\,\text{kW}
$$

### Revised mean grid input

The selected unloaded fraction applies to both pressure settings.

$$
P_n=P_l\cdot \left(d_n+\left(1-d_n\right)\cdot u\right)
$$

$$
P_n\approx 109.92571\times \left(0.49375+\left(1-0.49375\right)\times 0.55\right)
$$

$$
P_n\approx 84.883261\,\text{kW}
$$

### Annual reduction

Convert mean kW avoided to MWh over the operating schedule.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(100.77376-84.883261\right)\times 6000}{1000}
$$

$$
S\approx 95.343022\,\text{MWh}
$$

### End-use pressure margin

Allow 60 kPa distribution drop and 500 kPa minimum at the consumer. Reject a negative margin.

$$
G=p_g-60-500
$$

$$
G\approx 600-60-500
$$

$$
G\approx 40\,\text{kPa}
$$

The air saved is unchanged but annual savings fall to 95.34 MWh. Investigate unloading behaviour and sequencing before assigning a monetary value to leak repair.

## Plant Reality

### The leak survey was right, but the bill barely moved

Maintenance verifies smaller air losses after a weekend repair. Operations reports that a compressor still runs most of the shift. Receiver pressure stays near its setpoint. A run-hours counter cannot distinguish full delivery from unloaded rotation.

The pressure band and receiver volume determine the timing of load transitions. In a long steady observation window, the loaded fraction follows the free-air balance. The unloaded fraction still incurs oil circulation, cooling and internal losses. That penalty determines how much the electricity meter responds to reduced flow.

Reconcile the field readings · Case B

### Residual free-air leakage

At fixed temperature and choked flow, leak rate scales with remaining area and upstream absolute pressure.

$$
q_r=\frac{q_l\cdot \left(1-f\right)\cdot r}{8}
$$

$$
q_r\approx \frac{4\times \left(1-0.75\right)\times 7}{8}
$$

$$
q_r\approx 0.875\,\text{m³/min}
$$

### Revised loaded fraction

Use free-air volumes throughout. All slider combinations fit within capacity.

$$
d_n=\frac{q_p+q_r}{20}
$$

$$
d_n\approx \frac{9+0.875}{20}
$$

$$
d_n\approx 0.49375
$$

### Revised mean grid input

The selected unloaded fraction applies to both pressure settings.

$$
P_n=P_l\cdot \left(d_n+\left(1-d_n\right)\cdot u\right)
$$

$$
P_n\approx 109.92571\times \left(0.49375+\left(1-0.49375\right)\times 0.55\right)
$$

$$
P_n\approx 84.883261\,\text{kW}
$$

### Annual reduction

Convert mean kW avoided to MWh over the operating schedule.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(100.77376-84.883261\right)\times 6000}{1000}
$$

$$
S\approx 95.343022\,\text{MWh}
$$

### What to measure

Record compressor kW, load status, header pressure and delivered air on one clock. Compare running unloaded power with the value during a fully loaded interval. Repeat the non-production flow test at the same absolute pressure and isolate legitimate continuous users in the measurement plan.

### Operating decision

At 55% unloaded power the predicted saving falls below the 100 MWh objective. Examine sequencing or an appropriately sized trim machine before purchasing another large unit. Verify end-use pressure under the highest coincident demand because a steady average cannot demonstrate transient pressure compliance.

## Lab

Trace air demand, pressure and off-load electricity through the compressor station.

Require at least 100 MWh of annual savings. Meet the pressure requirement as well.

Reconcile the expected power reduction against an independent header test.

## Check your reasoning

### Is the entire measured demand leakage?

During a non-production interval a 20 m³/min unit loads for 90 seconds in every 600 seconds.

Average delivery is $20(90/600)=3$ m³/min. If verified purges use 1.2 m³/min, the unexplained balance is 1.8 m³/min. Confirm inventory closure and other legitimate uses before classifying it.

### How much electricity is avoided over 5,000 hours?

A 100 kW compressor draws 40 kW unloaded. Repairs reduce loaded fraction from 0.70 to 0.50.

Mean powers are 82 and 70 kW. Multiply the 12 kW difference by 5,000 hours to obtain 60 MWh. Ignoring unloaded input would predict 100 MWh.

### Does the remote user receive its 500 kPa minimum?

The header reads 600 kPa gauge and total pressure drop spikes to 135 kPa.

The end pressure reaches only 465 kPa, a 35 kPa deficit. Compare the timing of the machine cycle with pressure upstream and downstream of the filter to identify the restrictive path.

### Does repairing 30% of leak area meet both the electricity and pressure requirements?

Start from case A. Set Fraction of leak area removed = 0.3, Unloaded fraction of full power = 0.275. Require at least 100 MWh of annual savings. Meet the pressure requirement as well.

### New absolute pressure ratio

Use 100 kPa absolute inlet pressure. The original 700 kPa gauge header gives a ratio of eight.

$$
r=\frac{p_g+100}{100}
$$

$$
r\approx \frac{600+100}{100}
$$

$$
r\approx 7
$$

### Residual free-air leakage

At fixed temperature and choked flow, leak rate scales with remaining area and upstream absolute pressure.

$$
q_r=\frac{q_l\cdot \left(1-f\right)\cdot r}{8}
$$

$$
q_r\approx \frac{4\times \left(1-0.3\right)\times 7}{8}
$$

$$
q_r\approx 2.45\,\text{m³/min}
$$

### Original loaded power

A 20 m³/min free-air machine follows a fitted polytropic law with exponent 4/3. Convert minutes to seconds.

$$
P_f=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({8}^{0.25}-1\right)}{\eta}
$$

$$
P_f\approx \frac{100\times \frac{20}{60}\times 4\times \left({8}^{0.25}-1\right)}{0.76}
$$

$$
P_f\approx 119.61278\,\text{kW}
$$

### Revised loaded power

Use the same inlet volume flow and efficiency factor at the new pressure ratio.

$$
P_l=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({r}^{0.25}-1\right)}{\eta}
$$

$$
P_l\approx \frac{100\times \frac{20}{60}\times 4\times \left({7}^{0.25}-1\right)}{0.76}
$$

$$
P_l\approx 109.92571\,\text{kW}
$$

### Original loaded fraction

Over complete receiver cycles the average output equals demand.

$$
d_o=\frac{q_p+q_l}{20}
$$

$$
d_o\approx \frac{9+4}{20}
$$

$$
d_o\approx 0.65
$$

### Revised loaded fraction

Use free-air volumes throughout. All slider combinations fit within capacity.

$$
d_n=\frac{q_p+q_r}{20}
$$

$$
d_n\approx \frac{9+2.45}{20}
$$

$$
d_n\approx 0.5725
$$

### Original mean grid input

An unloaded compressor still consumes electricity.

$$
P_o=P_f\cdot \left(d_o+\left(1-d_o\right)\cdot u\right)
$$

$$
P_o\approx 119.61278\times \left(0.65+\left(1-0.65\right)\times 0.275\right)
$$

$$
P_o\approx 89.261035\,\text{kW}
$$

### Revised mean grid input

The selected unloaded fraction applies to both pressure settings.

$$
P_n=P_l\cdot \left(d_n+\left(1-d_n\right)\cdot u\right)
$$

$$
P_n\approx 109.92571\times \left(0.5725+\left(1-0.5725\right)\times 0.275\right)
$$

$$
P_n\approx 75.855612\,\text{kW}
$$

### Annual reduction

Convert mean kW avoided to MWh over the operating schedule.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(89.261035-75.855612\right)\times 6000}{1000}
$$

$$
S\approx 80.432538\,\text{MWh}
$$

### End-use pressure margin

Allow 60 kPa distribution drop and 500 kPa minimum at the consumer. Reject a negative margin.

$$
G=p_g-60-500
$$

$$
G\approx 600-60-500
$$

$$
G\approx 40\,\text{kPa}
$$

Annual reduction = 80.4325 MWh. Revised mean grid input = 75.8556 kW. The selected test fails. The end-use margin is 40 kPa but energy falls nearly 20 MWh short of the target. Quantify how much more effective leak area must be repaired at this unloading behaviour.

### How much benefit survives when unloading consumes more than half of loaded power?

Start from case B. Set Fraction of leak area removed = 0.1, Unloaded fraction of full power = 0.575. Require at least 100 MWh of annual savings. Meet the pressure requirement as well.

### New absolute pressure ratio

Use 100 kPa absolute inlet pressure. The original 700 kPa gauge header gives a ratio of eight.

$$
r=\frac{p_g+100}{100}
$$

$$
r\approx \frac{600+100}{100}
$$

$$
r\approx 7
$$

### Residual free-air leakage

At fixed temperature and choked flow, leak rate scales with remaining area and upstream absolute pressure.

$$
q_r=\frac{q_l\cdot \left(1-f\right)\cdot r}{8}
$$

$$
q_r\approx \frac{4\times \left(1-0.1\right)\times 7}{8}
$$

$$
q_r\approx 3.15\,\text{m³/min}
$$

### Original loaded power

A 20 m³/min free-air machine follows a fitted polytropic law with exponent 4/3. Convert minutes to seconds.

$$
P_f=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({8}^{0.25}-1\right)}{\eta}
$$

$$
P_f\approx \frac{100\times \frac{20}{60}\times 4\times \left({8}^{0.25}-1\right)}{0.76}
$$

$$
P_f\approx 119.61278\,\text{kW}
$$

### Revised loaded power

Use the same inlet volume flow and efficiency factor at the new pressure ratio.

$$
P_l=\frac{100\cdot \frac{20}{60}\cdot 4\cdot \left({r}^{0.25}-1\right)}{\eta}
$$

$$
P_l\approx \frac{100\times \frac{20}{60}\times 4\times \left({7}^{0.25}-1\right)}{0.76}
$$

$$
P_l\approx 109.92571\,\text{kW}
$$

### Original loaded fraction

Over complete receiver cycles the average output equals demand.

$$
d_o=\frac{q_p+q_l}{20}
$$

$$
d_o\approx \frac{9+4}{20}
$$

$$
d_o\approx 0.65
$$

### Revised loaded fraction

Use free-air volumes throughout. All slider combinations fit within capacity.

$$
d_n=\frac{q_p+q_r}{20}
$$

$$
d_n\approx \frac{9+3.15}{20}
$$

$$
d_n\approx 0.6075
$$

### Original mean grid input

An unloaded compressor still consumes electricity.

$$
P_o=P_f\cdot \left(d_o+\left(1-d_o\right)\cdot u\right)
$$

$$
P_o\approx 119.61278\times \left(0.65+\left(1-0.65\right)\times 0.575\right)
$$

$$
P_o\approx 101.82038\,\text{kW}
$$

### Revised mean grid input

The selected unloaded fraction applies to both pressure settings.

$$
P_n=P_l\cdot \left(d_n+\left(1-d_n\right)\cdot u\right)
$$

$$
P_n\approx 109.92571\times \left(0.6075+\left(1-0.6075\right)\times 0.575\right)
$$

$$
P_n\approx 91.58873\,\text{kW}
$$

### Annual reduction

Convert mean kW avoided to MWh over the operating schedule.

$$
S=\frac{\left(P_o-P_n\right)\cdot t}{1000}
$$

$$
S\approx \frac{\left(101.82038-91.58873\right)\times 6000}{1000}
$$

$$
S\approx 61.389882\,\text{MWh}
$$

### End-use pressure margin

Allow 60 kPa distribution drop and 500 kPa minimum at the consumer. Reject a negative margin.

$$
G=p_g-60-500
$$

$$
G\approx 600-60-500
$$

$$
G\approx 40\,\text{kPa}
$$

Annual reduction = 61.3899 MWh. Revised mean grid input = 91.5887 kW. The selected test fails. The pressure screen still passes. A 57.5% unloaded draw and little repaired area leave the annual benefit about 39 MWh short. Examine staging and actual unload power.

**Pitfall** · Use gauge pressure in the compression ratio.

Compression work requires absolute pressure at both boundaries. Include actual inlet pressure.

**Pitfall** · Treat unloaded operation as shutdown.

Measure unloaded kW over stable cycles. Residual consumption reduces the value of smaller air demand.

**Pitfall** · Price every leak at average plant specific power.

The marginal machine and its control state determine how much power changes when one leak disappears.

### Predict the map trial

Keep all case A settings except Fraction of leak area removed = 0.15 and Unloaded fraction of full power = 0.65. How will Annual reduction change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Fraction of leak area removed set to 0. Keep the other inputs fixed. Find Annual reduction (MWh).

1.2 · Use case A with Fraction of leak area removed set to 0.25. Keep the other inputs fixed. Find Annual reduction (MWh).

1.3 · Use case A with Fraction of leak area removed set to 0.5. Keep the other inputs fixed. Find Annual reduction (MWh).

1.4 · Use case A with Fraction of leak area removed set to 0.7. Keep the other inputs fixed. Find Annual reduction (MWh).

1.5 · Use case A with Fraction of leak area removed set to 1. Keep the other inputs fixed. Find Annual reduction (MWh).

## Practice 2

2.1 · Use case B with Unloaded fraction of full power set to 0.05. Keep the other inputs fixed. Find Revised mean grid input (kW).

2.2 · Use case B with Unloaded fraction of full power set to 0.225. Keep the other inputs fixed. Find Revised mean grid input (kW).

2.3 · Use case B with Unloaded fraction of full power set to 0.4. Keep the other inputs fixed. Find Revised mean grid input (kW).

2.4 · Use case B with Unloaded fraction of full power set to 0.6. Keep the other inputs fixed. Find Revised mean grid input (kW).

2.5 · Use case B with Unloaded fraction of full power set to 0.75. Keep the other inputs fixed. Find Revised mean grid input (kW).

## Knowledge check

1. What must match at both ends of a receiver balance interval to ignore accumulation?

- A. Tool count
- B. Clock time of day
- C. Motor current alone
- D. Stored air mass

2. How does choked leakage vary at fixed area and temperature?

- A. In proportion to upstream absolute pressure
- B. Only with receiver size
- C. In proportion to pressure squared
- D. Inversely with gauge pressure

3. Which quantity directly reduces the power saving from less loaded time at fixed loaded input?

- A. Larger data storage
- B. More measurement intervals
- C. Higher unloaded input
- D. Lower unloaded input

4. Where should compliance with the critical tool requirement be checked?

- A. At the intake filter alone
- B. At the receiver during shutdown
- C. At the tool during its demanding interval
- D. At the utility meter

5. Given Leak flow at original pressure = 3.8 m³/min, Fraction of leak area removed = 0.95, New absolute pressure ratio = 7.8, find Residual free-air leakage.

- A. 0.02375 m³/min
- B. 0.18525 m³/min
- C. 0.04875 m³/min
- D. 0.1069541 m³/min

6. Given Regulated process air demand = 12 m³/min, Residual free-air leakage = 0.6615 m³/min, find Revised loaded fraction.

- A. 0.083075
- B. 0.633075
- C. 0.566925
- D. 0.65

7. Given Revised loaded power = 140.94008564 kW, Revised loaded fraction = 0.46325, Unloaded fraction of full power = 0.7, find Revised mean grid input.

- A. 12.33578 kW
- B. 209.6519 kW
- C. 167.9908 kW
- D. 118.2452 kW

8. Given New header gauge pressure = 570 kPa, find End-use pressure margin.

- A. 10 kPa
- B. 130 kPa
- C. 17.32051 kPa
- D. 5.773503 kPa

## Research extension

Use a week of synchronized compressor power, discharge pressure and operating flags. Fit separate loaded and unloaded power curves. Predict a withheld production shift and test whether the estimated value of leakage repair is robust to a change in compressor sequencing.

## References

- [US DOE · Improving Compressed Air System Performance](https://www.energy.gov/sites/default/files/2016/03/f30/Improving%20Compressed%20Air%20Sourcebook%20version%203.pdf)
- [US DOE · Minimize compressed air leaks](https://www.energy.gov/sites/prod/files/2014/05/f16/compressed_air3.pdf)

# EEC09 · Steam and condensate recovery

## How much fuel does a returned tonne of condensate displace?

- Determine flash yield across a condensate pressure reduction.
- Distinguish generated vapour from useful displacement of live steam.
- Close the boiler feedwater, makeup and fuel balances.
- Identify duplicate credits in a proposed recovery estimate.

## Place each kilogram on a flow path

Steam leaves a boiler carrying enthalpy supplied by fuel and by the water entering the plant. At a process exchanger the vapour condenses and transfers much of its energy to the product. The liquid can still be hotter than atmospheric boiling water because the exchanger operates under pressure. A return scheme has two potential products, useful low-pressure vapour and warm liquid for boiler feed.

Trace the branches separately. The main exchanger consumes a prescribed high-pressure steam flow. A second user requires low-pressure steam on a mass basis and retains none of it for boiler return. A separate failed trap loses live steam. In the original system all process condensate is discarded. The revised arrangement routes a selected fraction to a flash vessel. The remaining liquid and vapour have different destinations and therefore different values.

![EEC09 · Steam and condensate recovery](EEC09_equipment.svg)

The two outlet masses sum to the recovered 4,000 kg/h. Failed-open trap leakage is accounted for separately in the boiler demand.

## A steam trap is a phase-selective drain

A working drain removes condensate and noncondensable gases while restricting live steam loss. As hot liquid crosses a pressure reduction its equilibrium boiling temperature decreases. Part of the liquid evaporates to absorb the energy that the remaining liquid must release as it cools. A visible plume downstream of a trap can therefore arise from normal flashing. A plume alone does not quantify failed-open leakage.

A restricted drain can instead cause liquid to accumulate upstream. The useful condensing area changes, the process heats more slowly and the control valve may demand more steam. A nominal fuel reduction accompanied by slower batch heating can indicate lost production. Compare process temperatures, trap inlet and discharge conditions, operating cycle and available diagnostic records before attributing a change in boiler output to leakage.

![EEC09 · Steam and condensate recovery](EEC09_detail.svg)

The pressure change fixes the vapour produced. The receiving process fixes how much of it has value.

## Enthalpy determines flash yield

Consider a pressure reduction with negligible heat exchange, shaft work and changes in kinetic or potential energy between the selected endpoints. Total specific enthalpy is then conserved. At atmospheric pressure saturated liquid carries about 419 kJ/kg. Each kilogram that vaporizes at that pressure absorbs about 2,257 kJ more. The entering condensate carries approximately 763 kJ/kg under the stated saturation assumption.

The 344 kJ/kg surplus above the final liquid state generates about 0.152 kg vapour per kilogram fed to the vessel. The other 0.848 kg remains liquid. Lower inlet temperature, higher receiver pressure or heat loss upstream can reduce this yield. A stream entering below the final saturated-liquid enthalpy remains subcooled in this equilibrium screen. A negative calculated quality signals the wrong phase model.

![EEC09 · Steam and condensate recovery](EEC09_study.svg)

Vary Condensate routed to flash vessel with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Coincident demand determines useful recovery

At 4,000 kg/h into the vessel, about 610 kg/h flashes. A low-pressure user accepting only 50 kg/h cannot absorb the full stream. The remaining vapour leaves this study boundary uncredited. This example assumes that an external sink can maintain receiver pressure. A real restricted discharge can raise pressure and change both flash yield and drainage behaviour.

The exercise assumes the secondary service can use either throttled live steam or recovered vapour kilogram for kilogram. This can be appropriate for a mass-controlled direct use within its enthalpy tolerance. A heat-limited reboiler needs a separate enthalpy calculation. Equal masses of initially superheated and saturated steam can deliver different heat. Reconcile the service at the consumer before applying an apparent steam credit to the boiler.

A restricted or closed outlet can also raise the pressure above the design limit of the flash vessel. The vessel needs overpressure protection sized by a qualified person. Its vent must discharge to a safe place. Flash steam and hot condensate can scald. Condensate left in a steam line can cause violent water hammer, so lines must be drained and warmed slowly before steam is admitted.

![How much flash steam has a buyer?](EEC09_principle.svg)

**Figure 4 · How much flash steam has a buyer?** Fuel input avoided falls by 413.92 kW from A to B. The last column gives B minus A. Differences use unrounded values.

## Follow the liquid to the fuel meter

Returned water displaces cold makeup and brings sensible heat to the feedwater system. Only the liquid leaving the separator is available for this return. The flash fraction has already left as vapour whether the vapour found a use or escaped. Liquid temperature may also fall between the vessel and feedwater tank. Use the measured temperature at the selected balance boundary.

First calculate new steam production. Subtract liquid return to find makeup. Multiply each incoming water flow by its own enthalpy and subtract the sum from steam enthalpy leaving. Divide the remaining heat requirement by boiler efficiency on the specified heating-value basis. This calculation already captures warm feedwater. Crediting the same feedwater temperature increase again in an economizer calculation inflates the savings.

![When does another kilogram of return save fuel?](EEC09_decision.svg)

**Figure 5 · When does another kilogram of return save fuel?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Seek at least 700 kW of fuel input avoided with the actual flash demand.

![Operating map · Fuel input avoided](EEC09_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Condensate routed to flash vessel and vertically for Low-pressure steam demand. Seek at least 700 kW of fuel input avoided with the actual flash demand. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Reconcile the whole steam plant

A decrease in boiler demand can change excess air, cycling frequency and stack temperature. Using one efficiency for both cases isolates the steam-system effects. A commissioning analysis should compare fuel and generated steam across load bins, accounting for boiler staging and startup periods. Direct efficiency compares useful enthalpy rise with fuel input. An indirect loss budget checks whether flue-gas, casing and unburned losses plausibly explain the difference.

The teaching balance excludes blowdown. An actual return system also changes dissolved solids, treatment demand and the heat carried by purge water. Establish whether condensate is suitable for return and identify any quality-related diversion periods from the plant record. Reconcile boiler, makeup, liquid return and blowdown meters across a period with stable tank inventory. A water balance provides an independent check on a fuel-saving claim.

## Scope

Rounded steam properties, steady inventories, clean return, fixed LHV efficiency and equal-mass substitution at the secondary sink. No blowdown, deaerator steam, pump power or pressure-control dynamics. Use measured states and a full steam-property model outside these assumptions.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $f$ | Condensate routed to flash vessel | 1 | fraction |
| $D$ | Low-pressure steam demand | kg/h | sink |
| $L$ | Residual live steam leak | kg/h | trap |
| $T_r$ | Liquid return temperature | °C | ret |
| $T_m$ | Makeup water temperature | °C | makeup |
| $\eta_b$ | Boiler efficiency on LHV basis | 1 | eff |
| $M$ | High-pressure process steam | kg/h | process |
| $x$ | Flash vapour mass fraction | 1 | flash |
| $F$ | Flash steam generated | kg/h | vap |
| $U$ | Flash steam used | kg/h | credit |
| $V$ | Unused flash vent | kg/h | vent |
| $R$ | Returned liquid | kg/h | liquid |
| $B_o$ | Original boiler production | kg/h | original |
| $B_n$ | Revised boiler production | kg/h | steam |
| $W$ | Revised makeup water | kg/h | water |
| $P_o$ | Original fuel input | kW | old |
| $P_n$ | Revised fuel input | kW | new |
| $S$ | Fuel input avoided | kW | saving |
| $W_s$ | Makeup water avoided | kg/h | watersave |

Steam in kg/h times an enthalpy difference in kJ/kg gives kJ/h. Divide by 3,600 to obtain kW.

$$
x=\frac{763-419}{2257}
$$

Use rounded saturated-liquid enthalpies at 10 bar absolute and atmospheric pressure, and 2,257 kJ/kg latent heat at the receiver.

$$
F=M\cdot f\cdot x
$$

Only recovered process condensate reaches the pressure reduction. Trap leakage is lost separately.

$$
U=\min\left(F,D\right)
$$

The simultaneous low-pressure user caps recovered steam use. It can accept saturated or throttled steam on an equal mass basis.

$$
V=F-U
$$

No additional heat credit is assigned to vented vapour.

$$
R=M\cdot f-F
$$

Subtract every kilogram flashed, whether used or vented.

$$
B_o=M+D+200
$$

The original plant discards all condensate and leaks 200 kg/h. The low-pressure user consumes steam directly.

$$
B_n=M+D-U+L
$$

Recovered vapour displaces live steam. Both the remaining leak and unreplaced demand require boiler production.

$$
W=B_n-R
$$

Exclude blowdown. Only liquid from the flash vessel returns to feedwater.

$$
P_o=\frac{B_o\cdot \left(2778-4.18\cdot T_m\right)}{3600\cdot \eta_b}
$$

Boiler steam enthalpy is 2,778 kJ/kg. Use liquid heat capacity 4.18 kJ/(kg K) and 3,600 seconds per hour.

$$
P_n=\frac{B_n\cdot 2778-4.18\cdot \left(R\cdot T_r+W\cdot T_m\right)}{3600\cdot \eta_b}
$$

Close the enthalpy balance from two separate water inlets to the generated steam.

$$
S=P_o-P_n
$$

Compare the original and revised fuel meters at unchanged process and low-pressure mass demands.

$$
W_s=B_o-W
$$

Original makeup equals original boiler production under this boundary.

## Derivation

### Split an entering liquid stream

For inlet enthalpy $h_i$ and outlet liquid and vapour enthalpies $h_f,h_g$, write $h_i=(1-x)h_f+xh_g$. Rearrangement gives $x=(h_i-h_f)/(h_g-h_f)$. This is a two-phase quality only between zero and one.

### Close the two mass balances

With process flow $M$, routed fraction $f$ and demand $D$, vapour is $F=fMx$ and useful vapour is $U=\min(F,D)$. Liquid return is $R=fM-F$. Boiler production is $B=M+D-U+L$ and makeup is $W=B-R$.

### Separate fuel savings without duplication

Let $B_o$ be original production, $h_s$ steam enthalpy and $h_m,h_r$ makeup and returned liquid enthalpies. Substitute $W=B-R$ into the boiler balance. The avoided fuel rate in kW is $[(B_o-B)(h_s-h_m)+R(h_r-h_m)]/(3600\eta_b)$ for kg/h and kJ/kg.

## Go deeper

### Value heat delivered instead of mass

For a heat-controlled secondary user with common outlet enthalpy $h_c$, each kilogram of recovered vapour displaces $(h_g-h_c)/(h_{\rm live}-h_c)$ kilograms of throttled steam. At 2,676, 2,778 and 419 kJ/kg respectively, the ratio is about 0.957.

### Add a dissolved-solids balance

For makeup concentration $c_m$, clean return and blowdown concentration $c_b$, steady state gives $Wc_m=B_dc_b$ when steam carries negligible solids. Combine with $W+R=B+B_d$ to obtain $B_d=(B-R)c_m/(c_b-c_m)$. Include its enthalpy at the boiler boundary.

### Find the saturation point of the credit

At constant yield and positive $M$, the fraction at which flash production meets demand is $D/(Mx)$. Above this fraction, liquid recovery can still save fuel while additional vapour finds no user. For case A the transition is near 0.656.

## A simultaneous steam consumer

Recover 80% of a 5,000 kg/h condensate stream while the low-pressure user needs 500 kg/h. Reduce separate live steam leaks from 200 to 25 kg/h.

- Condensate routed to flash vessel  $f=0.8$
- Low-pressure steam demand  $D=500\,\text{kg/h}$
- Residual live steam leak  $L=25\,\text{kg/h}$
- Liquid return temperature  $T_r=90\,\text{°C}$
- Makeup water temperature  $T_m=15\,\text{°C}$
- Boiler efficiency on LHV basis  $\eta_b=0.82$
- High-pressure process steam  $M=5000\,\text{kg/h}$

### Flash vapour mass fraction

Use rounded saturated-liquid enthalpies at 10 bar absolute and atmospheric pressure, and 2,257 kJ/kg latent heat at the receiver.

$$
x=\frac{763-419}{2257}
$$

$$
x\approx \frac{763-419}{2257}
$$

$$
x\approx 0.15241471
$$

### Flash steam generated

Only recovered process condensate reaches the pressure reduction. Trap leakage is lost separately.

$$
F=M\cdot f\cdot x
$$

$$
F\approx 5000\times 0.8\times 0.15241471
$$

$$
F\approx 609.65884\,\text{kg/h}
$$

### Flash steam used

The simultaneous low-pressure user caps recovered steam use. It can accept saturated or throttled steam on an equal mass basis.

$$
U=\min\left(F,D\right)
$$

$$
U\approx \min\left(609.65884,500\right)
$$

$$
U\approx 500\,\text{kg/h}
$$

### Unused flash vent

No additional heat credit is assigned to vented vapour.

$$
V=F-U
$$

$$
V\approx 609.65884-500
$$

$$
V\approx 109.65884\,\text{kg/h}
$$

### Returned liquid

Subtract every kilogram flashed, whether used or vented.

$$
R=M\cdot f-F
$$

$$
R\approx 5000\times 0.8-609.65884
$$

$$
R\approx 3390.3412\,\text{kg/h}
$$

### Original boiler production

The original plant discards all condensate and leaks 200 kg/h. The low-pressure user consumes steam directly.

$$
B_o=M+D+200
$$

$$
B_o\approx 5000+500+200
$$

$$
B_o\approx 5700\,\text{kg/h}
$$

### Revised boiler production

Recovered vapour displaces live steam. Both the remaining leak and unreplaced demand require boiler production.

$$
B_n=M+D-U+L
$$

$$
B_n\approx 5000+500-500+25
$$

$$
B_n\approx 5025\,\text{kg/h}
$$

### Revised makeup water

Exclude blowdown. Only liquid from the flash vessel returns to feedwater.

$$
W=B_n-R
$$

$$
W\approx 5025-3390.3412
$$

$$
W\approx 1634.6588\,\text{kg/h}
$$

### Original fuel input

Boiler steam enthalpy is 2,778 kJ/kg. Use liquid heat capacity 4.18 kJ/(kg K) and 3,600 seconds per hour.

$$
P_o=\frac{B_o\cdot \left(2778-4.18\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_o\approx \frac{5700\times \left(2778-4.18\times 15\right)}{3600\times 0.82}
$$

$$
P_o\approx 5242.9573\,\text{kW}
$$

### Revised fuel input

Close the enthalpy balance from two separate water inlets to the generated steam.

$$
P_n=\frac{B_n\cdot 2778-4.18\cdot \left(R\cdot T_r+W\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_n\approx \frac{5025\times 2778-4.18\times \left(3390.3412\times 90+1634.6588\times 15\right)}{3600\times 0.82}
$$

$$
P_n\approx 4262.0293\,\text{kW}
$$

### Fuel input avoided

Compare the original and revised fuel meters at unchanged process and low-pressure mass demands.

$$
S=P_o-P_n
$$

$$
S\approx 5242.9573-4262.0293
$$

$$
S\approx 980.928\,\text{kW}
$$

### Makeup water avoided

Original makeup equals original boiler production under this boundary.

$$
W_s=B_o-W
$$

$$
W_s\approx 5700-1634.6588
$$

$$
W_s\approx 4065.3412\,\text{kg/h}
$$

A flash yield of 609.66 kg/h leaves 109.66 kg/h unused. The combined fuel reduction reaches 980.93 kW. It includes leak repair and warm water return.

## A nearly idle steam consumer

The low-pressure process now needs only 50 kg/h during the same recovery operation.

- Condensate routed to flash vessel  $f=0.8$
- Low-pressure steam demand  $D=50\,\text{kg/h}$
- Residual live steam leak  $L=25\,\text{kg/h}$
- Liquid return temperature  $T_r=90\,\text{°C}$
- Makeup water temperature  $T_m=15\,\text{°C}$
- Boiler efficiency on LHV basis  $\eta_b=0.82$
- High-pressure process steam  $M=5000\,\text{kg/h}$

### Flash vapour mass fraction

Use rounded saturated-liquid enthalpies at 10 bar absolute and atmospheric pressure, and 2,257 kJ/kg latent heat at the receiver.

$$
x=\frac{763-419}{2257}
$$

$$
x\approx \frac{763-419}{2257}
$$

$$
x\approx 0.15241471
$$

### Flash steam generated

Only recovered process condensate reaches the pressure reduction. Trap leakage is lost separately.

$$
F=M\cdot f\cdot x
$$

$$
F\approx 5000\times 0.8\times 0.15241471
$$

$$
F\approx 609.65884\,\text{kg/h}
$$

### Flash steam used

The simultaneous low-pressure user caps recovered steam use. It can accept saturated or throttled steam on an equal mass basis.

$$
U=\min\left(F,D\right)
$$

$$
U\approx \min\left(609.65884,50\right)
$$

$$
U\approx 50\,\text{kg/h}
$$

### Unused flash vent

No additional heat credit is assigned to vented vapour.

$$
V=F-U
$$

$$
V\approx 609.65884-50
$$

$$
V\approx 559.65884\,\text{kg/h}
$$

### Returned liquid

Subtract every kilogram flashed, whether used or vented.

$$
R=M\cdot f-F
$$

$$
R\approx 5000\times 0.8-609.65884
$$

$$
R\approx 3390.3412\,\text{kg/h}
$$

### Original boiler production

The original plant discards all condensate and leaks 200 kg/h. The low-pressure user consumes steam directly.

$$
B_o=M+D+200
$$

$$
B_o\approx 5000+50+200
$$

$$
B_o\approx 5250\,\text{kg/h}
$$

### Revised boiler production

Recovered vapour displaces live steam. Both the remaining leak and unreplaced demand require boiler production.

$$
B_n=M+D-U+L
$$

$$
B_n\approx 5000+50-50+25
$$

$$
B_n\approx 5025\,\text{kg/h}
$$

### Revised makeup water

Exclude blowdown. Only liquid from the flash vessel returns to feedwater.

$$
W=B_n-R
$$

$$
W\approx 5025-3390.3412
$$

$$
W\approx 1634.6588\,\text{kg/h}
$$

### Original fuel input

Boiler steam enthalpy is 2,778 kJ/kg. Use liquid heat capacity 4.18 kJ/(kg K) and 3,600 seconds per hour.

$$
P_o=\frac{B_o\cdot \left(2778-4.18\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_o\approx \frac{5250\times \left(2778-4.18\times 15\right)}{3600\times 0.82}
$$

$$
P_o\approx 4829.0396\,\text{kW}
$$

### Revised fuel input

Close the enthalpy balance from two separate water inlets to the generated steam.

$$
P_n=\frac{B_n\cdot 2778-4.18\cdot \left(R\cdot T_r+W\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_n\approx \frac{5025\times 2778-4.18\times \left(3390.3412\times 90+1634.6588\times 15\right)}{3600\times 0.82}
$$

$$
P_n\approx 4262.0293\,\text{kW}
$$

### Fuel input avoided

Compare the original and revised fuel meters at unchanged process and low-pressure mass demands.

$$
S=P_o-P_n
$$

$$
S\approx 4829.0396-4262.0293
$$

$$
S\approx 567.01032\,\text{kW}
$$

### Makeup water avoided

Original makeup equals original boiler production under this boundary.

$$
W_s=B_o-W
$$

$$
W_s\approx 5250-1634.6588
$$

$$
W_s\approx 3615.3412\,\text{kg/h}
$$

Fuel savings drop to 567.01 kW despite the same liquid return. The pre-retrofit reference also changes with the demand. Only coincident steam use displaces boiler output.

## Plant Reality

### A flash plume persists after condensate recovery

A receiver vents visibly after a new return line is installed. The plant expected to use all flash steam in a low-pressure heater, yet that user is intermittent. The condensate meter is downstream of the receiver and measures liquid alone.

Throttling the hot condensate produces a vapour fraction fixed by enthalpy at the receiving pressure. Only vapour accepted by the coincident sink displaces live steam. Remaining liquid carries sensible heat back to the boiler. Lost vapour cannot also be credited as returned liquid.

Reconcile the field readings · Case B

### Flash steam generated

Only recovered process condensate reaches the pressure reduction. Trap leakage is lost separately.

$$
F=M\cdot f\cdot x
$$

$$
F\approx 5000\times 0.8\times 0.15241471
$$

$$
F\approx 609.65884\,\text{kg/h}
$$

### Flash steam used

The simultaneous low-pressure user caps recovered steam use. It can accept saturated or throttled steam on an equal mass basis.

$$
U=\min\left(F,D\right)
$$

$$
U\approx \min\left(609.65884,50\right)
$$

$$
U\approx 50\,\text{kg/h}
$$

### Unused flash vent

No additional heat credit is assigned to vented vapour.

$$
V=F-U
$$

$$
V\approx 609.65884-50
$$

$$
V\approx 559.65884\,\text{kg/h}
$$

### Returned liquid

Subtract every kilogram flashed, whether used or vented.

$$
R=M\cdot f-F
$$

$$
R\approx 5000\times 0.8-609.65884
$$

$$
R\approx 3390.3412\,\text{kg/h}
$$

### What to measure

Compare return pressure and temperature before the receiver, liquid flow downstream and low-pressure steam demand at matching times. Investigate failed traps separately. A live-steam leak can look like extra flash, and a visible plume alone cannot quantify either mass flow.

### Operating decision

Only 50 kg/h of roughly 610 kg/h of flash has a buyer in this case. Compare another compatible heat sink with the cost of a smaller recovery scope. Preserve the independent liquid credit, then reconcile total feedwater and makeup before estimating avoided fuel.

## Lab

Track liquid, flash vapour and makeup at their actual enthalpies without duplicating a credit.

Seek at least 700 kW of fuel input avoided with the actual flash demand.

Submit a water balance and fuel-saving estimate with a named heat sink.

## Check your reasoning

### How much vapour forms from 4,000 kg/h?

Condensate reaches the pressure reduction at only 650 kJ/kg.

The yield falls to $(650-419)/2257=0.10235$. Vapour production is about 409.4 kg/h. A 500 kg/h user now needs approximately 90.6 kg/h of live supply.

### What is the equivalent fuel reduction at 80% efficiency?

A return meter shows 3,000 kg/h at 80 °C. Makeup is 20 °C.

Sensible heat returned above makeup is $3000(4.18)(60)/3600=209$ kW. Avoided fuel input is $209/0.80=261.25$ kW. Add this once if the steam displacement calculation used cold makeup.

### Can a makeup reading of 1,600 kg/h close the system?

Boiler production is 5,100 kg/h, blowdown 150 kg/h and liquid return 3,300 kg/h.

Required makeup is $5100+150-3300=1950$ kg/h. The missing 350 kg/h implies inventory depletion, another inlet or meter error. Check tank level history before claiming savings.

### Does the 250 kg/h sink absorb all available flash steam?

Start from case A. Set Condensate routed to flash vessel = 0.35, Low-pressure steam demand = 250 kg/h. Seek at least 700 kW of fuel input avoided with the actual flash demand.

### Flash vapour mass fraction

Use rounded saturated-liquid enthalpies at 10 bar absolute and atmospheric pressure, and 2,257 kJ/kg latent heat at the receiver.

$$
x=\frac{763-419}{2257}
$$

$$
x\approx \frac{763-419}{2257}
$$

$$
x\approx 0.15241471
$$

### Flash steam generated

Only recovered process condensate reaches the pressure reduction. Trap leakage is lost separately.

$$
F=M\cdot f\cdot x
$$

$$
F\approx 5000\times 0.35\times 0.15241471
$$

$$
F\approx 266.72574\,\text{kg/h}
$$

### Flash steam used

The simultaneous low-pressure user caps recovered steam use. It can accept saturated or throttled steam on an equal mass basis.

$$
U=\min\left(F,D\right)
$$

$$
U\approx \min\left(266.72574,250\right)
$$

$$
U\approx 250\,\text{kg/h}
$$

### Returned liquid

Subtract every kilogram flashed, whether used or vented.

$$
R=M\cdot f-F
$$

$$
R\approx 5000\times 0.35-266.72574
$$

$$
R\approx 1483.2743\,\text{kg/h}
$$

### Original boiler production

The original plant discards all condensate and leaks 200 kg/h. The low-pressure user consumes steam directly.

$$
B_o=M+D+200
$$

$$
B_o\approx 5000+250+200
$$

$$
B_o\approx 5450\,\text{kg/h}
$$

### Revised boiler production

Recovered vapour displaces live steam. Both the remaining leak and unreplaced demand require boiler production.

$$
B_n=M+D-U+L
$$

$$
B_n\approx 5000+250-250+25
$$

$$
B_n\approx 5025\,\text{kg/h}
$$

### Revised makeup water

Exclude blowdown. Only liquid from the flash vessel returns to feedwater.

$$
W=B_n-R
$$

$$
W\approx 5025-1483.2743
$$

$$
W\approx 3541.7257\,\text{kg/h}
$$

### Original fuel input

Boiler steam enthalpy is 2,778 kJ/kg. Use liquid heat capacity 4.18 kJ/(kg K) and 3,600 seconds per hour.

$$
P_o=\frac{B_o\cdot \left(2778-4.18\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_o\approx \frac{5450\times \left(2778-4.18\times 15\right)}{3600\times 0.82}
$$

$$
P_o\approx 5013.003\,\text{kW}
$$

### Revised fuel input

Close the enthalpy balance from two separate water inlets to the generated steam.

$$
P_n=\frac{B_n\cdot 2778-4.18\cdot \left(R\cdot T_r+W\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_n\approx \frac{5025\times 2778-4.18\times \left(1483.2743\times 90+3541.7257\times 15\right)}{3600\times 0.82}
$$

$$
P_n\approx 4464.5583\,\text{kW}
$$

### Fuel input avoided

Compare the original and revised fuel meters at unchanged process and low-pressure mass demands.

$$
S=P_o-P_n
$$

$$
S\approx 5013.003-4464.5583
$$

$$
S\approx 548.44478\,\text{kW}
$$

Fuel input avoided = 548.445 kW. Revised fuel input = 4464.56 kW. The selected test fails. About 266.7 kg/h flashes but only 250 kg/h finds a user. More recovery needs a larger liquid-return benefit or another coincident sink to reach the target.

### Will a larger steam user overcome a low condensate collection fraction?

Start from case B. Set Condensate routed to flash vessel = 0.2, Low-pressure steam demand = 600 kg/h. Seek at least 700 kW of fuel input avoided with the actual flash demand.

### Flash vapour mass fraction

Use rounded saturated-liquid enthalpies at 10 bar absolute and atmospheric pressure, and 2,257 kJ/kg latent heat at the receiver.

$$
x=\frac{763-419}{2257}
$$

$$
x\approx \frac{763-419}{2257}
$$

$$
x\approx 0.15241471
$$

### Flash steam generated

Only recovered process condensate reaches the pressure reduction. Trap leakage is lost separately.

$$
F=M\cdot f\cdot x
$$

$$
F\approx 5000\times 0.2\times 0.15241471
$$

$$
F\approx 152.41471\,\text{kg/h}
$$

### Flash steam used

The simultaneous low-pressure user caps recovered steam use. It can accept saturated or throttled steam on an equal mass basis.

$$
U=\min\left(F,D\right)
$$

$$
U\approx \min\left(152.41471,600\right)
$$

$$
U\approx 152.41471\,\text{kg/h}
$$

### Returned liquid

Subtract every kilogram flashed, whether used or vented.

$$
R=M\cdot f-F
$$

$$
R\approx 5000\times 0.2-152.41471
$$

$$
R\approx 847.58529\,\text{kg/h}
$$

### Original boiler production

The original plant discards all condensate and leaks 200 kg/h. The low-pressure user consumes steam directly.

$$
B_o=M+D+200
$$

$$
B_o\approx 5000+600+200
$$

$$
B_o\approx 5800\,\text{kg/h}
$$

### Revised boiler production

Recovered vapour displaces live steam. Both the remaining leak and unreplaced demand require boiler production.

$$
B_n=M+D-U+L
$$

$$
B_n\approx 5000+600-152.41471+25
$$

$$
B_n\approx 5472.5853\,\text{kg/h}
$$

### Revised makeup water

Exclude blowdown. Only liquid from the flash vessel returns to feedwater.

$$
W=B_n-R
$$

$$
W\approx 5472.5853-847.58529
$$

$$
W\approx 4625\,\text{kg/h}
$$

### Original fuel input

Boiler steam enthalpy is 2,778 kJ/kg. Use liquid heat capacity 4.18 kJ/(kg K) and 3,600 seconds per hour.

$$
P_o=\frac{B_o\cdot \left(2778-4.18\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_o\approx \frac{5800\times \left(2778-4.18\times 15\right)}{3600\times 0.82}
$$

$$
P_o\approx 5334.939\,\text{kW}
$$

### Revised fuel input

Close the enthalpy balance from two separate water inlets to the generated steam.

$$
P_n=\frac{B_n\cdot 2778-4.18\cdot \left(R\cdot T_r+W\cdot T_m\right)}{3600\cdot \eta_b}
$$

$$
P_n\approx \frac{5472.5853\times 2778-4.18\times \left(847.58529\times 90+4625\times 15\right)}{3600\times 0.82}
$$

$$
P_n\approx 4943.7645\,\text{kW}
$$

### Fuel input avoided

Compare the original and revised fuel meters at unchanged process and low-pressure mass demands.

$$
S=P_o-P_n
$$

$$
S\approx 5334.939-4943.7645
$$

$$
S\approx 391.17451\,\text{kW}
$$

Fuel input avoided = 391.175 kW. Revised fuel input = 4943.76 kW. The selected test fails. Generation limits the credit to about 152.4 kg/h despite a 600 kg/h sink. Additional demand alone cannot raise savings. Investigate how much more clean condensate can be collected.

**Pitfall** · Count all flashed steam as displaced boiler production.

Cap the credit by simultaneous compatible demand. Account separately for vented vapour.

**Pitfall** · Return the full vessel inlet as liquid.

Deduct flash mass before calculating warm feedwater. Vapour used elsewhere cannot simultaneously return as liquid here.

**Pitfall** · Identify every downstream plume as a leaking trap.

Check thermodynamic flash yield and independent condition evidence before assigning live loss.

### Predict the map trial

Keep all case A settings except Condensate routed to flash vessel = 0.25 and Low-pressure steam demand = 125 kg/h. How will Fuel input avoided change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Condensate routed to flash vessel set to 0.1. Keep the other inputs fixed. Find Fuel input avoided (kW).

1.2 · Use case A with Condensate routed to flash vessel set to 0.3. Keep the other inputs fixed. Find Fuel input avoided (kW).

1.3 · Use case A with Condensate routed to flash vessel set to 0.5. Keep the other inputs fixed. Find Fuel input avoided (kW).

1.4 · Use case A with Condensate routed to flash vessel set to 0.75. Keep the other inputs fixed. Find Fuel input avoided (kW).

1.5 · Use case A with Condensate routed to flash vessel set to 1. Keep the other inputs fixed. Find Fuel input avoided (kW).

## Practice 2

2.1 · Use case B with Low-pressure steam demand set to 625 kg/h. Keep the other inputs fixed. Find Revised fuel input (kW).

2.2 · Use case B with Low-pressure steam demand set to 675 kg/h. Keep the other inputs fixed. Find Revised fuel input (kW).

2.3 · Use case B with Low-pressure steam demand set to 725 kg/h. Keep the other inputs fixed. Find Revised fuel input (kW).

2.4 · Use case B with Low-pressure steam demand set to 750 kg/h. Keep the other inputs fixed. Find Revised fuel input (kW).

2.5 · Use case B with Low-pressure steam demand set to 800 kg/h. Keep the other inputs fixed. Find Revised fuel input (kW).

## Knowledge check

1. Which quantity stays constant in the idealized pressure reduction?

- A. Pressure
- B. Temperature
- C. Specific enthalpy
- D. Liquid fraction

2. What caps the useful flash credit after vapour production exceeds local use?

- A. Annual boiler capacity
- B. Simultaneous compatible demand
- C. Boiler nameplate efficiency
- D. Makeup temperature

3. Which stream directly offsets liquid makeup in this model?

- A. Vented flash steam
- B. Process steam at the boiler outlet
- C. Escaped live steam
- D. Separated returned condensate

4. Which finding weakens a steam-saving claim?

- A. The water balance closes.
- B. Fuel and steam meters agree.
- C. Production remains on specification.
- D. Batch heating time increases materially.

5. Given Flash steam generated = 536.49977847 kg/h, Flash steam used = 450 kg/h, find Unused flash vent.

- A. 86.49978 kg/h
- B. -449 kg/h
- C. 986.4998 kg/h
- D. 535.4998 kg/h

6. Given High-pressure process steam = 4400 kg/h, Low-pressure steam demand = 350 kg/h, Flash steam used = 167.65618077 kg/h, Residual live steam leak = 200 kg/h, find Revised boiler production.

- A. 4782.344 kg/h
- B. 4382.344 kg/h
- C. 5117.656 kg/h
- D. 4082.344 kg/h

7. Given Revised boiler production = 3660.6180771 kg/h, Returned liquid = 2415.6180771 kg/h, Liquid return temperature = 65 °C, Revised makeup water = 1245 kg/h, Makeup water temperature = 5 °C, Boiler efficiency on LHV basis = 0.95, find Revised fuel input.

- A. 3172.965 kW
- B. 2973.449 kW
- C. 2773.934 kW
- D. -199.5154 kW

8. Given Original boiler production = 7750 kg/h, Revised makeup water = 6315 kg/h, find Makeup water avoided.

- A. -6314 kg/h
- B. 1435 kg/h
- C. 7749 kg/h
- D. 14065 kg/h

## Research extension

Construct hourly profiles of condensate generation and secondary steam use. Compare the integral of their pointwise minimum with a monthly average estimate. Repeat with a measured return temperature distribution and quantify the resulting change in annual fuel credit.

## References

- [US DOE · Steam system assessment](https://www.energy.gov/cmei/ito/steam-systems)
- [US DOE · Regenerating low-pressure steam from condensate](https://www.energy.gov/sites/default/files/2014/05/f16/steam12_lowpressure_steam.pdf)

# EEC10 · Process heating and dryer recovery

## When does fouling erase the benefit of heat recovery?

- Close a wet-basis mass balance at fixed product specification.
- Calculate heat recovery as fouling resistance accumulates.
- Calculate the energy saving net of fan input and the annual production left after cleaning stops.
- Choose a cleaning interval consistent with thermal and delivery constraints.

## Anchor the comparison to dry solids

A dryer can reduce fuel consumption quickly by admitting less feed or allowing more water to leave with the product. Neither change demonstrates an efficiency improvement for a specified production order. Define the saleable tonne first. In this exercise each tonne contains 900 kg of dry solids and 100 kg of water. Assume solids are conserved and that the only additional outlet for water is evaporation.

At 50% wet-basis feed moisture the dryer must receive 1,800 kg of feed to deliver one tonne. The incoming 900 kg of water splits into 100 kg retained and 800 kg evaporated. Wet-basis moisture divides water by total mass. Dry-basis moisture divides water by dry solids alone. A feed at 50% wet basis contains 1 kg of water per kilogram of dry matter. An unnoticed change of basis can dominate any projected savings.

![EEC10 · Process heating and dryer recovery](EEC10_equipment.svg)

Mass rates are hourly. Heat recovery averages 193.62 kW over 200 running hours in case A. Count both the fuel saved and the electrical penalty of maintaining flow.

## What the exhaust carries away

Heat supplied to the dryer warms solids and liquid, vaporizes water and raises the enthalpy of outgoing gas. Walls, leakage and equipment also absorb heat. A first screen can combine these contributions into a measured specific duty per kilogram evaporated. The laboratory assumes 3,000 kJ/kg for this aggregate. A change in throughput, feed temperature or drying regime can invalidate that coefficient.

The exhaust contains sensible heat and the latent enthalpy associated with its water vapour. A gas-to-gas exchanger operating above the dew point can preheat incoming air using the sensible portion. If a surface becomes cold enough for condensation, the heat release, mass balance and fouling behaviour change. Extrapolating the dry-gas model into that region can give incorrect performance and overlook condensate handling. Establish duct and wall temperatures along the exchanger before using the result.

![EEC10 · Process heating and dryer recovery](EEC10_detail.svg)

A saves more energy per tonne but cannot ship the order in the scheduled hours. The two examples also assume different fouling rates.

## Heat quantity and temperature must both match

The hot stream may carry abundant energy relative to ambient while offering very little temperature advantage over the proposed cold stream. For a sensible exchanger the upper heat-transfer bound uses the smaller heat-capacity rate and the inlet temperature difference. With two 4 kW/K streams separated by 75 K the bound is 300 kW. The exchanger approaches that limit according to its area, thermal resistance and flow arrangement.

Balanced counterflow gives a particularly tractable case. Both streams change temperature by the same amount, preserving a constant local temperature difference in an ideal uniform exchanger. At two clean transfer units the effectiveness is two thirds and duty is 200 kW. A required minimum approach, bypass leakage or unequal capacity rates modifies the practical limit. The burner can back off only to the extent that delivered preheat actually substitutes for burner duty.

![EEC10 · Process heating and dryer recovery](EEC10_study.svg)

Vary Running interval between cleans with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points.

## Deposits affect heat transfer and fan demand

An insulating deposit adds resistance between the gas and metal wall. If the added resistance reaches the original clean resistance, overall conductance halves. The resulting heat recovery generally falls by a different fraction because the terminal temperature differences also change. At two clean transfer units, doubling total resistance lowers effectiveness from two thirds to one half.

The same deposit can constrict passages and increase pressure drop. Maintaining air flow now requires additional shaft power. The teaching model fits the pressure penalty and thermal penalty to the same relative growth term so that both can be examined with one slider. This is a simplifying empirical choice. A thin insulating film might have little hydraulic effect, whereas blocked channels can strongly reduce flow with limited change in measured wall resistance. Obtain separate pressure and thermal records when fitting actual equipment.

![What changes between cleanings?](EEC10_principle.svg)

**Figure 4 · What changes between cleanings?** Net site energy saved per tonne falls by 90.17 kWh/t from A to B. The last column gives B minus A. Differences use unrounded values.

## A campaign average requires integration

The clean exchanger sets a favourable initial rate. The last hour before cleaning gives a less favourable rate. An arithmetic average of the two can be biased because heat duty changes nonlinearly as the resistance grows. Integrating recovery over the campaign assigns equal weight to each running hour. The fan pressure penalty in this laboratory grows linearly, so its endpoint mean is exact at constant flow.

A useful diagnostic combines inferred conductance with gas-side differential pressure over cumulative tonnes processed. If pressure rises but inferred conductance remains nearly constant, inspect the location of the pressure taps, filters and dampers before changing the exchanger cleaning plan. If both indicators change together and reset after cleaning, the fouling explanation gains support. Failure to recover the initial clean condition can indicate permanent deposits or a different flow distribution.

![How does cleaning affect net energy saved per tonne?](EEC10_decision.svg)

**Figure 5 · How does cleaning affect net energy saved per tonne?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Maintain at least 5,900 tonnes of accepted annual output before ranking cleaning options. Use the operating map to check the decision criteria.

![Operating map · Net site energy saved per tonne](EEC10_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Running interval between cleans and vertically for Fouling resistance growth relative to clean. Maintain at least 5,900 tonnes of accepted annual output before ranking cleaning options. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Closing the order can govern the optimum

Short campaigns keep surfaces cleaner but consume more time in cleaning. Long campaigns raise availability while reducing average recovered duty and increasing fan work. Each proposed interval therefore has an energy result and a separate production result. Under the representative cycle assumption a 200-hour operating interval followed by four hours off cannot deliver 5,900 tonnes in 6,000 scheduled hours.

The longer campaign also requires an end-of-run check. A fan sized for average pressure rise may reach its operating limit before scheduled cleaning. Falling flow can alter moisture removal and invalidate both the assumed product quality and the annual tonne count. For an investment decision, replay the calendar with actual maintenance dates, cleaning utilities, startup scrap and contractual delivery windows. Compare equal amounts of on-spec output and value electricity separately from fuel.

Dryer dust and deposits can be combustible. They can smoulder or ignite in a heat exchanger. The fire and dust-explosion assessment for the dryer sets the maximum interval between cleans. Energy savings and production targets must not override it. Before cleaning, isolate and lock out the dryer, burner and fans.

## Scope

Balanced sensible counterflow with fixed flow, constant inlet temperature difference, linear resistance growth and full restoration after cleaning. The model excludes condensation, bypass, cleaning energy and startup losses. Annual production is a long-run average.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $T$ | Running interval between cleans | h | interval |
| $a$ | Fouling resistance growth relative to clean | 1/h | growth |
| $N$ | Clean transfer units | 1 | ntu |
| $p_0$ | Clean added pressure drop | Pa | drop |
| $d$ | Cleaning outage per interval | h | shutdown |
| $w$ | Wet-feed water mass fraction | 1 | moisture |
| $\eta$ | Heater thermal efficiency | 1 | eff |
| $M_f$ | Wet feed for one tonne of product | kg | feed |
| $M_e$ | Water evaporated per tonne | kg | evap |
| $Q_d$ | Dryer thermal demand | kW | duty |
| $b$ | Relative added resistance at cleaning | 1 | foul |
| $\bar\varepsilon$ | Cycle mean effectiveness | 1 | avg |
| $Q_r$ | Average recovered heat | kW | heat |
| $P_f$ | Mean additional fan input | kW | fan |
| $M_y$ | Annual on-spec production | t | outputmass |
| $E_f$ | Revised fuel intensity | kWh/t | fuel |
| $S$ | Net site energy saved per tonne | kWh/t | saving |
| $S_y$ | Annual matched-output saving | MWh | annual |
| $G$ | Annual production margin | t | margin |

A one tonne per hour product basis makes a kW reduction numerically equal to kWh per tonne. Account for cleaning before scaling to a year.

$$
M_f=\frac{900}{1-w}
$$

One tonne of compliant product contains 900 kg dry matter and 100 kg water.

$$
M_e=M_f-1000
$$

Assume no solids losses or other liquid outlets.

$$
Q_d=\frac{M_e\cdot 3000}{3600}
$$

At one tonne of product per hour allocate 3,000 kJ per kg evaporated, including sensible loads and losses.

$$
b=a\cdot T
$$

The added thermal resistance grows linearly with running hours.

$$
\bar\varepsilon=\frac{N\cdot \ln\left(1+\frac{b}{1+N}\right)}{b}
$$

Integrate balanced counterflow effectiveness over a complete operating cycle.

$$
Q_r=4\cdot 75\cdot \bar\varepsilon
$$

Both gas streams have 4 kW/K capacity rate and a 75 K inlet difference.

$$
P_f=\frac{4\cdot p_0\cdot \left(1+\frac{b}{2}\right)}{1000\cdot 0.65}
$$

A separate empirical pressure law shares the relative growth. Use 4 m³/s gas flow, 65% total fan efficiency and watts to kW.

$$
M_y=\frac{6000\cdot T}{T+d}
$$

Allow 6,000 calendar hours and average over repeated cycles at 1 t/h while running.

$$
E_f=\frac{Q_d-Q_r}{\eta}
$$

Divide the hourly fuel input in kWh/h by the fixed production rate of 1 t/h. The numerical value stays the same in kWh/t. No extra cleaning heat is assumed.

$$
S=\frac{Q_d}{\eta}-E_f-P_f
$$

Divide both the original fuel power and the extra fan power by 1 t/h before subtracting intensities. Fuel and electricity carry equal site-energy weights here.

$$
S_y=\frac{S\cdot M_y}{1000}
$$

Compare each schedule with an unmodified dryer delivering its own production tonnage.

$$
G=M_y-5900
$$

The annual order requires 5,900 t. An energy saving with insufficient output is inadmissible.

## Derivation

### Conserve dry matter

For product mass $M_p$ and water fractions $w_p,w_f$, dry solids equal $M_p(1-w_p)=M_f(1-w_f)$. Solve for $M_f$ and subtract $M_p$ to obtain evaporation. The heat rate follows from the specific duty and the production rate.

### Derive balanced effectiveness

Equal capacity rates $C$ give a local temperature difference $\Delta T_i-\dot Q/C$. Substitute into $\dot Q=UA(\Delta T_i-\dot Q/C)$. With $N=UA/C$, rearrange to $\varepsilon=\dot Q/(C\Delta T_i)=N/(1+N)$.

### Average the dirty exchanger

If total resistance grows as $R_0(1+at)$, transfer units fall to $N/(1+at)$. Thus $\varepsilon(t)=N/(1+N+at)$. Integrating from zero to $T$ and dividing by $T$ yields $\bar\varepsilon=N\ln[1+aT/(1+N)]/(aT)$.

## Go deeper

### Approach the clean limit

Write $z=aT/(1+N)$. Since $\ln(1+z)/z$ approaches $1-z/2$ for small positive $z$, the leading fractional penalty is $aT/[2(1+N)]$. For case A the approximation predicts 0.6444 versus an integrated 0.6454.

### Derive the minimum campaign

To meet annual production $M$ at rate $m$ over calendar hours $H$, require $HmT/(T+d)\ge M$. This gives $T\ge Md/(Hm-M)$ when capacity exceeds demand. At four hours of cleaning the minimum average interval is 236 running hours.

### Screen the dirty endpoint

Use $\Delta p(T)=p_0(1+aT)$. At case B settings the added pressure drop reaches 3,000 Pa while its average is 1,800 Pa. If only 2,400 Pa is available, $T$ cannot exceed 750 h under this fitted law. Check the revised production and savings together.

## Frequent cleaning

A balanced gas exchanger cleans for four hours after each 200 hours of dryer operation. Relative resistance grows by 0.001 per hour.

- Running interval between cleans  $T=200\,\text{h}$
- Fouling resistance growth relative to clean  $a=0.001\,\text{1/h}$
- Clean transfer units  $N=2$
- Clean added pressure drop  $p_0=600\,\text{Pa}$
- Cleaning outage per interval  $d=4\,\text{h}$
- Wet-feed water mass fraction  $w=0.5$
- Heater thermal efficiency  $\eta=0.8$

### Wet feed for one tonne of product

One tonne of compliant product contains 900 kg dry matter and 100 kg water.

$$
M_f=\frac{900}{1-w}
$$

$$
M_f\approx \frac{900}{1-0.5}
$$

$$
M_f\approx 1800\,\text{kg}
$$

### Water evaporated per tonne

Assume no solids losses or other liquid outlets.

$$
M_e=M_f-1000
$$

$$
M_e\approx 1800-1000
$$

$$
M_e\approx 800\,\text{kg}
$$

### Dryer thermal demand

At one tonne of product per hour allocate 3,000 kJ per kg evaporated, including sensible loads and losses.

$$
Q_d=\frac{M_e\cdot 3000}{3600}
$$

$$
Q_d\approx \frac{800\times 3000}{3600}
$$

$$
Q_d\approx 666.66667\,\text{kW}
$$

### Relative added resistance at cleaning

The added thermal resistance grows linearly with running hours.

$$
b=a\cdot T
$$

$$
b\approx 0.001\times 200
$$

$$
b\approx 0.2
$$

### Cycle mean effectiveness

Integrate balanced counterflow effectiveness over a complete operating cycle.

$$
\bar\varepsilon=\frac{N\cdot \ln\left(1+\frac{b}{1+N}\right)}{b}
$$

$$
\bar\varepsilon\approx \frac{2\times \ln\left(1+\frac{0.2}{1+2}\right)}{0.2}
$$

$$
\bar\varepsilon\approx 0.64538521
$$

### Average recovered heat

Both gas streams have 4 kW/K capacity rate and a 75 K inlet difference.

$$
Q_r=4\cdot 75\cdot \bar\varepsilon
$$

$$
Q_r\approx 4\times 75\times 0.64538521
$$

$$
Q_r\approx 193.61556\,\text{kW}
$$

### Mean additional fan input

A separate empirical pressure law shares the relative growth. Use 4 m³/s gas flow, 65% total fan efficiency and watts to kW.

$$
P_f=\frac{4\cdot p_0\cdot \left(1+\frac{b}{2}\right)}{1000\cdot 0.65}
$$

$$
P_f\approx \frac{4\times 600\times \left(1+\frac{0.2}{2}\right)}{1000\times 0.65}
$$

$$
P_f\approx 4.0615385\,\text{kW}
$$

### Annual on-spec production

Allow 6,000 calendar hours and average over repeated cycles at 1 t/h while running.

$$
M_y=\frac{6000\cdot T}{T+d}
$$

$$
M_y\approx \frac{6000\times 200}{200+4}
$$

$$
M_y\approx 5882.3529\,\text{t}
$$

### Revised fuel intensity

Divide the hourly fuel input in kWh/h by the fixed production rate of 1 t/h. The numerical value stays the same in kWh/t. No extra cleaning heat is assumed.

$$
E_f=\frac{Q_d-Q_r}{\eta}
$$

$$
E_f\approx \frac{666.66667-193.61556}{0.8}
$$

$$
E_f\approx 591.31388\,\text{kWh/t}
$$

### Net site energy saved per tonne

Divide both the original fuel power and the extra fan power by 1 t/h before subtracting intensities. Fuel and electricity carry equal site-energy weights here.

$$
S=\frac{Q_d}{\eta}-E_f-P_f
$$

$$
S\approx \frac{666.66667}{0.8}-591.31388-4.0615385
$$

$$
S\approx 237.95792\,\text{kWh/t}
$$

### Annual matched-output saving

Compare each schedule with an unmodified dryer delivering its own production tonnage.

$$
S_y=\frac{S\cdot M_y}{1000}
$$

$$
S_y\approx \frac{237.95792\times 5882.3529}{1000}
$$

$$
S_y\approx 1399.7524\,\text{MWh}
$$

### Annual production margin

The annual order requires 5,900 t. An energy saving with insufficient output is inadmissible.

$$
G=M_y-5900
$$

$$
G\approx 5882.3529-5900
$$

$$
G\approx -17.647059\,\text{t}
$$

The retrofit saves 237.96 kWh per tonne. It supplies only 5,882 t in the available year, missing the order by almost 18 t. Reject this schedule unless additional production time is secured.

## A dirtier stream and longer campaigns

Increase the deposition rate fourfold and clean every 1,000 running hours. Hold water removal and final moisture fixed.

- Running interval between cleans  $T=1000\,\text{h}$
- Fouling resistance growth relative to clean  $a=0.004\,\text{1/h}$
- Clean transfer units  $N=2$
- Clean added pressure drop  $p_0=600\,\text{Pa}$
- Cleaning outage per interval  $d=4\,\text{h}$
- Wet-feed water mass fraction  $w=0.5$
- Heater thermal efficiency  $\eta=0.8$

### Wet feed for one tonne of product

One tonne of compliant product contains 900 kg dry matter and 100 kg water.

$$
M_f=\frac{900}{1-w}
$$

$$
M_f\approx \frac{900}{1-0.5}
$$

$$
M_f\approx 1800\,\text{kg}
$$

### Water evaporated per tonne

Assume no solids losses or other liquid outlets.

$$
M_e=M_f-1000
$$

$$
M_e\approx 1800-1000
$$

$$
M_e\approx 800\,\text{kg}
$$

### Dryer thermal demand

At one tonne of product per hour allocate 3,000 kJ per kg evaporated, including sensible loads and losses.

$$
Q_d=\frac{M_e\cdot 3000}{3600}
$$

$$
Q_d\approx \frac{800\times 3000}{3600}
$$

$$
Q_d\approx 666.66667\,\text{kW}
$$

### Relative added resistance at cleaning

The added thermal resistance grows linearly with running hours.

$$
b=a\cdot T
$$

$$
b\approx 0.004\times 1000
$$

$$
b\approx 4
$$

### Cycle mean effectiveness

Integrate balanced counterflow effectiveness over a complete operating cycle.

$$
\bar\varepsilon=\frac{N\cdot \ln\left(1+\frac{b}{1+N}\right)}{b}
$$

$$
\bar\varepsilon\approx \frac{2\times \ln\left(1+\frac{4}{1+2}\right)}{4}
$$

$$
\bar\varepsilon\approx 0.42364893
$$

### Average recovered heat

Both gas streams have 4 kW/K capacity rate and a 75 K inlet difference.

$$
Q_r=4\cdot 75\cdot \bar\varepsilon
$$

$$
Q_r\approx 4\times 75\times 0.42364893
$$

$$
Q_r\approx 127.09468\,\text{kW}
$$

### Mean additional fan input

A separate empirical pressure law shares the relative growth. Use 4 m³/s gas flow, 65% total fan efficiency and watts to kW.

$$
P_f=\frac{4\cdot p_0\cdot \left(1+\frac{b}{2}\right)}{1000\cdot 0.65}
$$

$$
P_f\approx \frac{4\times 600\times \left(1+\frac{4}{2}\right)}{1000\times 0.65}
$$

$$
P_f\approx 11.076923\,\text{kW}
$$

### Annual on-spec production

Allow 6,000 calendar hours and average over repeated cycles at 1 t/h while running.

$$
M_y=\frac{6000\cdot T}{T+d}
$$

$$
M_y\approx \frac{6000\times 1000}{1000+4}
$$

$$
M_y\approx 5976.0956\,\text{t}
$$

### Revised fuel intensity

Divide the hourly fuel input in kWh/h by the fixed production rate of 1 t/h. The numerical value stays the same in kWh/t. No extra cleaning heat is assumed.

$$
E_f=\frac{Q_d-Q_r}{\eta}
$$

$$
E_f\approx \frac{666.66667-127.09468}{0.8}
$$

$$
E_f\approx 674.46498\,\text{kWh/t}
$$

### Net site energy saved per tonne

Divide both the original fuel power and the extra fan power by 1 t/h before subtracting intensities. Fuel and electricity carry equal site-energy weights here.

$$
S=\frac{Q_d}{\eta}-E_f-P_f
$$

$$
S\approx \frac{666.66667}{0.8}-674.46498-11.076923
$$

$$
S\approx 147.79143\,\text{kWh/t}
$$

### Annual matched-output saving

Compare each schedule with an unmodified dryer delivering its own production tonnage.

$$
S_y=\frac{S\cdot M_y}{1000}
$$

$$
S_y\approx \frac{147.79143\times 5976.0956}{1000}
$$

$$
S_y\approx 883.21569\,\text{MWh}
$$

### Annual production margin

The annual order requires 5,900 t. An energy saving with insufficient output is inadmissible.

$$
G=M_y-5900
$$

$$
G\approx 5976.0956-5900
$$

$$
G\approx 76.095618\,\text{t}
$$

Production rises to 5,976 t while net savings fall to 147.79 kWh/t. The order is met on average. Review pressure capability at the dirty end and compare alternative schedules at the same deposition rate.

## Plant Reality

### The cleaner exchanger misses the production order

A dryer runs close to its annual order of 5,900 tonnes. Frequent cleaning preserves high heat recovery. A longer campaign keeps the belt moving but raises fan power and reduces recovered heat. Management needs a schedule that satisfies the order before comparing fuel bills.

Resistance grows throughout a campaign. Averaging the instantaneous effectiveness captures the nonlinear loss of conductance, while an average pressure-drop model estimates the air-side penalty. Each cleaning also consumes part of the 6,000 available hours. The opportunity cost of lost tonnes is separate from purchased energy.

Reconcile the field readings · Case B

### Cycle mean effectiveness

Integrate balanced counterflow effectiveness over a complete operating cycle.

$$
\bar\varepsilon=\frac{N\cdot \ln\left(1+\frac{b}{1+N}\right)}{b}
$$

$$
\bar\varepsilon\approx \frac{2\times \ln\left(1+\frac{4}{1+2}\right)}{4}
$$

$$
\bar\varepsilon\approx 0.42364893
$$

### Mean additional fan input

A separate empirical pressure law shares the relative growth. Use 4 m³/s gas flow, 65% total fan efficiency and watts to kW.

$$
P_f=\frac{4\cdot p_0\cdot \left(1+\frac{b}{2}\right)}{1000\cdot 0.65}
$$

$$
P_f\approx \frac{4\times 600\times \left(1+\frac{4}{2}\right)}{1000\times 0.65}
$$

$$
P_f\approx 11.076923\,\text{kW}
$$

### Annual on-spec production

Allow 6,000 calendar hours and average over repeated cycles at 1 t/h while running.

$$
M_y=\frac{6000\cdot T}{T+d}
$$

$$
M_y\approx \frac{6000\times 1000}{1000+4}
$$

$$
M_y\approx 5976.0956\,\text{t}
$$

### Annual production margin

The annual order requires 5,900 t. An energy saving with insufficient output is inadmissible.

$$
G=M_y-5900
$$

$$
G\approx 5976.0956-5900
$$

$$
G\approx 76.095618\,\text{t}
$$

### What to measure

Measure dry solids, product moisture, exhaust flow, temperatures across the core and fan input. Compare equivalent production runs immediately before and after cleaning. A lower fuel reading accompanied by wetter product indicates a change in service. Check sensor drift if the heat balances on the two sides disagree.

### Operating decision

The long campaign clears the order by about 76 tonnes. The shorter schedule produces only 5,882 tonnes. Search intermediate intervals for a better feasible compromise, within the maximum interval set by the fire and dust-explosion assessment, and reserve time for unplanned stoppages. Include labour and lost production in the investment decision.

## Lab

Hold product quality constant while comparing recovered heat, air-side penalties and uptime.

Maintain at least 5,900 tonnes of accepted annual output before ranking cleaning options.

Identify a cleaning criterion and compare annual savings on an equal production basis.

## Check your reasoning

### How much more evaporation is required per tonne?

Feed moisture increases to 55% while final water content stays at 10%.

Feed rises to $900/0.45=2000$ kg. Evaporation reaches 1,000 kg, up 200 kg. At 3,000 kJ/kg the additional useful duty is 600 MJ per tonne.

### What change should appear at the two energy meters?

An exchanger recovers 150 kW and adds 10 kW fan input. Heater efficiency is 75%.

Fuel demand falls by $150/0.75=200$ kW. Electricity increases by 10 kW. Net purchased site power falls by 190 kW. Apply separate prices before claiming cost savings.

### Can the order be met in 6,000 calendar hours?

A six-hour clean follows every 300 running hours at 1 t/h.

Average production is $6000(300)/306=5882.35$ t. The gap is 17.65 t. An interval of at least $5900(6)/100=354$ h is required on the same average basis.

### Does a 425-hour campaign leave enough annual production margin?

Start from case A. Set Running interval between cleans = 425 h, Fouling resistance growth relative to clean = 0.0017 1/h. Maintain at least 5,900 tonnes of accepted annual output before ranking cleaning options.

### Wet feed for one tonne of product

One tonne of compliant product contains 900 kg dry matter and 100 kg water.

$$
M_f=\frac{900}{1-w}
$$

$$
M_f\approx \frac{900}{1-0.5}
$$

$$
M_f\approx 1800\,\text{kg}
$$

### Water evaporated per tonne

Assume no solids losses or other liquid outlets.

$$
M_e=M_f-1000
$$

$$
M_e\approx 1800-1000
$$

$$
M_e\approx 800\,\text{kg}
$$

### Dryer thermal demand

At one tonne of product per hour allocate 3,000 kJ per kg evaporated, including sensible loads and losses.

$$
Q_d=\frac{M_e\cdot 3000}{3600}
$$

$$
Q_d\approx \frac{800\times 3000}{3600}
$$

$$
Q_d\approx 666.66667\,\text{kW}
$$

### Relative added resistance at cleaning

The added thermal resistance grows linearly with running hours.

$$
b=a\cdot T
$$

$$
b\approx 0.0017\times 425
$$

$$
b\approx 0.7225
$$

### Cycle mean effectiveness

Integrate balanced counterflow effectiveness over a complete operating cycle.

$$
\bar\varepsilon=\frac{N\cdot \ln\left(1+\frac{b}{1+N}\right)}{b}
$$

$$
\bar\varepsilon\approx \frac{2\times \ln\left(1+\frac{0.7225}{1+2}\right)}{0.7225}
$$

$$
\bar\varepsilon\approx 0.59732373
$$

### Average recovered heat

Both gas streams have 4 kW/K capacity rate and a 75 K inlet difference.

$$
Q_r=4\cdot 75\cdot \bar\varepsilon
$$

$$
Q_r\approx 4\times 75\times 0.59732373
$$

$$
Q_r\approx 179.19712\,\text{kW}
$$

### Mean additional fan input

A separate empirical pressure law shares the relative growth. Use 4 m³/s gas flow, 65% total fan efficiency and watts to kW.

$$
P_f=\frac{4\cdot p_0\cdot \left(1+\frac{b}{2}\right)}{1000\cdot 0.65}
$$

$$
P_f\approx \frac{4\times 600\times \left(1+\frac{0.7225}{2}\right)}{1000\times 0.65}
$$

$$
P_f\approx 5.0261538\,\text{kW}
$$

### Annual on-spec production

Allow 6,000 calendar hours and average over repeated cycles at 1 t/h while running.

$$
M_y=\frac{6000\cdot T}{T+d}
$$

$$
M_y\approx \frac{6000\times 425}{425+4}
$$

$$
M_y\approx 5944.0559\,\text{t}
$$

### Revised fuel intensity

Divide the hourly fuel input in kWh/h by the fixed production rate of 1 t/h. The numerical value stays the same in kWh/t. No extra cleaning heat is assumed.

$$
E_f=\frac{Q_d-Q_r}{\eta}
$$

$$
E_f\approx \frac{666.66667-179.19712}{0.8}
$$

$$
E_f\approx 609.33694\,\text{kWh/t}
$$

### Net site energy saved per tonne

Divide both the original fuel power and the extra fan power by 1 t/h before subtracting intensities. Fuel and electricity carry equal site-energy weights here.

$$
S=\frac{Q_d}{\eta}-E_f-P_f
$$

$$
S\approx \frac{666.66667}{0.8}-609.33694-5.0261538
$$

$$
S\approx 218.97024\,\text{kWh/t}
$$

### Annual matched-output saving

Compare each schedule with an unmodified dryer delivering its own production tonnage.

$$
S_y=\frac{S\cdot M_y}{1000}
$$

$$
S_y\approx \frac{218.97024\times 5944.0559}{1000}
$$

$$
S_y\approx 1301.5714\,\text{MWh}
$$

### Annual production margin

The annual order requires 5,900 t. An energy saving with insufficient output is inadmissible.

$$
G=M_y-5900
$$

$$
G\approx 5944.0559-5900
$$

$$
G\approx 44.055944\,\text{t}
$$

Net site energy saved per tonne = 218.97 kWh/t. Annual matched-output saving = 1301.57 MWh. The selected test passes. The average schedule has about 44 t of production margin. Confirm that the campaign fits the actual maintenance calendar and that all output meets the moisture target.

### Can a longer dirty campaign satisfy the order without overlooking fan pressure?

Start from case B. Set Running interval between cleans = 925 h, Fouling resistance growth relative to clean = 0.0039 1/h. Maintain at least 5,900 tonnes of accepted annual output before ranking cleaning options.

### Wet feed for one tonne of product

One tonne of compliant product contains 900 kg dry matter and 100 kg water.

$$
M_f=\frac{900}{1-w}
$$

$$
M_f\approx \frac{900}{1-0.5}
$$

$$
M_f\approx 1800\,\text{kg}
$$

### Water evaporated per tonne

Assume no solids losses or other liquid outlets.

$$
M_e=M_f-1000
$$

$$
M_e\approx 1800-1000
$$

$$
M_e\approx 800\,\text{kg}
$$

### Dryer thermal demand

At one tonne of product per hour allocate 3,000 kJ per kg evaporated, including sensible loads and losses.

$$
Q_d=\frac{M_e\cdot 3000}{3600}
$$

$$
Q_d\approx \frac{800\times 3000}{3600}
$$

$$
Q_d\approx 666.66667\,\text{kW}
$$

### Relative added resistance at cleaning

The added thermal resistance grows linearly with running hours.

$$
b=a\cdot T
$$

$$
b\approx 0.0039\times 925
$$

$$
b\approx 3.6075
$$

### Cycle mean effectiveness

Integrate balanced counterflow effectiveness over a complete operating cycle.

$$
\bar\varepsilon=\frac{N\cdot \ln\left(1+\frac{b}{1+N}\right)}{b}
$$

$$
\bar\varepsilon\approx \frac{2\times \ln\left(1+\frac{3.6075}{1+2}\right)}{3.6075}
$$

$$
\bar\varepsilon\approx 0.43775084
$$

### Average recovered heat

Both gas streams have 4 kW/K capacity rate and a 75 K inlet difference.

$$
Q_r=4\cdot 75\cdot \bar\varepsilon
$$

$$
Q_r\approx 4\times 75\times 0.43775084
$$

$$
Q_r\approx 131.32525\,\text{kW}
$$

### Mean additional fan input

A separate empirical pressure law shares the relative growth. Use 4 m³/s gas flow, 65% total fan efficiency and watts to kW.

$$
P_f=\frac{4\cdot p_0\cdot \left(1+\frac{b}{2}\right)}{1000\cdot 0.65}
$$

$$
P_f\approx \frac{4\times 600\times \left(1+\frac{3.6075}{2}\right)}{1000\times 0.65}
$$

$$
P_f\approx 10.352308\,\text{kW}
$$

### Annual on-spec production

Allow 6,000 calendar hours and average over repeated cycles at 1 t/h while running.

$$
M_y=\frac{6000\cdot T}{T+d}
$$

$$
M_y\approx \frac{6000\times 925}{925+4}
$$

$$
M_y\approx 5974.1658\,\text{t}
$$

### Revised fuel intensity

Divide the hourly fuel input in kWh/h by the fixed production rate of 1 t/h. The numerical value stays the same in kWh/t. No extra cleaning heat is assumed.

$$
E_f=\frac{Q_d-Q_r}{\eta}
$$

$$
E_f\approx \frac{666.66667-131.32525}{0.8}
$$

$$
E_f\approx 669.17677\,\text{kWh/t}
$$

### Net site energy saved per tonne

Divide both the original fuel power and the extra fan power by 1 t/h before subtracting intensities. Fuel and electricity carry equal site-energy weights here.

$$
S=\frac{Q_d}{\eta}-E_f-P_f
$$

$$
S\approx \frac{666.66667}{0.8}-669.17677-10.352308
$$

$$
S\approx 153.80426\,\text{kWh/t}
$$

### Annual matched-output saving

Compare each schedule with an unmodified dryer delivering its own production tonnage.

$$
S_y=\frac{S\cdot M_y}{1000}
$$

$$
S_y\approx \frac{153.80426\times 5974.1658}{1000}
$$

$$
S_y\approx 918.85213\,\text{MWh}
$$

### Annual production margin

The annual order requires 5,900 t. An energy saving with insufficient output is inadmissible.

$$
G=M_y-5900
$$

$$
G\approx 5974.1658-5900
$$

$$
G\approx 74.16577\,\text{t}
$$

Net site energy saved per tonne = 153.804 kWh/t. Annual matched-output saving = 918.852 MWh. The selected test passes. The schedule delivers about 74 t above the order. Its dirty-end pressure drop reaches about 2,765 Pa. Check fan capability before relying on the assumed air rate.

**Pitfall** · Treat wet-feed tonnes as saleable product.

Close the dry-solids balance at the specified final moisture before comparing specific consumption.

**Pitfall** · Credit the clean duty throughout the year.

Integrate changing effectiveness over operating hours and include fan pressure penalties.

**Pitfall** · Count cleaning downtime as energy conservation.

A stopped dryer consumes less energy while delivering less product. Check the order independently.

### Predict the map trial

Keep all case A settings except Running interval between cleans = 1025 h and Fouling resistance growth relative to clean = 0.0042 1/h. How will Net site energy saved per tonne change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Running interval between cleans set to 50 h. Keep the other inputs fixed. Find Net site energy saved per tonne (kWh/t).

1.2 · Use case A with Running interval between cleans set to 350 h. Keep the other inputs fixed. Find Net site energy saved per tonne (kWh/t).

1.3 · Use case A with Running interval between cleans set to 625 h. Keep the other inputs fixed. Find Net site energy saved per tonne (kWh/t).

1.4 · Use case A with Running interval between cleans set to 925 h. Keep the other inputs fixed. Find Net site energy saved per tonne (kWh/t).

1.5 · Use case A with Running interval between cleans set to 1200 h. Keep the other inputs fixed. Find Net site energy saved per tonne (kWh/t).

## Practice 2

2.1 · Use case B with Fouling resistance growth relative to clean set to 0.0001 1/h. Keep the other inputs fixed. Find Annual matched-output saving (MWh).

2.2 · Use case B with Fouling resistance growth relative to clean set to 0.0013 1/h. Keep the other inputs fixed. Find Annual matched-output saving (MWh).

2.3 · Use case B with Fouling resistance growth relative to clean set to 0.0025 1/h. Keep the other inputs fixed. Find Annual matched-output saving (MWh).

2.4 · Use case B with Fouling resistance growth relative to clean set to 0.0037 1/h. Keep the other inputs fixed. Find Annual matched-output saving (MWh).

2.5 · Use case B with Fouling resistance growth relative to clean set to 0.005 1/h. Keep the other inputs fixed. Find Annual matched-output saving (MWh).

## Knowledge check

1. Which quantity remains conserved in this dryer model?

- A. Wet feed mass
- B. Gas temperature
- C. Moisture fraction
- D. Dry solids mass

2. What happens to transfer units when total resistance doubles at fixed capacity rate?

- A. They double.
- B. They halve.
- C. They stay constant.
- D. They become zero.

3. Why check pressure drop at the dirty endpoint?

- A. Production always increases with pressure.
- B. Average fan demand can conceal insufficient final pressure capability.
- C. Pressure is lowest at that instant.
- D. All heat transfer stops by definition.

4. What condition invalidates the sensible gas model?

- A. Balanced heat-capacity rates
- B. Stable gas flow
- C. Condensation within the exchanger
- D. A positive approach temperature

5. Given Water evaporated per tonne = 406.25 kg, find Dryer thermal demand.

- A. 195.4571 kW
- B. 586.3714 kW
- C. 307.7652 kW
- D. 338.5417 kW

6. Given Clean added pressure drop = 1250 Pa, Relative added resistance at cleaning = 0.9, find Mean additional fan input.

- A. 11.15385 kW
- B. 4.230769 kW
- C. 21.53846 kW
- D. 5.30504 kW

7. Given Dryer thermal demand = 437.85310734 kW, Heater thermal efficiency = 0.93, Revised fuel intensity = 290.44051696 kWh/t, Mean additional fan input = 7.8153846154 kW, find Net site energy saved per tonne.

- A. 172.5539 kWh/t
- B. 108.9475 kWh/t
- C. 188.1847 kWh/t
- D. 753.4349 kWh/t

8. Given Annual on-spec production = 5960.2649007 t, find Annual production margin.

- A. 104.3819 t
- B. 34.79396 t
- C. 60.2649 t
- D. 54.78627 t

## Research extension

Fit separate conductance and pressure curves from two cleaning campaigns. Predict a third campaign, enforce a fan pressure limit and compare the lowest feasible energy cost interval with the interval maximizing annual output.

## References

- [US DOE · Industrial process heating](https://www.energy.gov/cmei/ito/process-heating-systems)
- [US DOE · Waste heat recovery basics](https://www.energy.gov/cmei/ito/waste-heat-recovery-basics)

# EEC11 · Envelopes and heating loads

## Which path dominates the winter heating load?

- Build a heat loss coefficient from surface, junction and infiltration paths.
- Separate insulation performance from changes in use and air leakage.
- Calculate peak heating, a two-bin seasonal estimate and the time to reach setback.
- Identify the weather data and fixed conditions needed to compare a retrofit in another climate.

## Follow heat from the occupant to the outdoors

Stand beside a large cold window on a winter morning. The thermostat in the corridor may read 21 °C while someone sitting at the window experiences a much lower mean radiant temperature. A control system can compensate by raising air temperature throughout the building. A better window can reduce transmission and allow that compensation to be withdrawn. These two contributions must be separated when comparing performance. First define the service to be preserved, including the occupied hours, the occupied portion of each room and the thermal conditions there.

For this investigation, draw the boundary around the conditioned space and count the heat released by the heating terminals inside it. Fuel consumption depends on what produces and distributes that heat. A gas boiler room meter includes distribution losses and often domestic hot water. Subtracting two years of gas bills and calling the result a change in envelope performance quietly assigns every change in those other loads to the walls.

![EEC11 · Envelopes and heating loads](EEC11_equipment.svg)

Case A. The wall, bridge and other fabric lose 13.356 kW. Infiltration adds 3.618 kW. The blue arrow follows cold air entering the room.

## Identify series layers and parallel escape paths

Heat crossing a uniform insulated panel encounters the indoor film, each material layer and the outdoor film in succession. The same steady heat flux passes through each. The temperature differences add, so the resistances add. In contrast, a steel stud and the insulation between studs see approximately the same overall temperature difference. Their heat rates add. A small area of highly conductive material can account for a large share of wall loss.

A slab edge or window junction bends heat flow in two dimensions. A linear transmittance assigns an extra heat rate per metre of junction per kelvin beyond the surfaces already counted. Match the detail drawing and the reference dimensions used to obtain that coefficient. If a supplier has already included the junction in an effective assembly value, adding it again exaggerates savings from treating it. At the proposed office wall value, the 120 m of junctions alone conduct 36 W/K against 60 W/K through the wall area.

A wall retrofit can also change surface temperatures. For one square metre of a uniform panel exposed to a 36 K difference, reducing transmittance from 0.45 to 0.20 W per square metre per kelvin reduces heat flux from 16.2 to 7.2 W per square metre. With an illustrative indoor film resistance of 0.12 square metre kelvin per watt, the room-side surface becomes about 1.08 K warmer at unchanged room temperature. An untreated slab edge may still be the coldest point.

![EEC11 · Envelopes and heating loads](EEC11_detail.svg)

Seal and test the leakage path separately. An improved wall rating alone cannot predict the infiltration rate.

## Convert air replacement into a thermal load

Cold air entering through joints and doors has to be brought to room temperature. At steady pressure, a comparable mass leaves carrying room enthalpy. Multiplying the volume of the zone by operating air changes per hour estimates the incoming volume per hour. Convert to mass per second before applying the specific heat in joules per kilogram per kelvin. On this basis every additional 0.1 air change per hour adds 40.2 W/K, or 1.45 kW on a 36 K design difference.

Door cycles, stack pressure, wind and exhaust equipment make this rate time dependent. A blower-door value measured at a controlled test pressure needs a pressure and exposure model to predict natural operation. A measured outdoor intake may already include makeup for exhaust. Map the actual air paths before combining estimates. In an industrial office attached to a negative-pressure process hall, air may leave through an internal door and be replaced at an external entrance far from the thermostat.

![EEC11 · Envelopes and heating loads](EEC11_study.svg)

Vary Area-weighted wall transmittance with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Separate design duty from the heating season

A heating appliance must deliver sufficient power during severe conditions even when the occupants, lighting and solar gains have yet to arrive. The seasonal bill also contains hundreds of mild hours when those gains cover much of the loss. The outdoor balance temperature marks where the thermostat stops calling for heat. On a sunny afternoon the occupied office in this exercise can approach that point even though its measured heat loss coefficient exceeds that of the dwelling.

Estimate seasonal heat by evaluating the demand separately in each weather and occupancy bin. Applying a single mean temperature first can hide the fact that heating switches off in some hours. A warm hour with excess gains cannot cancel a cold hour unless a storage mechanism transfers that heat. Likewise, the design outdoor point sets a capacity check. It does not represent every heating hour. To compare Vancouver, Calgary and Toronto, use matched hourly weather files and locally appropriate design points, then keep geometry and service fixed across runs.

![When leakage dominates insulation](EEC11_principle.svg)

**Figure 4 · When leakage dominates insulation.** Design space heating rises by 3.089 kW from A to B. The last column gives B minus A. Differences use unrounded values.

## Test the night schedule against thermal storage

A thermostat commands a lower setpoint at night. Insulated structure, furnishings and indoor air continue to release heat. While heating is off, the rate of energy release falls as the room approaches the outdoor temperature. The ratio of effective heat capacity to loss coefficient sets a time constant. Two buildings with equal steady losses may cool at very different rates, particularly when one has exposed concrete and the other a lightweight interior lining.

The office in the second case takes more than a twelve-hour night to coast down to 16 °C in the reference conditions. Its heater may remain off all night while the structure supplies the loss. The following morning the structure needs energy to recover. Charging a full steady night loss at 16 °C and ignoring warm-up misrepresents both the timing and magnitude of heat supply. Fit the time constant from an uninterrupted coast segment, checking for a changing outdoor temperature and hidden heat inputs before interpreting it.

![What sets the winter heating duty?](EEC11_decision.svg)

**Figure 5 · What sets the winter heating duty?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Check a design allowance of 18 kW before comparing seasonal consumption.

![Operating map · Design space heating](EEC11_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Area-weighted wall transmittance and vertically for Operating infiltration rate. Check a design allowance of 18 kW before comparing seasonal consumption. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Prove the effect of a single retrofit

The two cases change several conditions together to demonstrate a diagnostic problem. To price wall insulation, return to the dwelling and change only the wall transmittance. The loss coefficient falls by 0.075 kW/K. At the design point this removes 2.70 kW. The office result includes a larger opposing infiltration change. It cannot be assigned to insulation performance alone. Repeat the comparison with and without the additional door traffic to establish how sensitive the investment is to use.

Trend indoor temperature, outdoor temperature, wind, door status and delivered heat together. A loss that grows rapidly on windy days at the same temperature difference suggests an airflow contribution. A persistent cold strip near a slab edge deserves inspection of the junction. Thermal imaging helps locate an anomaly, while the measured heating balance establishes its aggregate importance. Reconcile the annual energy estimate and morning capacity separately before reducing equipment size.

To distinguish an actual envelope improvement from a warmer heating season, plot measured heat against the indoor to outdoor temperature difference at comparable occupancy. A lower fitted slope is consistent with a lower effective loss coefficient. A vertical shift with a similar slope can instead indicate changed fixed gains. Estimate the uncertainty in both slopes and examine wind and door use before attributing the difference to retrofit work.

## Scope

This is a dry sensible balance for a single zone with prescribed infiltration. It excludes mechanical ventilation, ground coupling, moisture storage, cooling and plant losses. The two temperature bins screen steady loads without warm-up. The independent coast calculation identifies when an hourly model is needed. The teaching weather points are unrelated to any statutory design condition.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $U_w$ | Area-weighted wall transmittance | W/(m² K) | wall |
| $n$ | Operating infiltration rate | 1/h | leak |
| $\psi$ | Junction transmittance | W/(m K) | bridges |
| $T_d$ | Design outdoor temperature | °C | weather |
| $G_d$ | Daytime internal and solar gains | kW | gains |
| $T_n$ | Night setpoint | °C | setback |
| $C$ | Effective thermal capacitance | kWh/K | store |
| $H_f$ | Fabric conductance | W/K | fabric |
| $H_a$ | Infiltration conductance | W/K | air |
| $H$ | Total heat loss coefficient | kW/K | loss |
| $P_d$ | Design space heating | kW | peak |
| $T_b$ | Daytime balance temperature | °C | balance |
| $P_a$ | Daytime useful heating | kW | day |
| $P_n$ | Night useful heating | kW | night |
| $E_h$ | Seasonal useful heat | MWh | season |
| $\tau$ | Thermal time constant | h | tau |
| $t_c$ | Time to reach setback | h | coast |

Area times U and junction length times linear transmittance both give W/K. The building heat capacity in kWh/K divided by kW/K gives hours.

$$
H_f=300\cdot U_w+120\cdot \psi+200
$$

Combine 300 m² of opaque wall, 120 m of junctions and 200 W/K from other envelope paths.

$$
H_a=\frac{1200\cdot n\cdot 1.2\cdot 1005}{3600}
$$

Each air change replaces 1,200 m³. Use 1.2 kg/m³ and 1,005 J/(kg K), then convert hours to seconds.

$$
H=\frac{H_f+H_a}{1000}
$$

Add losses exposed to the same outdoor temperature and convert W to kW.

$$
P_d=H\cdot \left(21-T_d\right)
$$

Hold 21 °C with no credit for gains at the design outdoor temperature.

$$
T_b=21-\frac{G_d}{H}
$$

Find the outdoor temperature at which free gains meet all daytime losses.

$$
P_a=\max\left(0,H\cdot \left(21-5\right)-G_d\right)
$$

At 5 °C outdoors, count only positive heating demand. Excess gains cannot be banked in this bin calculation.

$$
P_n=H\cdot \left(T_n-0\right)
$$

Use 0 °C outdoors and zero dependable night gains.

$$
E_h=\frac{P_a\cdot 1200+P_n\cdot 1800}{1000}
$$

The illustrative season contains 1,200 daylight and 1,800 night hours. Divide kWh by 1,000.

$$
\tau=\frac{C}{H}
$$

The ratio of heat capacity to conductance sets the free response time.

$$
t_c=\tau\cdot \ln\left(\frac{21}{T_n}\right)
$$

With an initial indoor temperature of 21 °C, 0 °C outdoors and no heat or gains, solve exponential cooling to the night setpoint.

## Derivation

### From layer flux to conductance

For a plane layer, $q''=k\Delta T/L$. Add the temperature drops across films and layers at common flux to get $1/U=1/h_i+\sum L_j/k_j+1/h_o$. Parallel surfaces then contribute $\sum U_j A_j$. Add the excess junction terms $\sum\psi_j l_j$ once.

### Locate the heating cutoff

At fixed room temperature, $P+G=H(T_i-T_o)$. Setting heating to zero gives $T_b=T_i-G/H$. For a heating-only calculation with excess heat rejected, $P=H\max(0,T_b-T_o)$. Integrate this positive quantity separately over the occupied bins.

### Solve the unheated interval

Define $\theta=T_i-T_o$ for constant outdoor temperature. With no heating or gains, $C d\theta/dt=-H\theta$. Integrating gives $\ln(\theta/\theta_0)=-Ht/C$. Thus $t=(C/H)\ln(\theta_0/\theta_n)$ for a target above outdoors and below the starting temperature.

## Go deeper

### Infer storage from a cooldown record

At 0 °C outside the room falls from 21 to 19 °C over six hours. The implied time constant is $6/\ln(21/19)=59.95$ h. With 0.4715 kW/K conductance this yields 28.27 kWh/K. A single trace identifies the ratio. Independent heat input data are needed to separate capacitance from conductance.

### Bound the morning recovery demand

For a constant heater over time t, the exact response is $\theta(t)=P/H+(\theta_0-P/H)e^{-tH/C}$. Inverting gives $P=H(\theta_f-\theta_0 e^{-tH/C})/(1-e^{-tH/C})$. Even before losses a 30 kWh/K zone warming by 2 K in two hours requires 30 kW. Compare that with the steady design duty.

### Allow a second thermal mass

Replace the lumped zone with an air node and a wall node connected by conductance K. The air balance gains $K(T_w-T_a)$ and the wall loses the same amount. Summing the equations cancels internal transfer. Fit both nodes to separate heating and cooling periods and retain them only if morning prediction improves on withheld days.

## Residential schedule

Estimate peak heating and bin energy for a dwelling with small free gains and a shallow night setback. Compare free cooling time with a 12-hour night.

- Area-weighted wall transmittance  $U_w=0.45\,\text{W/(m² K)}$
- Operating infiltration rate  $n=0.25\,\text{1/h}$
- Junction transmittance  $\psi=0.3\,\text{W/(m K)}$
- Design outdoor temperature  $T_d=-15\,\text{°C}$
- Daytime internal and solar gains  $G_d=3\,\text{kW}$
- Night setpoint  $T_n=20\,\text{°C}$
- Effective thermal capacitance  $C=30\,\text{kWh/K}$

### Fabric conductance

Combine 300 m² of opaque wall, 120 m of junctions and 200 W/K from other envelope paths.

$$
H_f=300\cdot U_w+120\cdot \psi+200
$$

$$
H_f\approx 300\times 0.45+120\times 0.3+200
$$

$$
H_f\approx 371\,\text{W/K}
$$

### Infiltration conductance

Each air change replaces 1,200 m³. Use 1.2 kg/m³ and 1,005 J/(kg K), then convert hours to seconds.

$$
H_a=\frac{1200\cdot n\cdot 1.2\cdot 1005}{3600}
$$

$$
H_a\approx \frac{1200\times 0.25\times 1.2\times 1005}{3600}
$$

$$
H_a\approx 100.5\,\text{W/K}
$$

### Total heat loss coefficient

Add losses exposed to the same outdoor temperature and convert W to kW.

$$
H=\frac{H_f+H_a}{1000}
$$

$$
H\approx \frac{371+100.5}{1000}
$$

$$
H\approx 0.4715\,\text{kW/K}
$$

### Design space heating

Hold 21 °C with no credit for gains at the design outdoor temperature.

$$
P_d=H\cdot \left(21-T_d\right)
$$

$$
P_d\approx 0.4715\times \left(21-(-15)\right)
$$

$$
P_d\approx 16.974\,\text{kW}
$$

### Daytime balance temperature

Find the outdoor temperature at which free gains meet all daytime losses.

$$
T_b=21-\frac{G_d}{H}
$$

$$
T_b\approx 21-\frac{3}{0.4715}
$$

$$
T_b\approx 14.637328\,\text{°C}
$$

### Daytime useful heating

At 5 °C outdoors, count only positive heating demand. Excess gains cannot be banked in this bin calculation.

$$
P_a=\max\left(0,H\cdot \left(21-5\right)-G_d\right)
$$

$$
P_a\approx \max\left(0,0.4715\times \left(21-5\right)-3\right)
$$

$$
P_a\approx 4.544\,\text{kW}
$$

### Night useful heating

Use 0 °C outdoors and zero dependable night gains.

$$
P_n=H\cdot \left(T_n-0\right)
$$

$$
P_n\approx 0.4715\times \left(20-0\right)
$$

$$
P_n\approx 9.43\,\text{kW}
$$

### Seasonal useful heat

The illustrative season contains 1,200 daylight and 1,800 night hours. Divide kWh by 1,000.

$$
E_h=\frac{P_a\cdot 1200+P_n\cdot 1800}{1000}
$$

$$
E_h\approx \frac{4.544\times 1200+9.43\times 1800}{1000}
$$

$$
E_h\approx 22.4268\,\text{MWh}
$$

### Thermal time constant

The ratio of heat capacity to conductance sets the free response time.

$$
\tau=\frac{C}{H}
$$

$$
\tau\approx \frac{30}{0.4715}
$$

$$
\tau\approx 63.626723\,\text{h}
$$

### Time to reach setback

With an initial indoor temperature of 21 °C, 0 °C outdoors and no heat or gains, solve exponential cooling to the night setpoint.

$$
t_c=\tau\cdot \ln\left(\frac{21}{T_n}\right)
$$

$$
t_c\approx 63.626723\times \ln\left(\frac{21}{20}\right)
$$

$$
t_c\approx 3.1043583\,\text{h}
$$

The plant needs 16.97 kW at design temperature and the bin estimate is 22.43 MWh. A 3.10-hour coast leaves time at the lower setpoint. Include morning recovery before sizing the real plant.

## Office schedule

Keep the same geometry but improve walls, increase door traffic and gains, and lower the night setpoint. Check whether both capacity and seasonal consumption fall.

- Area-weighted wall transmittance  $U_w=0.2\,\text{W/(m² K)}$
- Operating infiltration rate  $n=0.65\,\text{1/h}$
- Junction transmittance  $\psi=0.3\,\text{W/(m K)}$
- Design outdoor temperature  $T_d=-15\,\text{°C}$
- Daytime internal and solar gains  $G_d=8\,\text{kW}$
- Night setpoint  $T_n=16\,\text{°C}$
- Effective thermal capacitance  $C=30\,\text{kWh/K}$

### Fabric conductance

Combine 300 m² of opaque wall, 120 m of junctions and 200 W/K from other envelope paths.

$$
H_f=300\cdot U_w+120\cdot \psi+200
$$

$$
H_f\approx 300\times 0.2+120\times 0.3+200
$$

$$
H_f\approx 296\,\text{W/K}
$$

### Infiltration conductance

Each air change replaces 1,200 m³. Use 1.2 kg/m³ and 1,005 J/(kg K), then convert hours to seconds.

$$
H_a=\frac{1200\cdot n\cdot 1.2\cdot 1005}{3600}
$$

$$
H_a\approx \frac{1200\times 0.65\times 1.2\times 1005}{3600}
$$

$$
H_a\approx 261.3\,\text{W/K}
$$

### Total heat loss coefficient

Add losses exposed to the same outdoor temperature and convert W to kW.

$$
H=\frac{H_f+H_a}{1000}
$$

$$
H\approx \frac{296+261.3}{1000}
$$

$$
H\approx 0.5573\,\text{kW/K}
$$

### Design space heating

Hold 21 °C with no credit for gains at the design outdoor temperature.

$$
P_d=H\cdot \left(21-T_d\right)
$$

$$
P_d\approx 0.5573\times \left(21-(-15)\right)
$$

$$
P_d\approx 20.0628\,\text{kW}
$$

### Daytime balance temperature

Find the outdoor temperature at which free gains meet all daytime losses.

$$
T_b=21-\frac{G_d}{H}
$$

$$
T_b\approx 21-\frac{8}{0.5573}
$$

$$
T_b\approx 6.6450745\,\text{°C}
$$

### Daytime useful heating

At 5 °C outdoors, count only positive heating demand. Excess gains cannot be banked in this bin calculation.

$$
P_a=\max\left(0,H\cdot \left(21-5\right)-G_d\right)
$$

$$
P_a\approx \max\left(0,0.5573\times \left(21-5\right)-8\right)
$$

$$
P_a\approx 0.9168\,\text{kW}
$$

### Night useful heating

Use 0 °C outdoors and zero dependable night gains.

$$
P_n=H\cdot \left(T_n-0\right)
$$

$$
P_n\approx 0.5573\times \left(16-0\right)
$$

$$
P_n\approx 8.9168\,\text{kW}
$$

### Seasonal useful heat

The illustrative season contains 1,200 daylight and 1,800 night hours. Divide kWh by 1,000.

$$
E_h=\frac{P_a\cdot 1200+P_n\cdot 1800}{1000}
$$

$$
E_h\approx \frac{0.9168\times 1200+8.9168\times 1800}{1000}
$$

$$
E_h\approx 17.1504\,\text{MWh}
$$

### Thermal time constant

The ratio of heat capacity to conductance sets the free response time.

$$
\tau=\frac{C}{H}
$$

$$
\tau\approx \frac{30}{0.5573}
$$

$$
\tau\approx 53.830971\,\text{h}
$$

### Time to reach setback

With an initial indoor temperature of 21 °C, 0 °C outdoors and no heat or gains, solve exponential cooling to the night setpoint.

$$
t_c=\tau\cdot \ln\left(\frac{21}{T_n}\right)
$$

$$
t_c\approx 53.830971\times \ln\left(\frac{21}{16}\right)
$$

$$
t_c\approx 14.638456\,\text{h}
$$

Bin energy falls to 17.15 MWh while peak duty rises to 20.06 kW. Air losses grow by 160.8 W/K against 75 W/K saved through walls. Free cooling takes 14.64 hours, longer than a 12-hour night. Recalculate with transient storage before claiming the full reduction.

## Plant Reality

### A newly insulated office needs a larger heater

The contractor verifies an improved wall U-value, but occupants report drafts after window replacement. A change in occupancy has increased internal gains and the building now uses deeper night setback. Seasonal bills look better while the coldest morning becomes more difficult.

Transmission and air exchange are parallel paths. Improved insulation reduces only one of them. During unoccupied design conditions internal gains can disappear just when the heating plant is most constrained. The same structure has thermal inertia, so a deeper setback may increase the morning recovery requirement.

Reconcile the field readings · Case B

### Fabric conductance

Combine 300 m² of opaque wall, 120 m of junctions and 200 W/K from other envelope paths.

$$
H_f=300\cdot U_w+120\cdot \psi+200
$$

$$
H_f\approx 300\times 0.2+120\times 0.3+200
$$

$$
H_f\approx 296\,\text{W/K}
$$

### Infiltration conductance

Each air change replaces 1,200 m³. Use 1.2 kg/m³ and 1,005 J/(kg K), then convert hours to seconds.

$$
H_a=\frac{1200\cdot n\cdot 1.2\cdot 1005}{3600}
$$

$$
H_a\approx \frac{1200\times 0.65\times 1.2\times 1005}{3600}
$$

$$
H_a\approx 261.3\,\text{W/K}
$$

### Total heat loss coefficient

Add losses exposed to the same outdoor temperature and convert W to kW.

$$
H=\frac{H_f+H_a}{1000}
$$

$$
H\approx \frac{296+261.3}{1000}
$$

$$
H\approx 0.5573\,\text{kW/K}
$$

### Design space heating

Hold 21 °C with no credit for gains at the design outdoor temperature.

$$
P_d=H\cdot \left(21-T_d\right)
$$

$$
P_d\approx 0.5573\times \left(21-(-15)\right)
$$

$$
P_d\approx 20.0628\,\text{kW}
$$

### What to measure

Compare indoor and outdoor temperatures with heating input during stable unoccupied periods. Examine infiltration under different wind directions and pressure conditions. A blower-door result at test pressure needs a separate conversion before it can represent natural air change. Inspect junctions and door operation alongside the wall itself.

### Operating decision

The higher leakage case needs about 20.06 kW, above the 18 kW allowance, despite lower seasonal consumption. Investigate sealing and operating schedules before sizing the heater. Sealing can make fuel-burning appliances draw their exhaust back into the building and release carbon monoxide, which can kill. A qualified person must check combustion air and venting before and after the sealing work. Use the time constant to examine recovery separately and maintain the required ventilation rate throughout.

## Lab

Separate fabric conduction, air exchange and useful gains before ranking envelope improvements.

Check a design allowance of 18 kW before comparing seasonal consumption.

Recommend an envelope measure using both peak capacity and seasonal energy.

## Check your reasoning

### How much infiltration growth would cancel that improvement?

Two proposed wall systems differ by 0.15 W/(m² K) over 300 m².

The conductance reduction is 45 W/K. One air change per hour adds 402 W/K. Dividing gives 0.112 additional air changes per hour. A larger increase cancels the wall improvement at equal indoor and outdoor temperatures.

### Can the heater hold 21 °C indefinitely?

An 18 kW heater serves the office at minus 15 °C. Gains are absent.

At 0.5573 kW/K the maximum steady lift is 18 divided by 0.5573, or 32.30 K. The equilibrium temperature is 17.30 °C. Storage delays the decline but cannot maintain the occupied target.

### How much energy left the envelope during the test?

A heater supplies 10 kW for six hours while room temperature increases by 1 K. Effective capacitance is 30 kWh/K and gains are zero.

Input was 60 kWh. Storage increased by 30 kWh. The integrated envelope loss was therefore 30 kWh. A steady interpretation would double the loss.

### Can improved walls compensate for the revised air exchange within an 18 kW allowance?

Start from case A. Set Area-weighted wall transmittance = 0.3 W/(m² K), Operating infiltration rate = 0.5 1/h. Check a design allowance of 18 kW before comparing seasonal consumption.

### Fabric conductance

Combine 300 m² of opaque wall, 120 m of junctions and 200 W/K from other envelope paths.

$$
H_f=300\cdot U_w+120\cdot \psi+200
$$

$$
H_f\approx 300\times 0.3+120\times 0.3+200
$$

$$
H_f\approx 326\,\text{W/K}
$$

### Infiltration conductance

Each air change replaces 1,200 m³. Use 1.2 kg/m³ and 1,005 J/(kg K), then convert hours to seconds.

$$
H_a=\frac{1200\cdot n\cdot 1.2\cdot 1005}{3600}
$$

$$
H_a\approx \frac{1200\times 0.5\times 1.2\times 1005}{3600}
$$

$$
H_a\approx 201\,\text{W/K}
$$

### Total heat loss coefficient

Add losses exposed to the same outdoor temperature and convert W to kW.

$$
H=\frac{H_f+H_a}{1000}
$$

$$
H\approx \frac{326+201}{1000}
$$

$$
H\approx 0.527\,\text{kW/K}
$$

### Design space heating

Hold 21 °C with no credit for gains at the design outdoor temperature.

$$
P_d=H\cdot \left(21-T_d\right)
$$

$$
P_d\approx 0.527\times \left(21-(-15)\right)
$$

$$
P_d\approx 18.972\,\text{kW}
$$

### Daytime useful heating

At 5 °C outdoors, count only positive heating demand. Excess gains cannot be banked in this bin calculation.

$$
P_a=\max\left(0,H\cdot \left(21-5\right)-G_d\right)
$$

$$
P_a\approx \max\left(0,0.527\times \left(21-5\right)-3\right)
$$

$$
P_a\approx 5.432\,\text{kW}
$$

### Night useful heating

Use 0 °C outdoors and zero dependable night gains.

$$
P_n=H\cdot \left(T_n-0\right)
$$

$$
P_n\approx 0.527\times \left(20-0\right)
$$

$$
P_n\approx 10.54\,\text{kW}
$$

### Seasonal useful heat

The illustrative season contains 1,200 daylight and 1,800 night hours. Divide kWh by 1,000.

$$
E_h=\frac{P_a\cdot 1200+P_n\cdot 1800}{1000}
$$

$$
E_h\approx \frac{5.432\times 1200+10.54\times 1800}{1000}
$$

$$
E_h\approx 25.4904\,\text{MWh}
$$

Design space heating = 18.972 kW. Seasonal useful heat = 25.4904 MWh. The selected test fails. The design load exceeds available heat by 0.97 kW. The air path outweighs part of the fabric improvement. Reassess measured infiltration before committing to a new heater.

### What heating shortfall remains during the office design condition?

Start from case B. Set Area-weighted wall transmittance = 0.6 W/(m² K), Operating infiltration rate = 1.15 1/h. Check a design allowance of 18 kW before comparing seasonal consumption.

### Fabric conductance

Combine 300 m² of opaque wall, 120 m of junctions and 200 W/K from other envelope paths.

$$
H_f=300\cdot U_w+120\cdot \psi+200
$$

$$
H_f\approx 300\times 0.6+120\times 0.3+200
$$

$$
H_f\approx 416\,\text{W/K}
$$

### Infiltration conductance

Each air change replaces 1,200 m³. Use 1.2 kg/m³ and 1,005 J/(kg K), then convert hours to seconds.

$$
H_a=\frac{1200\cdot n\cdot 1.2\cdot 1005}{3600}
$$

$$
H_a\approx \frac{1200\times 1.15\times 1.2\times 1005}{3600}
$$

$$
H_a\approx 462.3\,\text{W/K}
$$

### Total heat loss coefficient

Add losses exposed to the same outdoor temperature and convert W to kW.

$$
H=\frac{H_f+H_a}{1000}
$$

$$
H\approx \frac{416+462.3}{1000}
$$

$$
H\approx 0.8783\,\text{kW/K}
$$

### Design space heating

Hold 21 °C with no credit for gains at the design outdoor temperature.

$$
P_d=H\cdot \left(21-T_d\right)
$$

$$
P_d\approx 0.8783\times \left(21-(-15)\right)
$$

$$
P_d\approx 31.6188\,\text{kW}
$$

### Daytime useful heating

At 5 °C outdoors, count only positive heating demand. Excess gains cannot be banked in this bin calculation.

$$
P_a=\max\left(0,H\cdot \left(21-5\right)-G_d\right)
$$

$$
P_a\approx \max\left(0,0.8783\times \left(21-5\right)-8\right)
$$

$$
P_a\approx 6.0528\,\text{kW}
$$

### Night useful heating

Use 0 °C outdoors and zero dependable night gains.

$$
P_n=H\cdot \left(T_n-0\right)
$$

$$
P_n\approx 0.8783\times \left(16-0\right)
$$

$$
P_n\approx 14.0528\,\text{kW}
$$

### Seasonal useful heat

The illustrative season contains 1,200 daylight and 1,800 night hours. Divide kWh by 1,000.

$$
E_h=\frac{P_a\cdot 1200+P_n\cdot 1800}{1000}
$$

$$
E_h\approx \frac{6.0528\times 1200+14.0528\times 1800}{1000}
$$

$$
E_h\approx 32.5584\,\text{MWh}
$$

Design space heating = 31.6188 kW. Seasonal useful heat = 32.5584 MWh. The selected test fails. The shortfall is 13.62 kW before allowing for morning recovery. A reduction in annual operating hours would leave the instantaneous design requirement unchanged.

**Pitfall** · Average the insulation and framing resistances by area.

Calculate conductance on each parallel path and add heat rates. Averaging resistance gives excessive credit to the insulated area.

**Pitfall** · Size the heater from average winter gas consumption.

Recover the design heat rate at the required room temperature and evaluate warm-up separately. Monthly energy hides short capacity deficits.

**Pitfall** · Treat a thermostat schedule as a room-temperature record.

Measure overnight temperature and model the coast interval. Heavy buildings can stay above setback throughout the night.

### Predict the map trial

Keep all case A settings except Area-weighted wall transmittance = 0.7 W/(m² K) and Operating infiltration rate = 1.25 1/h. How will Design space heating change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Area-weighted wall transmittance set to 0.1 W/(m² K). Keep the other inputs fixed. Find Design space heating (kW).

1.2 · Use case A with Area-weighted wall transmittance set to 0.25 W/(m² K). Keep the other inputs fixed. Find Design space heating (kW).

1.3 · Use case A with Area-weighted wall transmittance set to 0.4 W/(m² K). Keep the other inputs fixed. Find Design space heating (kW).

1.4 · Use case A with Area-weighted wall transmittance set to 0.65 W/(m² K). Keep the other inputs fixed. Find Design space heating (kW).

1.5 · Use case A with Area-weighted wall transmittance set to 0.8 W/(m² K). Keep the other inputs fixed. Find Design space heating (kW).

## Practice 2

2.1 · Use case B with Operating infiltration rate set to 0.05 1/h. Keep the other inputs fixed. Find Seasonal useful heat (MWh).

2.2 · Use case B with Operating infiltration rate set to 0.4 1/h. Keep the other inputs fixed. Find Seasonal useful heat (MWh).

2.3 · Use case B with Operating infiltration rate set to 0.8 1/h. Keep the other inputs fixed. Find Seasonal useful heat (MWh).

2.4 · Use case B with Operating infiltration rate set to 1.15 1/h. Keep the other inputs fixed. Find Seasonal useful heat (MWh).

2.5 · Use case B with Operating infiltration rate set to 1.5 1/h. Keep the other inputs fixed. Find Seasonal useful heat (MWh).

## Knowledge check

1. What sets the exponential cooling time under constant outdoor conditions?

- A. Indoor air volume alone
- B. Conductance divided by heat capacity
- C. Nominal heater output alone
- D. Heat capacity divided by conductance

2. Which observation most directly supports an infiltration explanation?

- A. The electricity tariff changes
- B. Heating rises with wind at matched temperature and occupancy
- C. The roof area is large
- D. The window has a low U value

3. When does the simple daytime balance temperature fall?

- A. Only the fuel price rises
- B. Only the design temperature falls
- C. Usable internal gains increase at fixed conductance
- D. The building loses all internal gains

4. What must be checked before adding a junction correction?

- A. Whether the wall value already includes that junction
- B. The number of annual billing periods
- C. The fuel heating value
- D. The monthly demand charge

5. Given Operating infiltration rate = 0.05 1/h, find Infiltration conductance.

- A. 20.1 W/K
- B. 13.95833 W/K
- C. 402 W/K
- D. 11.60474 W/K

6. Given Total heat loss coefficient = 0.3263 kW/K, Night setpoint = 13 °C, find Night useful heating.

- A. 0.3263 kW
- B. 4.2419 kW
- C. 2.449062 kW
- D. 13 kW

7. Given Daytime useful heating = 8.2776 kW, Night useful heating = 12.14565 kW, find Seasonal useful heat.

- A. 21.86218 MWh
- B. 9.933127 MWh
- C. -11.92905 MWh
- D. 31.79529 MWh

8. Given Thermal time constant = 58.343057176 h, Night setpoint = 17 °C, find Time to reach setback.

- A. 276.1029 h
- B. 342.9251 h
- C. 12.32842 h
- D. 177.6267 h

## Research extension

Obtain hourly weather for three Canadian cities. Hold service and geometry fixed, then compare an hourly zone model with a two-bin estimate. Report where peak capacity rankings differ from annual heat rankings. Validate one time constant on an unused coast period.

## References

- [US Department of Energy · Consumer guide to air sealing](https://www.energy.gov/sites/default/files/2021-08/ES-Air%20Sealing_080421.pdf)
- [US Department of Energy · Energy Saver guide to insulation and home systems](https://www.energy.gov/sites/prod/files/2022-08/energy-saver-guide-2022.pdf)

# EEC12 · Ventilation and heat recovery

## Can heat recovery cost more than it saves?

- Locate outdoor, exhaust and post-recovery states on a psychrometric chart.
- Resolve the enthalpy reduction into sensible and moisture contributions.
- Estimate the incremental electrical input of both air paths at fixed flow.
- Select recovery or bypass subject to ventilation, humidity and contamination constraints.

## Identify the air that actually crosses the boundary

A ventilation unit brings outdoor air into the building and discharges a similar quantity of conditioned air. During humid weather the outgoing air can accept heat and water vapour from the incoming stream. A recovery device intercepts that exchange. The downstream coil then has less heat and moisture to remove to reach the same final state. Measure both outdoor delivery and the exhausted flow. A fan command alone cannot establish that the building received the intended ventilation.

The useful comparison is between two routes delivering the same quantity and quality of air to the occupied space. Trace outdoor intake, recovery core, coil, supply fan and terminals in order. On the opposite side, identify which exhaust actually returns through the core. Exhaust with toxic, flammable or grease-laden contents, such as kitchen exhaust and some process exhaust, must not pass through a core or wheel that can leak or transfer into the supply air. Allow an exception only after a specialist review approves it. For other streams, check the allowable transfer mechanism before counting their heat capacity. A nominally balanced building can have very little exhaust eligible for recovery.

A field test should include the second air path. If moisture leaves the supply but the exhaust shows no corresponding increase, inspect sensor locations and any condensate drains. Leakage between paths can carry both energy and contaminants, so a favourable apparent enthalpy difference is insufficient evidence of effective separation. Compare the two dry-air mass flows using local pressure and temperature at each measurement station. A volumetric balance at different air densities is an approximation.

![EEC12 · Ventilation and heat recovery](EEC12_equipment.svg)

Case A. The orange and blue streams move in opposite directions. The green arrows show transfer through the membrane without bulk mixing.

## Read the state on a dry-air basis

On a conventional psychrometric chart the horizontal coordinate is dry-bulb temperature and the vertical coordinate is the mass of vapour per unit mass of dry air. Heating at constant humidity ratio moves horizontally. Removing water moves the state down. Relative humidity can change simply because the temperature changes, even at a constant moisture content. A relative humidity difference in percentage points therefore cannot be substituted for the humidity ratio difference in a vapour balance.

The model tracks kilograms of dry air because that mass crosses an ideal exchanger unchanged while water can migrate between streams. At the humid design point, each kilogram of outdoor dry air initially carries 18 grams of vapour. The exhaust carries 10 grams. With moisture effectiveness of 0.65, the supply gives up 5.2 grams. Multiplying by the measured dry-air flow gives a transfer rate. The rejected vapour travels in the exhaust. Do not record it as liquid in the coil drain.

![EEC12 · Ventilation and heat recovery](EEC12_detail.svg)

Subtract electrical quantities on the same basis. The maximum tolerable pressure drop in B is about 243 Pa per path.

## Separate the two exchange mechanisms

A metal plate can conduct heat across a partition while remaining impermeable to water. A membrane or sorption wheel can also exchange moisture. In a rotating device one sector alternates between the two streams. The matrix temperature and water inventory change as it moves. Rotation rate, face velocity, leakage and the properties of the medium influence sensible and moisture exchange differently. A single effectiveness value cannot generally recover both leaving coordinates.

For the humid case the incoming state moves from 32 °C and 18 g/kg to 26.4 °C and 12.8 g/kg. A sensible-only device with identical temperature performance would arrive at the same dry bulb with 18 g/kg. These states impose very different coil loads. Plot both points and check whether either crosses the saturation boundary. If a surface temperature drops below the local dew point, condensation may occur even when the mixed leaving state is unsaturated. The dry exchanger model then needs a liquid balance.

![EEC12 · Ventilation and heat recovery](EEC12_study.svg)

Vary Outdoor humidity ratio with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Explain why a small moisture change dominates

The reference enthalpy includes the heat needed to bring dry air to the dry-bulb temperature and water vapour to the same temperature from a liquid reference. Each gram of vapour carries roughly 2.5 kJ of latent enthalpy. A reduction of one gram per kilogram of dry air can have a similar effect on total enthalpy to about 2.5 K of sensible cooling. This order-of-magnitude check catches the thousandfold error that occurs when a chart reading in grams is entered as kilograms.

The model splits the difference along a mathematical path. First lower temperature at the initial humidity ratio. Then remove vapour at the final temperature. Reversing the path changes the allocation of vapour sensible heat slightly while leaving the total enthalpy change fixed. Confirm the sum against the difference between the two independent state calculations. The split helps diagnose the exchanger. The endpoint difference determines the cooling burden saved.

![Why recovered heat exceeds saved power](EEC12_principle.svg)

**Figure 4 · Why recovered heat exceeds saved power.** Net electricity reduction falls by 23 kW from A to B. The last column gives B minus A. Differences use unrounded values.

## Find the point at which fan work dominates

Every pascal of additional pressure has to be sustained while air moves through the core. At fixed mass flow the incremental fan work is approximately proportional to pressure difference and inversely proportional to the combined fan, motor and drive efficiency. Include both paths. The supply and exhaust fans may have different inlet densities and efficiencies. The equal-path assumption is convenient for screening, and separate measurements are preferable when the balance is close.

The fan penalty is paid in electricity. The avoided coil duty is a thermal quantity. Divide the thermal relief by the marginal cooling COP before comparing the two. A highly efficient chiller requires little electricity per kilowatt of cooling. That reduces the electrical value of the same recovered heat. Fouling can simultaneously reduce transfer and increase resistance. Logging the temperature change without pressure and humidity data can make a badly degraded unit look successful.

A variable-speed fan can maintain flow as resistance grows, making the power meter the first sign of trouble. A constant-speed fan may instead shift to a lower flow. The wattage can then stay steady or fall while air delivery deteriorates. A differential-pressure trend should therefore be paired with an airflow measurement and drive command. Compare the measured resistance at equal flow, or fit a pressure versus flow curve and inspect changes in its coefficient.

![How much electricity does the recovery core save?](EEC12_decision.svg)

**Figure 5 · How much electricity does the recovery core save?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require a nonnegative net electrical benefit while holding outdoor air service fixed.

![Operating map · Net electricity reduction](EEC12_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Outdoor humidity ratio and vertically for Added pressure per air path. Require a nonnegative net electrical benefit while holding outdoor air service fixed. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Choose a mode under changing outdoor conditions

A summer afternoon with high moisture may justify full recovery. Later, a smaller enthalpy difference leaves the fans doing similar work for less compressor relief. When the outdoor air becomes suitable for free cooling, recovery can even move supply air away from the desired state. Compare the feasible operating modes against mixed-air temperature, coil dew-point requirement, fan input and delivered outdoor airflow. A bypass with high leakage or high damper pressure consumes part of the calculated benefit.

Winter requires a separate calculation. Moist exhaust cooled by outdoor air can condense or freeze on the cold surface. Frost increases flow resistance and shifts pressure between the streams. A preheater, intermittent defrost or alternative bypass strategy changes the energy account and possibly the ventilation delivered. Evaluate these periods explicitly. Trend occupied-space humidity and fresh-air delivery alongside electricity so that reduced ventilation cannot masquerade as a successful energy retrofit.

Select a bypass mode only after checking that the alternative air path genuinely reduces resistance. Some dampers are installed solely to regulate temperature and provide little fan relief.

## Scope

Summer screen at approximately sea-level pressure with balanced dry-air flows and a cooled downstream state common to both options. Assume the coil would still need cooling and dehumidification after recovery. Treat condensate enthalpy and the effect of extra fan heat on coil load as negligible. The model excludes carryover, leakage, frost, bypass leakage and flow-dependent performance. Maintain required ventilation in every mode.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $w_o$ | Outdoor humidity ratio | g/kg dry air | humidity |
| $\Delta p$ | Added pressure per air path | Pa | drop |
| $T_o$ | Outdoor dry-bulb temperature | °C | outdoor |
| $\dot m$ | Balanced dry-air mass flow per path | kg/s | flow |
| $\varepsilon_s$ | Sensible effectiveness | 1 | sensible |
| $\varepsilon_l$ | Moisture effectiveness | 1 | latent |
| $C$ | Cooling coefficient of performance | 1 | cop |
| $\eta_f$ | Fan and motor efficiency | 1 | eff |
| $T_x$ | Supply after recovery | °C | dry |
| $w_x$ | Supply humidity ratio after recovery | g/kg dry air | wet |
| $h_o$ | Outdoor enthalpy | kJ/kg dry air | hin |
| $h_x$ | Leaving enthalpy | kJ/kg dry air | hout |
| $Q_s$ | Sensible recovery | kW | heat |
| $Q_w$ | Moisture contribution | kW | water |
| $Q_r$ | Cooling load avoided | kW | coil |
| $P_c$ | Compressor power avoided | kW | compressor |
| $P_f$ | Added fan input | kW | fans |
| $P_n$ | Net electricity reduction | kW | net |
| $p_*$ | Break-even pressure per path | Pa | ceiling |

Use kilograms of dry air for the enthalpy balance. Divide humidity ratios in g/kg by 1,000 to express kg of water per kg of dry air.

$$
T_x=T_o-\varepsilon_s\cdot \left(T_o-24\right)
$$

Exhaust air enters at 24 °C. A sensible exchanger removes a fraction of the dry-bulb difference.

$$
w_x=w_o-\varepsilon_l\cdot \left(w_o-10\right)
$$

Exhaust contains 10 g of vapour per kilogram of dry air. Apply moisture effectiveness separately.

$$
h_o=1.006\cdot T_o+\frac{w_o\cdot \left(2501+1.86\cdot T_o\right)}{1000}
$$

With temperature in °C use heat capacities 1.006 and 1.86 kJ/(kg K) and 2,501 kJ/kg latent reference. Convert g to kg.

$$
h_x=1.006\cdot T_x+\frac{w_x\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

Use the same reference state for the new temperature and moisture content.

$$
Q_s=\dot m\cdot \left(1.006+0.00186\cdot w_o\right)\cdot \left(T_o-T_x\right)
$$

Evaluate a mathematical cooling step at the inlet humidity ratio. The vapour heat capacity is expressed per gram.

$$
Q_w=\frac{\dot m\cdot \left(w_o-w_x\right)\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

Count the enthalpy of the removed vapour at the leaving dry bulb.

$$
Q_r=\dot m\cdot \left(h_o-h_x\right)
$$

This total should equal the sensible and moisture contributions together.

$$
P_c=\frac{Q_r}{C}
$$

Assume unchanged final air state and constant marginal cooling performance.

$$
P_f=\frac{2\cdot \dot m\cdot \Delta p}{1.16\cdot \eta_f\cdot 1000}
$$

Both paths have the same added pressure. Assume 1.16 kg of dry air per m³ and convert W to kW.

$$
P_n=P_c-P_f
$$

Deduct incremental fan power from compressor savings. Negative means recovery increases electricity use.

$$
p_*=\frac{P_c\cdot 1000\cdot 1.16\cdot \eta_f}{2\cdot \dot m}
$$

Solve for equal incremental fan and avoided compressor power.

## Derivation

### Recover a vapour mass flow

For balanced dry-air flow, $\dot m_w=\dot m_{da}(w_o-w_x)$. Insert $w_x=w_o-\varepsilon_l(w_o-w_e)$ with w in kg/kg. The humid case transfers $4(0.65)(0.018-0.010)=0.0208$ kg/s. The exhaust humidity ratio rises to 15.2 g/kg if there is no accumulation or condensation.

### Expand the moist-air enthalpy difference

Use $h=c_a T+w(h_0+c_v T)$ with w in kg/kg. Add and subtract the enthalpy at the final temperature and initial moisture. This gives $\Delta h=(c_a+w_o c_v)(T_o-T_x)+(w_o-w_x)(h_0+c_v T_x)$. The two terms sum exactly in this approximation.

### Obtain the allowable pressure loss

With both air paths identical, $P_f=2\dot m\Delta p/(1000\rho\eta_f)$ in kW. Set this equal to $\dot m\Delta h/C$ and cancel mass flow to obtain $\Delta p_*=500\rho\eta_f\Delta h/C$. At different flow the actual pressure and effectiveness change, so cancellation does not imply a constant operating margin.

## Go deeper

### Transform humidity measurements

At total pressure p and vapour partial pressure e, $w=0.621945e/(p-e)$, with $e=\phi p_{sat}(T)$ and relative humidity as a fraction. For e of 2 kPa, w is about 12.5 g/kg at 101.3 kPa and 15.9 g/kg at 80 kPa. Correct site pressure before interpreting high-elevation data.

### Account for fan heat upstream of cooling

If half the total incremental electrical draw enters the supply before its final cooling coil, net saving becomes $P_c-P_f-0.5P_f/C$. At 3.5 COP the humid case loses an additional 0.38 kW of benefit. Check the motor location, airflow path and what the coil meter already includes.

### Test whether bypass is genuinely better

At mild conditions the recovery penalty is 3.85 kW against an ideal zero-resistance alternative. A real bypass adding 150 Pa per path consumes $2(4)(150)/(1000(1.16)(0.55))=1.88$ kW. The switching benefit falls to 1.97 kW. Include leakage and sensor uncertainty before setting a switching band.

## Humid afternoon

Compare total cooling relief with the electricity required to move balanced air through a clean recovery unit at fixed outdoor airflow.

- Outdoor humidity ratio  $w_o=18\,\text{g/kg dry air}$
- Added pressure per air path  $\Delta p=250\,\text{Pa}$
- Outdoor dry-bulb temperature  $T_o=32\,\text{°C}$
- Balanced dry-air mass flow per path  $\dot m=4\,\text{kg/s}$
- Sensible effectiveness  $\varepsilon_s=0.7$
- Moisture effectiveness  $\varepsilon_l=0.65$
- Cooling coefficient of performance  $C=3.5$
- Fan and motor efficiency  $\eta_f=0.65$

### Supply after recovery

Exhaust air enters at 24 °C. A sensible exchanger removes a fraction of the dry-bulb difference.

$$
T_x=T_o-\varepsilon_s\cdot \left(T_o-24\right)
$$

$$
T_x\approx 32-0.7\times \left(32-24\right)
$$

$$
T_x\approx 26.4\,\text{°C}
$$

### Supply humidity ratio after recovery

Exhaust contains 10 g of vapour per kilogram of dry air. Apply moisture effectiveness separately.

$$
w_x=w_o-\varepsilon_l\cdot \left(w_o-10\right)
$$

$$
w_x\approx 18-0.65\times \left(18-10\right)
$$

$$
w_x\approx 12.8\,\text{g/kg dry air}
$$

### Outdoor enthalpy

With temperature in °C use heat capacities 1.006 and 1.86 kJ/(kg K) and 2,501 kJ/kg latent reference. Convert g to kg.

$$
h_o=1.006\cdot T_o+\frac{w_o\cdot \left(2501+1.86\cdot T_o\right)}{1000}
$$

$$
h_o\approx 1.006\times 32+\frac{18\times \left(2501+1.86\times 32\right)}{1000}
$$

$$
h_o\approx 78.28136\,\text{kJ/kg dry air}
$$

### Leaving enthalpy

Use the same reference state for the new temperature and moisture content.

$$
h_x=1.006\cdot T_x+\frac{w_x\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

$$
h_x\approx 1.006\times 26.4+\frac{12.8\times \left(2501+1.86\times 26.4\right)}{1000}
$$

$$
h_x\approx 59.199731\,\text{kJ/kg dry air}
$$

### Sensible recovery

Evaluate a mathematical cooling step at the inlet humidity ratio. The vapour heat capacity is expressed per gram.

$$
Q_s=\dot m\cdot \left(1.006+0.00186\cdot w_o\right)\cdot \left(T_o-T_x\right)
$$

$$
Q_s\approx 4\times \left(1.006+0.00186\times 18\right)\times \left(32-26.4\right)
$$

$$
Q_s\approx 23.284352\,\text{kW}
$$

### Moisture contribution

Count the enthalpy of the removed vapour at the leaving dry bulb.

$$
Q_w=\frac{\dot m\cdot \left(w_o-w_x\right)\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

$$
Q_w\approx \frac{4\times \left(18-12.8\right)\times \left(2501+1.86\times 26.4\right)}{1000}
$$

$$
Q_w\approx 53.042163\,\text{kW}
$$

### Cooling load avoided

This total should equal the sensible and moisture contributions together.

$$
Q_r=\dot m\cdot \left(h_o-h_x\right)
$$

$$
Q_r\approx 4\times \left(78.28136-59.199731\right)
$$

$$
Q_r\approx 76.326515\,\text{kW}
$$

### Compressor power avoided

Assume unchanged final air state and constant marginal cooling performance.

$$
P_c=\frac{Q_r}{C}
$$

$$
P_c\approx \frac{76.326515}{3.5}
$$

$$
P_c\approx 21.807576\,\text{kW}
$$

### Added fan input

Both paths have the same added pressure. Assume 1.16 kg of dry air per m³ and convert W to kW.

$$
P_f=\frac{2\cdot \dot m\cdot \Delta p}{1.16\cdot \eta_f\cdot 1000}
$$

$$
P_f\approx \frac{2\times 4\times 250}{1.16\times 0.65\times 1000}
$$

$$
P_f\approx 2.6525199\,\text{kW}
$$

### Net electricity reduction

Deduct incremental fan power from compressor savings. Negative means recovery increases electricity use.

$$
P_n=P_c-P_f
$$

$$
P_n\approx 21.807576-2.6525199
$$

$$
P_n\approx 19.155056\,\text{kW}
$$

### Break-even pressure per path

Solve for equal incremental fan and avoided compressor power.

$$
p_*=\frac{P_c\cdot 1000\cdot 1.16\cdot \eta_f}{2\cdot \dot m}
$$

$$
p_*\approx \frac{21.807576\times 1000\times 1.16\times 0.65}{2\times 4}
$$

$$
p_*\approx 2055.364\,\text{Pa}
$$

The coil sheds 76.33 kW of duty, including 53.04 kW from moisture exchange. The compressor saves 21.81 kW and both fans consume 2.65 kW extra. Recovery saves 19.16 kW net while preserving airflow.

## Mild weather and restrictive air paths

Keep the same outdoor mass flow and effectiveness while testing smaller humidity and temperature differences, more efficient cooling and higher pressure loss.

- Outdoor humidity ratio  $w_o=11\,\text{g/kg dry air}$
- Added pressure per air path  $\Delta p=550\,\text{Pa}$
- Outdoor dry-bulb temperature  $T_o=27\,\text{°C}$
- Balanced dry-air mass flow per path  $\dot m=4\,\text{kg/s}$
- Sensible effectiveness  $\varepsilon_s=0.7$
- Moisture effectiveness  $\varepsilon_l=0.65$
- Cooling coefficient of performance  $C=5$
- Fan and motor efficiency  $\eta_f=0.55$

### Supply after recovery

Exhaust air enters at 24 °C. A sensible exchanger removes a fraction of the dry-bulb difference.

$$
T_x=T_o-\varepsilon_s\cdot \left(T_o-24\right)
$$

$$
T_x\approx 27-0.7\times \left(27-24\right)
$$

$$
T_x\approx 24.9\,\text{°C}
$$

### Supply humidity ratio after recovery

Exhaust contains 10 g of vapour per kilogram of dry air. Apply moisture effectiveness separately.

$$
w_x=w_o-\varepsilon_l\cdot \left(w_o-10\right)
$$

$$
w_x\approx 11-0.65\times \left(11-10\right)
$$

$$
w_x\approx 10.35\,\text{g/kg dry air}
$$

### Outdoor enthalpy

With temperature in °C use heat capacities 1.006 and 1.86 kJ/(kg K) and 2,501 kJ/kg latent reference. Convert g to kg.

$$
h_o=1.006\cdot T_o+\frac{w_o\cdot \left(2501+1.86\cdot T_o\right)}{1000}
$$

$$
h_o\approx 1.006\times 27+\frac{11\times \left(2501+1.86\times 27\right)}{1000}
$$

$$
h_o\approx 55.22542\,\text{kJ/kg dry air}
$$

### Leaving enthalpy

Use the same reference state for the new temperature and moisture content.

$$
h_x=1.006\cdot T_x+\frac{w_x\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

$$
h_x\approx 1.006\times 24.9+\frac{10.35\times \left(2501+1.86\times 24.9\right)}{1000}
$$

$$
h_x\approx 51.4141\,\text{kJ/kg dry air}
$$

### Sensible recovery

Evaluate a mathematical cooling step at the inlet humidity ratio. The vapour heat capacity is expressed per gram.

$$
Q_s=\dot m\cdot \left(1.006+0.00186\cdot w_o\right)\cdot \left(T_o-T_x\right)
$$

$$
Q_s\approx 4\times \left(1.006+0.00186\times 11\right)\times \left(27-24.9\right)
$$

$$
Q_s\approx 8.622264\,\text{kW}
$$

### Moisture contribution

Count the enthalpy of the removed vapour at the leaving dry bulb.

$$
Q_w=\frac{\dot m\cdot \left(w_o-w_x\right)\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

$$
Q_w\approx \frac{4\times \left(11-10.35\right)\times \left(2501+1.86\times 24.9\right)}{1000}
$$

$$
Q_w\approx 6.6230164\,\text{kW}
$$

### Cooling load avoided

This total should equal the sensible and moisture contributions together.

$$
Q_r=\dot m\cdot \left(h_o-h_x\right)
$$

$$
Q_r\approx 4\times \left(55.22542-51.4141\right)
$$

$$
Q_r\approx 15.24528\,\text{kW}
$$

### Compressor power avoided

Assume unchanged final air state and constant marginal cooling performance.

$$
P_c=\frac{Q_r}{C}
$$

$$
P_c\approx \frac{15.24528}{5}
$$

$$
P_c\approx 3.0490561\,\text{kW}
$$

### Added fan input

Both paths have the same added pressure. Assume 1.16 kg of dry air per m³ and convert W to kW.

$$
P_f=\frac{2\cdot \dot m\cdot \Delta p}{1.16\cdot \eta_f\cdot 1000}
$$

$$
P_f\approx \frac{2\times 4\times 550}{1.16\times 0.55\times 1000}
$$

$$
P_f\approx 6.8965517\,\text{kW}
$$

### Net electricity reduction

Deduct incremental fan power from compressor savings. Negative means recovery increases electricity use.

$$
P_n=P_c-P_f
$$

$$
P_n\approx 3.0490561-6.8965517
$$

$$
P_n\approx -3.8474956\,\text{kW}
$$

### Break-even pressure per path

Solve for equal incremental fan and avoided compressor power.

$$
p_*=\frac{P_c\cdot 1000\cdot 1.16\cdot \eta_f}{2\cdot \dot m}
$$

$$
p_*\approx \frac{3.0490561\times 1000\times 1.16\times 0.55}{2\times 4}
$$

$$
p_*\approx 243.16222\,\text{Pa}
$$

The coil still sheds 15.25 kW, yet the fan penalty exceeds avoided compressor power by 3.85 kW. At an added 550 Pa per path the unit exceeds its 243 Pa break-even allowance. Evaluate a low-resistance bypass that preserves outdoor airflow.

## Plant Reality

### Heat recovery operates while the cooling bill rises

On a humid day the recovery unit substantially reduces the outdoor-air enthalpy. Later the outdoor air approaches indoor conditions and the fans still work across a dirty core. The control sequence enables recovery whenever outdoor dry-bulb temperature is higher than room temperature.

The device transfers both sensible heat and moisture. The coil sees the enthalpy difference times dry-air mass flow. Only a fraction of this thermal saving becomes avoided compressor electricity. Supply and exhaust fans each consume power to overcome their own incremental pressure loss.

Reconcile the field readings · Case B

### Cooling load avoided

This total should equal the sensible and moisture contributions together.

$$
Q_r=\dot m\cdot \left(h_o-h_x\right)
$$

$$
Q_r\approx 4\times \left(55.22542-51.4141\right)
$$

$$
Q_r\approx 15.24528\,\text{kW}
$$

### Compressor power avoided

Assume unchanged final air state and constant marginal cooling performance.

$$
P_c=\frac{Q_r}{C}
$$

$$
P_c\approx \frac{15.24528}{5}
$$

$$
P_c\approx 3.0490561\,\text{kW}
$$

### Added fan input

Both paths have the same added pressure. Assume 1.16 kg of dry air per m³ and convert W to kW.

$$
P_f=\frac{2\cdot \dot m\cdot \Delta p}{1.16\cdot \eta_f\cdot 1000}
$$

$$
P_f\approx \frac{2\times 4\times 550}{1.16\times 0.55\times 1000}
$$

$$
P_f\approx 6.8965517\,\text{kW}
$$

### Net electricity reduction

Deduct incremental fan power from compressor savings. Negative means recovery increases electricity use.

$$
P_n=P_c-P_f
$$

$$
P_n\approx 3.0490561-6.8965517
$$

$$
P_n\approx -3.8474956\,\text{kW}
$$

### What to measure

Measure dry-bulb and humidity at both connections of the outdoor-air path, record pressure drop on each fan and verify equal delivered outdoor flow. A badly located humidity sensor can reverse a near-zero enthalpy difference. Check condensate and bypass leakage before assigning a latent credit.

### Operating decision

The mild case avoids about 3.05 kW of compressor work but incurs 6.90 kW of fan demand. Investigate a bypass with a suitable deadband, subject to required ventilation, humidity control and freeze protection. Confirm the bypass really removes the incremental pressure loss.

## Lab

Balance sensible and latent conditioning against fan work while preserving the outdoor-air service.

Require a nonnegative net electrical benefit while holding outdoor air service fixed.

Submit an air-side energy budget and identify operating hours that justify bypass.

## Check your reasoning

### Can this demonstrate moisture transfer?

Two humidity probes differ by 0.7 g/kg when placed together. A run at 4 kg/s reports a 0.65 g/kg reduction.

The indicated transfer is 2.6 g/s. The relative offset corresponds to 2.8 g/s. Without a correction and uncertainty bound, even the direction is unresolved. Compare the probes against a common reference before assigning savings.

### What fan input must be offset?

The exhaust side loses 400 Pa while the supply side loses 200 Pa. Each fan moves 3 m³/s at 60% efficiency.

Sum the pressure work on each path. The electrical input is 3 times 600 divided by 0.60, or 3,000 W. At COP 4, the coil must shed more than 12 kW for net benefit.

### What change in recovery is attributable to flow alone?

A supply fan slows and outdoor flow falls from 4 to 3 kg/s. Each kilogram still receives 15 kJ of recovery.

The duty falls from 60 to 45 kW. The 15 kW difference follows directly from reduced throughput. Verify required outdoor delivery and compare both modes at equal service before assigning any electricity benefit.

### Do the compressor savings still cover both fans on a less humid day?

Start from case A. Set Outdoor humidity ratio = 12.5 g/kg dry air, Added pressure per air path = 350 Pa. Require a nonnegative net electrical benefit while holding outdoor air service fixed.

### Supply after recovery

Exhaust air enters at 24 °C. A sensible exchanger removes a fraction of the dry-bulb difference.

$$
T_x=T_o-\varepsilon_s\cdot \left(T_o-24\right)
$$

$$
T_x\approx 32-0.7\times \left(32-24\right)
$$

$$
T_x\approx 26.4\,\text{°C}
$$

### Supply humidity ratio after recovery

Exhaust contains 10 g of vapour per kilogram of dry air. Apply moisture effectiveness separately.

$$
w_x=w_o-\varepsilon_l\cdot \left(w_o-10\right)
$$

$$
w_x\approx 12.5-0.65\times \left(12.5-10\right)
$$

$$
w_x\approx 10.875\,\text{g/kg dry air}
$$

### Outdoor enthalpy

With temperature in °C use heat capacities 1.006 and 1.86 kJ/(kg K) and 2,501 kJ/kg latent reference. Convert g to kg.

$$
h_o=1.006\cdot T_o+\frac{w_o\cdot \left(2501+1.86\cdot T_o\right)}{1000}
$$

$$
h_o\approx 1.006\times 32+\frac{12.5\times \left(2501+1.86\times 32\right)}{1000}
$$

$$
h_o\approx 64.1985\,\text{kJ/kg dry air}
$$

### Leaving enthalpy

Use the same reference state for the new temperature and moisture content.

$$
h_x=1.006\cdot T_x+\frac{w_x\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

$$
h_x\approx 1.006\times 26.4+\frac{10.875\times \left(2501+1.86\times 26.4\right)}{1000}
$$

$$
h_x\approx 54.290781\,\text{kJ/kg dry air}
$$

### Cooling load avoided

This total should equal the sensible and moisture contributions together.

$$
Q_r=\dot m\cdot \left(h_o-h_x\right)
$$

$$
Q_r\approx 4\times \left(64.1985-54.290781\right)
$$

$$
Q_r\approx 39.630876\,\text{kW}
$$

### Compressor power avoided

Assume unchanged final air state and constant marginal cooling performance.

$$
P_c=\frac{Q_r}{C}
$$

$$
P_c\approx \frac{39.630876}{3.5}
$$

$$
P_c\approx 11.323107\,\text{kW}
$$

### Added fan input

Both paths have the same added pressure. Assume 1.16 kg of dry air per m³ and convert W to kW.

$$
P_f=\frac{2\cdot \dot m\cdot \Delta p}{1.16\cdot \eta_f\cdot 1000}
$$

$$
P_f\approx \frac{2\times 4\times 350}{1.16\times 0.65\times 1000}
$$

$$
P_f\approx 3.7135279\,\text{kW}
$$

### Net electricity reduction

Deduct incremental fan power from compressor savings. Negative means recovery increases electricity use.

$$
P_n=P_c-P_f
$$

$$
P_n\approx 11.323107-3.7135279
$$

$$
P_n\approx 7.6095796\,\text{kW}
$$

Net electricity reduction = 7.60958 kW. Added fan input = 3.71353 kW. The selected test passes. After charging both fans, about 7.61 kW remains. Verify that the measured outdoor airflow and downstream humidity are unchanged before annualizing the result.

### Is the calculated benefit large enough to justify the high-resistance operating mode?

Start from case B. Set Outdoor humidity ratio = 16 g/kg dry air, Added pressure per air path = 775 Pa. Require a nonnegative net electrical benefit while holding outdoor air service fixed.

### Supply after recovery

Exhaust air enters at 24 °C. A sensible exchanger removes a fraction of the dry-bulb difference.

$$
T_x=T_o-\varepsilon_s\cdot \left(T_o-24\right)
$$

$$
T_x\approx 27-0.7\times \left(27-24\right)
$$

$$
T_x\approx 24.9\,\text{°C}
$$

### Supply humidity ratio after recovery

Exhaust contains 10 g of vapour per kilogram of dry air. Apply moisture effectiveness separately.

$$
w_x=w_o-\varepsilon_l\cdot \left(w_o-10\right)
$$

$$
w_x\approx 16-0.65\times \left(16-10\right)
$$

$$
w_x\approx 12.1\,\text{g/kg dry air}
$$

### Outdoor enthalpy

With temperature in °C use heat capacities 1.006 and 1.86 kJ/(kg K) and 2,501 kJ/kg latent reference. Convert g to kg.

$$
h_o=1.006\cdot T_o+\frac{w_o\cdot \left(2501+1.86\cdot T_o\right)}{1000}
$$

$$
h_o\approx 1.006\times 27+\frac{16\times \left(2501+1.86\times 27\right)}{1000}
$$

$$
h_o\approx 67.98152\,\text{kJ/kg dry air}
$$

### Leaving enthalpy

Use the same reference state for the new temperature and moisture content.

$$
h_x=1.006\cdot T_x+\frac{w_x\cdot \left(2501+1.86\cdot T_x\right)}{1000}
$$

$$
h_x\approx 1.006\times 24.9+\frac{12.1\times \left(2501+1.86\times 24.9\right)}{1000}
$$

$$
h_x\approx 55.871899\,\text{kJ/kg dry air}
$$

### Cooling load avoided

This total should equal the sensible and moisture contributions together.

$$
Q_r=\dot m\cdot \left(h_o-h_x\right)
$$

$$
Q_r\approx 4\times \left(67.98152-55.871899\right)
$$

$$
Q_r\approx 48.438482\,\text{kW}
$$

### Compressor power avoided

Assume unchanged final air state and constant marginal cooling performance.

$$
P_c=\frac{Q_r}{C}
$$

$$
P_c\approx \frac{48.438482}{5}
$$

$$
P_c\approx 9.6876965\,\text{kW}
$$

### Added fan input

Both paths have the same added pressure. Assume 1.16 kg of dry air per m³ and convert W to kW.

$$
P_f=\frac{2\cdot \dot m\cdot \Delta p}{1.16\cdot \eta_f\cdot 1000}
$$

$$
P_f\approx \frac{2\times 4\times 775}{1.16\times 0.55\times 1000}
$$

$$
P_f\approx 9.7178683\,\text{kW}
$$

### Net electricity reduction

Deduct incremental fan power from compressor savings. Negative means recovery increases electricity use.

$$
P_n=P_c-P_f
$$

$$
P_n\approx 9.6876965-9.7178683
$$

$$
P_n\approx -0.030171859\,\text{kW}
$$

Net electricity reduction = -0.0301719 kW. Added fan input = 9.71787 kW. The selected test fails. The modeled penalty is only about 30 W. That sign may not be distinguishable from measurement uncertainty. Test the real bypass resistance before changing controls.

**Pitfall** · Use relative humidity difference as a water mass fraction.

Convert temperature, pressure and humidity to humidity ratio at each state. The same relative humidity can accompany very different vapour contents.

**Pitfall** · Credit the entire recovered heat as saved electricity.

Apply the marginal plant COP and deduct incremental fan power at the same flow. High coil savings can coexist with a negative electrical benefit.

**Pitfall** · Assume that bypass always removes the full fan penalty.

Measure the bypass resistance and fan response. A throttling damper can retain much of the original pressure requirement.

### Predict the map trial

Keep all case A settings except Outdoor humidity ratio = 11 g/kg dry air and Added pressure per air path = 850 Pa. How will Net electricity reduction change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Outdoor humidity ratio set to 10 g/kg dry air. Keep the other inputs fixed. Find Net electricity reduction (kW).

1.2 · Use case A with Outdoor humidity ratio set to 12 g/kg dry air. Keep the other inputs fixed. Find Net electricity reduction (kW).

1.3 · Use case A with Outdoor humidity ratio set to 14 g/kg dry air. Keep the other inputs fixed. Find Net electricity reduction (kW).

1.4 · Use case A with Outdoor humidity ratio set to 15.5 g/kg dry air. Keep the other inputs fixed. Find Net electricity reduction (kW).

1.5 · Use case A with Outdoor humidity ratio set to 17.5 g/kg dry air. Keep the other inputs fixed. Find Net electricity reduction (kW).

## Practice 2

2.1 · Use case B with Added pressure per air path set to 50 Pa. Keep the other inputs fixed. Find Added fan input (kW).

2.2 · Use case B with Added pressure per air path set to 275 Pa. Keep the other inputs fixed. Find Added fan input (kW).

2.3 · Use case B with Added pressure per air path set to 500 Pa. Keep the other inputs fixed. Find Added fan input (kW).

2.4 · Use case B with Added pressure per air path set to 775 Pa. Keep the other inputs fixed. Find Added fan input (kW).

2.5 · Use case B with Added pressure per air path set to 1000 Pa. Keep the other inputs fixed. Find Added fan input (kW).

## Knowledge check

1. What is conserved across the ideal supply path of a moisture exchanger?

- A. Total moist-air mass flow
- B. Dry-air mass flow
- C. Air volume at all temperatures
- D. Relative humidity

2. On a chart with dry-bulb temperature on the horizontal axis and humidity ratio on the vertical axis, how does purely sensible cooling appear?

- A. Horizontal motion toward lower temperature
- B. Vertical movement at fixed temperature
- C. No displacement
- D. Motion along saturation at all times

3. What reduces the electrical value of a fixed cooling reduction?

- A. Higher outdoor vapour pressure at fixed exhaust state
- B. Higher marginal cooling COP
- C. Lower fan pressure penalty
- D. Higher motor efficiency

4. Why monitor airflow through the recovery core during winter?

- A. Heating always removes all water
- B. Air density stays exactly fixed
- C. A bypass always passes design flow
- D. Frost can increase resistance and disturb flow balance

5. Given Outdoor dry-bulb temperature = 33 °C, Outdoor humidity ratio = 12.5 g/kg dry air, find Outdoor enthalpy.

- A. 37.65926 kJ/kg dry air
- B. 35.76038 kJ/kg dry air
- C. 65.22775 kJ/kg dry air
- D. 32.06023 kJ/kg dry air

6. Given Balanced dry-air mass flow per path = 2 kg/s, Outdoor humidity ratio = 15 g/kg dry air, Supply humidity ratio after recovery = 14.5 g/kg dry air, Supply after recovery = 26 °C, find Moisture contribution.

- A. 2.54936 kW
- B. 10.19744 kW
- C. 1.27468 kW
- D. 2.45264 kW

7. Given Balanced dry-air mass flow per path = 6.75 kg/s, Added pressure per air path = 500 Pa, Fan and motor efficiency = 0.5, find Added fan input.

- A. 2.909483 kW
- B. 5.818966 kW
- C. 1.724138 kW
- D. 11.63793 kW

8. Given Compressor power avoided = 6.1983973333 kW, Fan and motor efficiency = 0.675, Balanced dry-air mass flow per path = 5.5 kg/s, find Break-even pressure per path.

- A. 327.8933 Pa
- B. 968.3691 Pa
- C. 441.2132 Pa
- D. 13346.7 Pa

## Research extension

Use hourly outdoor states to compare a sensible plate, an enthalpy exchanger and a bypass. Track coil duty, both fans, humidity, frost exposure and outdoor delivery. Report operating hours when a temperature-only controller selects a more expensive mode.

## References

- [ASHRAE Handbook Fundamentals · Psychrometrics, SI edition](https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx)
- [US Department of Energy · Ventilation guide](https://www1.eere.energy.gov/buildings/publications/pdfs/building_america/ventilation_guide.pdf)

# EEC13 · Chillers and heat-pump controls

## Why does a good compressor give poor seasonal performance?

- Construct reversible and operating COP estimates from refrigerant temperatures.
- Separate the effects of supply reset, staging and added auxiliary loads.
- Reconcile backup demand and defrost losses with delivered cold-weather heat.
- Calculate a seasonal performance factor and defend a control sequence at equal service.

## Locate the useful side of the cycle

Refrigerant evaporates at low pressure while absorbing heat from a colder source. A compressor adds work and raises the pressure to the level required for condensation. Heat then flows from condensing refrigerant to the warm water circuit. Throttling returns the fluid to low pressure. During steady operation with negligible heat loss to the surroundings, the condenser rejects the evaporator load plus compressor work. A compressor COP above one is consistent with that balance because the source supplies the remaining heat.

A chiller values the heat removed at the evaporator. A heat pump values the heat delivered at the condenser. On the same cycle and the same compressor boundary, the heating COP exceeds the cooling COP by one. That relation changes if the comparison includes different pumps, heat losses and fans. In a process with simultaneous useful cooling and heating, identify which loads coincide. Crediting all rejected heat as useful while a cooling tower continues to reject a substantial fraction overstates the plant service.

![EEC13 · Chillers and heat-pump controls](EEC13_equipment.svg)

Mild Case A. The heat balance is 54.63 + 35.37 = 90 kW. The plant meter sees 40.37 kW once circulation is included.

## Find the actual temperature lift

Starting with 50 °C leaving water, allow a finite temperature difference through the condenser wall and water film. In the teaching case the refrigerant condenses at 55 °C. On the source side it evaporates at 3 °C. The cycle therefore spans 52 K. Inserting the leaving water temperature and ambient air temperature directly into a reversible formula removes the finite differences needed to transfer heat. It makes the ideal benchmark appear easier to approach than it is.

Lowering supply water temperature reduces required condensing pressure. That can reduce compressor power for the same heat duty. Check the terminal before claiming that duty. A coil with fixed conductance delivers less heat when its mean water temperature approaches room temperature. It might need more water flow, more fan speed or additional surface area. Door position, valve travel and the most demanding occupied zone provide practical evidence of whether the reset is feasible. A cooler supply accompanied by a colder building has changed the service.

![EEC13 · Chillers and heat-pump controls](EEC13_detail.svg)

Compare 3,000 mild hours and 1,000 cold hours at the same 510 MWh heat delivery. Input rises from 284.24 to 304.84 MWh.

## Decide how many modules should run

With a 90 kW useful load and one 150 kW module available, the enabled capacity operates at 60%. With two equally loaded modules the corresponding fraction is 30%. If each machine must cycle below its stable operating range, startup transients and idle consumption consume an increasing share of input. The lesson uses a smooth curve to expose this mechanism. A variable-speed machine with favourable part-load performance can have a different optimum, so fit the curve to measured points before using it in a controller.

An additional enabled module may also bring another distribution pump, compressor heater or source fan into operation. Compare the sum of all coincident inputs for each permissible staging state. A minimum run time and a margin between the stage-up and stage-down thresholds can prevent repeated transitions around a crossover. A duty-sharing objective, such as equalizing running hours, may shift dispatch away from the electrical optimum. State the operational priority explicitly.

The enabled fraction is a screening input. Half corresponds to one whole module and unity to two. Intermediate settings represent an equivalent capacity for studying the sensitivity of the curve. If the plant alternates between one and two enabled modules, integrate the electrical input of each actual state over its own duration. A nonlinear power curve evaluated at average enabled capacity will generally predict a different result.

![EEC13 · Chillers and heat-pump controls](EEC13_study.svg)

Vary Mild-bin supply water temperature with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points.

## Account for cold capacity and defrost separately

At colder outdoor conditions the source temperature falls while buildings often require hotter water. Both changes increase temperature lift. At the same time the available heating capacity can drop. The heating output required from the backup system depends on available capacity, while the compressor electricity required for the portion supplied by the heat pump depends on its operating COP. A COP curve alone cannot identify the electrical peak.

Frost can accumulate on a cold outdoor coil when moisture freezes on its surface. Defrost can interrupt delivery and consume electricity. The model removes the interrupted fraction of heating capacity and adds a separate electrical demand during those periods. A reversing cycle can also withdraw heat from the water loop. Metering an actual plant requires integration of signed water-side heat through those intervals. If a manufacturer's rating already averages over defrost, applying another interruption factor for the same conditions counts the penalty twice.

![Lift and auxiliary load act together](EEC13_principle.svg)

**Figure 4 · Lift and auxiliary load act together.** Seasonal plant performance factor falls by 0.12124 from A to B. The last column gives B minus A. Differences use unrounded values.

## Add up the hours at the utility meter

The mild bin lasts three times as long as the cold bin, yet in the first case the cold hours consume more electricity than the mild hours. The combination of more required heat, poorer conversion and direct resistance backup concentrates consumption into the shorter bin. An arithmetic average of two compressor COPs misses all three effects. Accumulate purchased electrical energy and useful heating separately, then divide their totals. Calibrate against a boundary that includes backup, pumps and controls.

For a water loop, measure flow and the matched supply and return temperature difference. Convert to heat using fluid properties at the relevant glycol concentration and temperature. A sensor offset of 0.2 K has a much larger relative effect at a 2 K loop difference than at a 10 K difference. High recirculation can therefore degrade both pumping efficiency and measurement quality. Keep timestamps aligned when buffer charge and discharge shift the useful output relative to electrical input.

![What drives seasonal performance?](EEC13_decision.svg)

**Figure 5 · What drives seasonal performance?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Target a whole-system seasonal factor of at least 1.75 under the specified two bins.

![Operating map · Seasonal plant performance factor](EEC13_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Mild-bin supply water temperature and vertically for Mild-bin pump and fan load. Target a whole-system seasonal factor of at least 1.75 under the specified two bins. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Transfer the decision to chilled water

In a chiller plant, raising the chilled-water supply temperature usually permits higher evaporating pressure and lower lift. The same change can reduce dehumidification and require more air delivery. A lower condenser water setpoint may save compressor energy while increasing tower fan electricity. Count those interactions across the same operating window and keep the most demanding coil and humidity condition in the control test.

For either plant, make a table of allowable operating combinations by source condition and load. Compare at matched service, remove combinations violating flow, humidity or equipment limits, and retain the lowest measured total input with adequate operating reserve. Validate selected transitions on independent hours. If improved mild-weather COP is accompanied by higher seasonal consumption, isolate the contributions from source weather, enabled capacity, pump input and backup before assigning a cause. The example’s two cases deliberately change more than one control at once.

Consider a mild day with the same 90 kW load and one module operating. Holding the original 5 kW auxiliaries while resetting supply to 40 °C raises the model compressor COP to about 3.05. The resulting plant input is about 34.5 kW. Comparing this intermediate case with both worked examples isolates the potential of reset from the penalty of staging and circulation. The test is meaningful only if the same terminal heat output remains achievable throughout each occupied zone and over every required operating interval.

## Scope

The two-bin model uses teaching compressor curves and fixed capacity allowances. Only the 0.5 and 1 staging settings represent whole identical modules. Intermediate values screen equivalent available capacity. The cold bin assumes full-load running COP, a buffer for short interruptions and no heat extracted from the load during defrost. Validate actual unit maps, minimum flow, terminal delivery, defrost and peak electrical capacity separately.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $T_s$ | Mild-bin supply water temperature | °C | supply |
| $P_a$ | Mild-bin pump and fan load | kW | pumps |
| $Q_m$ | Mild-bin useful heat demand | kW | load |
| $Q_w$ | Cold-bin useful heat demand | kW | cold |
| $\phi$ | Fraction of reversible heating COP | 1 | factor |
| $f$ | Cold-bin defrost time fraction | 1 | defrost |
| $a$ | Mild-bin fraction of two modules enabled | 1 | staging |
| $C_*$ | Mild reversible heating COP | 1 | ideal |
| $r$ | Mild fraction of enabled capacity | 1 | ratio |
| $C_m$ | Mild operating COP | 1 | mildcop |
| $P_m$ | Mild plant electricity demand | kW | mild |
| $C_w$ | Cold running COP | 1 | coldcop |
| $Q_h$ | Average cold heat-pump delivery | kW | useful |
| $Q_b$ | Resistance heater duty | kW | backup |
| $P_w$ | Cold plant electricity demand | kW | winter |
| $E$ | Seasonal electricity | MWh | energy |
| $H$ | Seasonal useful heating | MWh | output |
| $S$ | Seasonal plant performance factor | 1 | spf |
| $F_b$ | Backup share of seasonal heat | % | share |

Temperature lift in kelvins is numerically equal to a Celsius difference. The absolute temperature in the numerator must include 273.15.

$$
C_*=\frac{T_s+5+273.15}{T_s+5-3}
$$

Condensation is 5 K above leaving water and evaporation is at 3 °C. Convert absolute temperature to kelvin.

$$
r=\frac{Q_m}{300\cdot a}
$$

Two equal 150 kW modules provide 300 kW at full availability. Intermediate settings represent equivalent enabled capacity.

$$
C_m=C_*\cdot \phi\cdot \left(1-0.25\cdot {\left(1-r\right)}^{2}\right)
$$

Apply a teaching part-load curve whose loss grows quadratically as the enabled plant unloads.

$$
P_m=\frac{Q_m}{C_m}+P_a
$$

Include the full plant auxiliary demand during each mild hour.

$$
C_w=\frac{\phi\cdot \left(55+5+273.15\right)}{55+5+15}
$$

Cold water supply remains 55 °C. Condensation occurs at 60 °C and evaporation at minus 15 °C.

$$
Q_h=\min\left(Q_w,220\cdot \left(1-f\right)\right)
$$

Two modules together can deliver 220 kW in heating mode during the cold bin. Defrost interrupts useful delivery.

$$
Q_b=Q_w-Q_h
$$

Resistance heat makes up every remaining kilowatt at unit efficiency.

$$
P_w=\frac{Q_h}{C_w}+Q_b+12+30\cdot f
$$

Include 12 kW continuous auxiliaries and 30 kW during defrost. Assume buffer smoothing without extraction from the load during defrost.

$$
E=\frac{P_m\cdot 3000+P_w\cdot 1000}{1000}
$$

Combine 3,000 mild hours with 1,000 cold hours and convert kWh to MWh.

$$
H=\frac{Q_m\cdot 3000+Q_w\cdot 1000}{1000}
$$

Use identical hours and include heat supplied by the backup system.

$$
S=\frac{H}{E}
$$

Divide useful heat by all purchased electricity at the same boundary.

$$
F_b=\frac{100\cdot \frac{Q_b\cdot 1000}{1000}}{H}
$$

Multiply backup power by 1,000 cold hours and divide by 1,000 kWh per MWh. In case A this turns 42 kW into 42 MWh. Divide by 510 MWh of seasonal heat and multiply by 100.

## Derivation

### Express the reversible ceiling

Reversible exchange satisfies $Q_H/T_H=Q_L/T_L$ on an absolute scale. With $W=Q_H-Q_L$, substitution gives $Q_H/W=T_H/(T_H-T_L)$. Replace the numerator by the absolute evaporator temperature for cooling. A temperature difference may use K or °C increments.

### Recover the cold-bin balance

A machine delivering K kW for fraction $1-f$ of each interval can supply at most $K(1-f)$ kW on average. Set $Q_h=\min(Q_w,K(1-f))$. Then $P_w=Q_h/C_w+(Q_w-Q_h)+P_{\rm aux}+fP_{\rm def}$ for unit resistance efficiency and separate defrost input.

### Relate performance to the load distribution

Write input in each bin as $E_i=H_i/S_i$, where each bin factor includes all plant loads. Then $1/S=\sum_i(H_i/\sum_j H_j)/S_i$. The inverse seasonal factor is a heat-weighted average of the inverse bin factors.

## Go deeper

### Quantify the auxiliary allowance

At fixed duty, equal plant power requires $P_{a,2}-P_{a,1}=Q(1/C_1-1/C_2)$. With the two mild COPs the allowed increase is about 3.13 kW. The observed increase is 10 kW. Reset with unchanged auxiliary power deserves a separate comparison.

### Size a short-duration buffer

A 10-minute interruption while 198 kW would otherwise be supplied requires 33 kWh of usable heat if the backup continues to provide the other 42 kW. At 1.16 kWh per cubic metre per kelvin and a 5 K usable change, the ideal water volume is 5.69 m³. Test stratification and recharge time before crediting it.

### Include reverse-cycle heat withdrawal

For a 40 kW withdrawal from the load during 10% defrost time, average net machine heat falls by another 4 kW. If the compressor still delivers 198 kW averaged over the hour before that withdrawal, keep its heating input unchanged. The resistance requirement rises from 42 to 46 kW and the defrost electrical term remains separate.

## Single module at mild load

Compare useful seasonal heat with all plant electricity when one module runs in mild weather and both run in winter.

- Mild-bin supply water temperature  $T_s=50\,\text{°C}$
- Mild-bin pump and fan load  $P_a=5\,\text{kW}$
- Mild-bin useful heat demand  $Q_m=90\,\text{kW}$
- Cold-bin useful heat demand  $Q_w=240\,\text{kW}$
- Fraction of reversible heating COP  $\phi=0.42$
- Cold-bin defrost time fraction  $f=0.1$
- Mild-bin fraction of two modules enabled  $a=0.5$

### Mild reversible heating COP

Condensation is 5 K above leaving water and evaporation is at 3 °C. Convert absolute temperature to kelvin.

$$
C_*=\frac{T_s+5+273.15}{T_s+5-3}
$$

$$
C_*\approx \frac{50+5+273.15}{50+5-3}
$$

$$
C_*\approx 6.3105769
$$

### Mild fraction of enabled capacity

Two equal 150 kW modules provide 300 kW at full availability. Intermediate settings represent equivalent enabled capacity.

$$
r=\frac{Q_m}{300\cdot a}
$$

$$
r\approx \frac{90}{300\times 0.5}
$$

$$
r\approx 0.6
$$

### Mild operating COP

Apply a teaching part-load curve whose loss grows quadratically as the enabled plant unloads.

$$
C_m=C_*\cdot \phi\cdot \left(1-0.25\cdot {\left(1-r\right)}^{2}\right)
$$

$$
C_m\approx 6.3105769\times 0.42\times \left(1-0.25\times {\left(1-0.6\right)}^{2}\right)
$$

$$
C_m\approx 2.5444246
$$

### Mild plant electricity demand

Include the full plant auxiliary demand during each mild hour.

$$
P_m=\frac{Q_m}{C_m}+P_a
$$

$$
P_m\approx \frac{90}{2.5444246}+5
$$

$$
P_m\approx 40.371455\,\text{kW}
$$

### Cold running COP

Cold water supply remains 55 °C. Condensation occurs at 60 °C and evaporation at minus 15 °C.

$$
C_w=\frac{\phi\cdot \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx \frac{0.42\times \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx 1.86564
$$

### Average cold heat-pump delivery

Two modules together can deliver 220 kW in heating mode during the cold bin. Defrost interrupts useful delivery.

$$
Q_h=\min\left(Q_w,220\cdot \left(1-f\right)\right)
$$

$$
Q_h\approx \min\left(240,220\times \left(1-0.1\right)\right)
$$

$$
Q_h\approx 198\,\text{kW}
$$

### Resistance heater duty

Resistance heat makes up every remaining kilowatt at unit efficiency.

$$
Q_b=Q_w-Q_h
$$

$$
Q_b\approx 240-198
$$

$$
Q_b\approx 42\,\text{kW}
$$

### Cold plant electricity demand

Include 12 kW continuous auxiliaries and 30 kW during defrost. Assume buffer smoothing without extraction from the load during defrost.

$$
P_w=\frac{Q_h}{C_w}+Q_b+12+30\cdot f
$$

$$
P_w\approx \frac{198}{1.86564}+42+12+30\times 0.1
$$

$$
P_w\approx 163.1298\,\text{kW}
$$

### Seasonal electricity

Combine 3,000 mild hours with 1,000 cold hours and convert kWh to MWh.

$$
E=\frac{P_m\cdot 3000+P_w\cdot 1000}{1000}
$$

$$
E\approx \frac{40.371455\times 3000+163.1298\times 1000}{1000}
$$

$$
E\approx 284.24416\,\text{MWh}
$$

### Seasonal useful heating

Use identical hours and include heat supplied by the backup system.

$$
H=\frac{Q_m\cdot 3000+Q_w\cdot 1000}{1000}
$$

$$
H\approx \frac{90\times 3000+240\times 1000}{1000}
$$

$$
H\approx 510\,\text{MWh}
$$

### Seasonal plant performance factor

Divide useful heat by all purchased electricity at the same boundary.

$$
S=\frac{H}{E}
$$

$$
S\approx \frac{510}{284.24416}
$$

$$
S\approx 1.7942321
$$

### Backup share of seasonal heat

Multiply backup power by 1,000 cold hours and divide by 1,000 kWh per MWh. In case A this turns 42 kW into 42 MWh. Divide by 510 MWh of seasonal heat and multiply by 100.

$$
F_b=\frac{100\cdot \frac{Q_b\cdot 1000}{1000}}{H}
$$

$$
F_b\approx \frac{100\times \frac{42\times 1000}{1000}}{510}
$$

$$
F_b\approx 8.2352941\,\text{\%}
$$

The mild plant draws 40.37 kW. The cold plant needs 42 kW of backup heat and draws 163.13 kW in total. Seasonal performance falls to 1.79 even with a mild compressor COP of 2.54.

## Lower temperature with both modules enabled

Reduce mild supply by 10 K, enable both modules and allow the distribution draw to rise. Assume the terminals still deliver the same heat.

- Mild-bin supply water temperature  $T_s=40\,\text{°C}$
- Mild-bin pump and fan load  $P_a=15\,\text{kW}$
- Mild-bin useful heat demand  $Q_m=90\,\text{kW}$
- Cold-bin useful heat demand  $Q_w=240\,\text{kW}$
- Fraction of reversible heating COP  $\phi=0.42$
- Cold-bin defrost time fraction  $f=0.1$
- Mild-bin fraction of two modules enabled  $a=1$

### Mild reversible heating COP

Condensation is 5 K above leaving water and evaporation is at 3 °C. Convert absolute temperature to kelvin.

$$
C_*=\frac{T_s+5+273.15}{T_s+5-3}
$$

$$
C_*\approx \frac{40+5+273.15}{40+5-3}
$$

$$
C_*\approx 7.575
$$

### Mild fraction of enabled capacity

Two equal 150 kW modules provide 300 kW at full availability. Intermediate settings represent equivalent enabled capacity.

$$
r=\frac{Q_m}{300\cdot a}
$$

$$
r\approx \frac{90}{300\times 1}
$$

$$
r\approx 0.3
$$

### Mild operating COP

Apply a teaching part-load curve whose loss grows quadratically as the enabled plant unloads.

$$
C_m=C_*\cdot \phi\cdot \left(1-0.25\cdot {\left(1-r\right)}^{2}\right)
$$

$$
C_m\approx 7.575\times 0.42\times \left(1-0.25\times {\left(1-0.3\right)}^{2}\right)
$$

$$
C_m\approx 2.7917662
$$

### Mild plant electricity demand

Include the full plant auxiliary demand during each mild hour.

$$
P_m=\frac{Q_m}{C_m}+P_a
$$

$$
P_m\approx \frac{90}{2.7917662}+15
$$

$$
P_m\approx 47.237656\,\text{kW}
$$

### Cold running COP

Cold water supply remains 55 °C. Condensation occurs at 60 °C and evaporation at minus 15 °C.

$$
C_w=\frac{\phi\cdot \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx \frac{0.42\times \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx 1.86564
$$

### Average cold heat-pump delivery

Two modules together can deliver 220 kW in heating mode during the cold bin. Defrost interrupts useful delivery.

$$
Q_h=\min\left(Q_w,220\cdot \left(1-f\right)\right)
$$

$$
Q_h\approx \min\left(240,220\times \left(1-0.1\right)\right)
$$

$$
Q_h\approx 198\,\text{kW}
$$

### Resistance heater duty

Resistance heat makes up every remaining kilowatt at unit efficiency.

$$
Q_b=Q_w-Q_h
$$

$$
Q_b\approx 240-198
$$

$$
Q_b\approx 42\,\text{kW}
$$

### Cold plant electricity demand

Include 12 kW continuous auxiliaries and 30 kW during defrost. Assume buffer smoothing without extraction from the load during defrost.

$$
P_w=\frac{Q_h}{C_w}+Q_b+12+30\cdot f
$$

$$
P_w\approx \frac{198}{1.86564}+42+12+30\times 0.1
$$

$$
P_w\approx 163.1298\,\text{kW}
$$

### Seasonal electricity

Combine 3,000 mild hours with 1,000 cold hours and convert kWh to MWh.

$$
E=\frac{P_m\cdot 3000+P_w\cdot 1000}{1000}
$$

$$
E\approx \frac{47.237656\times 3000+163.1298\times 1000}{1000}
$$

$$
E\approx 304.84277\,\text{MWh}
$$

### Seasonal useful heating

Use identical hours and include heat supplied by the backup system.

$$
H=\frac{Q_m\cdot 3000+Q_w\cdot 1000}{1000}
$$

$$
H\approx \frac{90\times 3000+240\times 1000}{1000}
$$

$$
H\approx 510\,\text{MWh}
$$

### Seasonal plant performance factor

Divide useful heat by all purchased electricity at the same boundary.

$$
S=\frac{H}{E}
$$

$$
S\approx \frac{510}{304.84277}
$$

$$
S\approx 1.6729936
$$

### Backup share of seasonal heat

Multiply backup power by 1,000 cold hours and divide by 1,000 kWh per MWh. In case A this turns 42 kW into 42 MWh. Divide by 510 MWh of seasonal heat and multiply by 100.

$$
F_b=\frac{100\cdot \frac{Q_b\cdot 1000}{1000}}{H}
$$

$$
F_b\approx \frac{100\times \frac{42\times 1000}{1000}}{510}
$$

$$
F_b\approx 8.2352941\,\text{\%}
$$

The mild compressor COP improves to 2.79, but plant power rises to 47.24 kW. Seasonal electricity increases by 20.60 MWh and performance falls to 1.67. Test reset alone before adding a second module and extra circulation.

## Plant Reality

### Water reset improves the compressor and hurts the plant

A heat-pump plant lowers its mild-weather supply temperature. Compressor performance improves but more machines and pumps remain enabled. The winter peak still requires resistance support. An efficiency dashboard tracks only compressor kW and therefore recommends the wrong sequence.

Temperature lift sets an upper bound on COP. Staging changes the part-load ratio, while circulation changes the denominator of the plant performance factor. During cold hours, defrost also removes available heating capacity. Weight input and output by hours before forming their ratio.

Reconcile the field readings · Case B

### Mild operating COP

Apply a teaching part-load curve whose loss grows quadratically as the enabled plant unloads.

$$
C_m=C_*\cdot \phi\cdot \left(1-0.25\cdot {\left(1-r\right)}^{2}\right)
$$

$$
C_m\approx 7.575\times 0.42\times \left(1-0.25\times {\left(1-0.3\right)}^{2}\right)
$$

$$
C_m\approx 2.7917662
$$

### Mild plant electricity demand

Include the full plant auxiliary demand during each mild hour.

$$
P_m=\frac{Q_m}{C_m}+P_a
$$

$$
P_m\approx \frac{90}{2.7917662}+15
$$

$$
P_m\approx 47.237656\,\text{kW}
$$

### Cold plant electricity demand

Include 12 kW continuous auxiliaries and 30 kW during defrost. Assume buffer smoothing without extraction from the load during defrost.

$$
P_w=\frac{Q_h}{C_w}+Q_b+12+30\cdot f
$$

$$
P_w\approx \frac{198}{1.86564}+42+12+30\times 0.1
$$

$$
P_w\approx 163.1298\,\text{kW}
$$

### Seasonal plant performance factor

Divide useful heat by all purchased electricity at the same boundary.

$$
S=\frac{H}{E}
$$

$$
S\approx \frac{510}{304.84277}
$$

$$
S\approx 1.6729936
$$

### What to measure

Trend supply and return temperature, calibrated flow, enabled stages, pump input and backup heat on one interval clock. Review the lowest-temperature emitters to check that the reset preserved service. A rising differential pressure with more pumps enabled suggests a hydraulic control problem.

### Operating decision

The revised mild COP reaches about 2.79 while the seasonal factor falls to 1.67. Separate the reset experiment from the staging change, then test the least auxiliary demand compatible with required flow. Confirm cold-bin performance with a separate holdout week.

## Lab

Relate temperature lift to whole-plant performance across changing load and auxiliary demand.

Target a whole-system seasonal factor of at least 1.75 under the specified two bins.

Specify a control sequence and name the trend that would disprove its benefit.

## Check your reasoning

### How much useful cooling can be claimed if only 60 kW of evaporator duty serves a process?

A heat pump supplies 150 kW at the condenser using 50 kW of compressor input. Other losses are negligible.

Evaporator heat is 150 minus 50, or 100 kW. Only 60 kW displaces process cooling. The other 40 kW comes from another source. Report heating COP 3 and useful process cooling of 60 kW separately.

### Does a constant 90 kW load comparison still hold?

A zone coil delivers 90 kW at a 15 K mean driving difference. Reset leaves 12 K at unchanged conductance.

Effective conductance is 90 divided by 15, or 6 kW/K. Available duty falls to 72 kW. Restoring 90 kW requires 7.5 kW/K, a 25% increase in effective conductance. Include the cost of achieving it.

### What is the annual effect over 2,000 matched hours?

A chiller reset reduces compressor draw from 110 to 96 kW. Air-handling fan power rises from 28 to 46 kW.

Total power rises from 138 to 142 kW. The added 4 kW over 2,000 hours costs 8 MWh. Reject this setting unless another measured service benefit warrants it.

### Does a 41 °C reset preserve seasonal performance after circulation losses?

Start from case A. Set Mild-bin supply water temperature = 41 °C, Mild-bin pump and fan load = 11 kW. Target a whole-system seasonal factor of at least 1.75 under the specified two bins.

### Mild reversible heating COP

Condensation is 5 K above leaving water and evaporation is at 3 °C. Convert absolute temperature to kelvin.

$$
C_*=\frac{T_s+5+273.15}{T_s+5-3}
$$

$$
C_*\approx \frac{41+5+273.15}{41+5-3}
$$

$$
C_*\approx 7.422093
$$

### Mild fraction of enabled capacity

Two equal 150 kW modules provide 300 kW at full availability. Intermediate settings represent equivalent enabled capacity.

$$
r=\frac{Q_m}{300\cdot a}
$$

$$
r\approx \frac{90}{300\times 0.5}
$$

$$
r\approx 0.6
$$

### Mild operating COP

Apply a teaching part-load curve whose loss grows quadratically as the enabled plant unloads.

$$
C_m=C_*\cdot \phi\cdot \left(1-0.25\cdot {\left(1-r\right)}^{2}\right)
$$

$$
C_m\approx 7.422093\times 0.42\times \left(1-0.25\times {\left(1-0.6\right)}^{2}\right)
$$

$$
C_m\approx 2.9925879
$$

### Mild plant electricity demand

Include the full plant auxiliary demand during each mild hour.

$$
P_m=\frac{Q_m}{C_m}+P_a
$$

$$
P_m\approx \frac{90}{2.9925879}+11
$$

$$
P_m\approx 41.074305\,\text{kW}
$$

### Cold running COP

Cold water supply remains 55 °C. Condensation occurs at 60 °C and evaporation at minus 15 °C.

$$
C_w=\frac{\phi\cdot \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx \frac{0.42\times \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx 1.86564
$$

### Average cold heat-pump delivery

Two modules together can deliver 220 kW in heating mode during the cold bin. Defrost interrupts useful delivery.

$$
Q_h=\min\left(Q_w,220\cdot \left(1-f\right)\right)
$$

$$
Q_h\approx \min\left(240,220\times \left(1-0.1\right)\right)
$$

$$
Q_h\approx 198\,\text{kW}
$$

### Resistance heater duty

Resistance heat makes up every remaining kilowatt at unit efficiency.

$$
Q_b=Q_w-Q_h
$$

$$
Q_b\approx 240-198
$$

$$
Q_b\approx 42\,\text{kW}
$$

### Cold plant electricity demand

Include 12 kW continuous auxiliaries and 30 kW during defrost. Assume buffer smoothing without extraction from the load during defrost.

$$
P_w=\frac{Q_h}{C_w}+Q_b+12+30\cdot f
$$

$$
P_w\approx \frac{198}{1.86564}+42+12+30\times 0.1
$$

$$
P_w\approx 163.1298\,\text{kW}
$$

### Seasonal electricity

Combine 3,000 mild hours with 1,000 cold hours and convert kWh to MWh.

$$
E=\frac{P_m\cdot 3000+P_w\cdot 1000}{1000}
$$

$$
E\approx \frac{41.074305\times 3000+163.1298\times 1000}{1000}
$$

$$
E\approx 286.35271\,\text{MWh}
$$

### Seasonal useful heating

Use identical hours and include heat supplied by the backup system.

$$
H=\frac{Q_m\cdot 3000+Q_w\cdot 1000}{1000}
$$

$$
H\approx \frac{90\times 3000+240\times 1000}{1000}
$$

$$
H\approx 510\,\text{MWh}
$$

### Seasonal plant performance factor

Divide useful heat by all purchased electricity at the same boundary.

$$
S=\frac{H}{E}
$$

$$
S\approx \frac{510}{286.35271}
$$

$$
S\approx 1.7810203
$$

Seasonal plant performance factor = 1.78102. Mild plant electricity demand = 41.0743 kW. The selected test passes. The seasonal factor exceeds 1.75 by about 0.031. Confirm the terminal coils can still provide the required heat at 41 °C before crediting the reset.

### How do two enabled modules and 23 kW of mild-weather auxiliaries affect seasonal performance?

Start from case B. Set Mild-bin supply water temperature = 50 °C, Mild-bin pump and fan load = 23 kW. Target a whole-system seasonal factor of at least 1.75 under the specified two bins.

### Mild reversible heating COP

Condensation is 5 K above leaving water and evaporation is at 3 °C. Convert absolute temperature to kelvin.

$$
C_*=\frac{T_s+5+273.15}{T_s+5-3}
$$

$$
C_*\approx \frac{50+5+273.15}{50+5-3}
$$

$$
C_*\approx 6.3105769
$$

### Mild fraction of enabled capacity

Two equal 150 kW modules provide 300 kW at full availability. Intermediate settings represent equivalent enabled capacity.

$$
r=\frac{Q_m}{300\cdot a}
$$

$$
r\approx \frac{90}{300\times 1}
$$

$$
r\approx 0.3
$$

### Mild operating COP

Apply a teaching part-load curve whose loss grows quadratically as the enabled plant unloads.

$$
C_m=C_*\cdot \phi\cdot \left(1-0.25\cdot {\left(1-r\right)}^{2}\right)
$$

$$
C_m\approx 6.3105769\times 0.42\times \left(1-0.25\times {\left(1-0.3\right)}^{2}\right)
$$

$$
C_m\approx 2.3257631
$$

### Mild plant electricity demand

Include the full plant auxiliary demand during each mild hour.

$$
P_m=\frac{Q_m}{C_m}+P_a
$$

$$
P_m\approx \frac{90}{2.3257631}+23
$$

$$
P_m\approx 61.696976\,\text{kW}
$$

### Cold running COP

Cold water supply remains 55 °C. Condensation occurs at 60 °C and evaporation at minus 15 °C.

$$
C_w=\frac{\phi\cdot \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx \frac{0.42\times \left(55+5+273.15\right)}{55+5+15}
$$

$$
C_w\approx 1.86564
$$

### Average cold heat-pump delivery

Two modules together can deliver 220 kW in heating mode during the cold bin. Defrost interrupts useful delivery.

$$
Q_h=\min\left(Q_w,220\cdot \left(1-f\right)\right)
$$

$$
Q_h\approx \min\left(240,220\times \left(1-0.1\right)\right)
$$

$$
Q_h\approx 198\,\text{kW}
$$

### Resistance heater duty

Resistance heat makes up every remaining kilowatt at unit efficiency.

$$
Q_b=Q_w-Q_h
$$

$$
Q_b\approx 240-198
$$

$$
Q_b\approx 42\,\text{kW}
$$

### Cold plant electricity demand

Include 12 kW continuous auxiliaries and 30 kW during defrost. Assume buffer smoothing without extraction from the load during defrost.

$$
P_w=\frac{Q_h}{C_w}+Q_b+12+30\cdot f
$$

$$
P_w\approx \frac{198}{1.86564}+42+12+30\times 0.1
$$

$$
P_w\approx 163.1298\,\text{kW}
$$

### Seasonal electricity

Combine 3,000 mild hours with 1,000 cold hours and convert kWh to MWh.

$$
E=\frac{P_m\cdot 3000+P_w\cdot 1000}{1000}
$$

$$
E\approx \frac{61.696976\times 3000+163.1298\times 1000}{1000}
$$

$$
E\approx 348.22073\,\text{MWh}
$$

### Seasonal useful heating

Use identical hours and include heat supplied by the backup system.

$$
H=\frac{Q_m\cdot 3000+Q_w\cdot 1000}{1000}
$$

$$
H\approx \frac{90\times 3000+240\times 1000}{1000}
$$

$$
H\approx 510\,\text{MWh}
$$

### Seasonal plant performance factor

Divide useful heat by all purchased electricity at the same boundary.

$$
S=\frac{H}{E}
$$

$$
S\approx \frac{510}{348.22073}
$$

$$
S\approx 1.4645883
$$

Seasonal plant performance factor = 1.46459. Mild plant electricity demand = 61.697 kW. The selected test fails. A mild plant draw of 61.70 kW persists over 3,000 hours. Reassess staging and circulation together. A change in supply temperature cannot by itself remove the auxiliary penalty.

**Pitfall** · Use water temperature in degrees Celsius as the reversible COP numerator.

Convert the refrigerant temperature to kelvin. A Celsius numerator makes performance depend on the arbitrary temperature reference.

**Pitfall** · Average nameplate COPs across seasons.

Sum heat and electrical energy over matching periods. The coldest bin can dominate annual electricity.

**Pitfall** · Count backup only below a fixed outdoor temperature.

Compare available heat with actual demand and defrost status. Backup can operate during a moderate-weather recovery peak.

### Predict the map trial

Keep all case A settings except Mild-bin supply water temperature = 38 °C and Mild-bin pump and fan load = 26 kW. How will Seasonal plant performance factor change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Mild-bin supply water temperature set to 35 °C. Keep the other inputs fixed. Find Seasonal plant performance factor (1).

1.2 · Use case A with Mild-bin supply water temperature set to 40 °C. Keep the other inputs fixed. Find Seasonal plant performance factor (1).

1.3 · Use case A with Mild-bin supply water temperature set to 45 °C. Keep the other inputs fixed. Find Seasonal plant performance factor (1).

1.4 · Use case A with Mild-bin supply water temperature set to 49 °C. Keep the other inputs fixed. Find Seasonal plant performance factor (1).

1.5 · Use case A with Mild-bin supply water temperature set to 55 °C. Keep the other inputs fixed. Find Seasonal plant performance factor (1).

## Practice 2

2.1 · Use case B with Mild-bin pump and fan load set to 2 kW. Keep the other inputs fixed. Find Mild plant electricity demand (kW).

2.2 · Use case B with Mild-bin pump and fan load set to 9 kW. Keep the other inputs fixed. Find Mild plant electricity demand (kW).

2.3 · Use case B with Mild-bin pump and fan load set to 17 kW. Keep the other inputs fixed. Find Mild plant electricity demand (kW).

2.4 · Use case B with Mild-bin pump and fan load set to 23 kW. Keep the other inputs fixed. Find Mild plant electricity demand (kW).

2.5 · Use case B with Mild-bin pump and fan load set to 30 kW. Keep the other inputs fixed. Find Mild plant electricity demand (kW).

## Knowledge check

1. Which change reduces heating lift when source conditions are fixed?

- A. Higher water setpoint
- B. Lower condensing temperature
- C. Lower evaporating temperature
- D. Greater condenser approach at equal water temperature

2. Why can staging on another module raise plant input?

- A. Both machines may unload and extra pumps may start
- B. The source becomes infinitely cold
- C. Backup heat always stops
- D. Heat demand must double

3. What does a negative water-side heat reading during defrost indicate if sensors are correct?

- A. Heat leaves the water circuit
- B. The meter measured electrical export
- C. Outdoor humidity is zero
- D. The compressor must be off

4. What is the correct seasonal denominator?

- A. Mean compressor nameplate power
- B. Total condenser heat
- C. Only the electricity during occupied hours
- D. Total electricity inside the declared plant boundary

5. Given Mild reversible heating COP = 6.1138888889, Fraction of reversible heating COP = 0.6, Mild fraction of enabled capacity = 0.18518518519, find Mild operating COP.

- A. 8.498501
- B. 4.39838
- C. 4.277206
- D. 3.05946

6. Given Cold-bin useful heat demand = 230 kW, Average cold heat-pump delivery = 169.4 kW, find Resistance heater duty.

- A. 399.4 kW
- B. -168.4 kW
- C. 60.6 kW
- D. 229 kW

7. Given Mild-bin useful heat demand = 50 kW, Cold-bin useful heat demand = 240 kW, find Seasonal useful heating.

- A. -90 MWh
- B. 240 MWh
- C. 390 MWh
- D. 150.0002 MWh

8. Given Resistance heater duty = 30.8 kW, Seasonal useful heating = 385 MWh, find Backup share of seasonal heat.

- A. 4.618802 %
- B. 8 %
- C. 13.85641 %
- D. 0.2597403 %

## Research extension

Use manufacturer maps and measured terminal loads to identify when a second module reduces total plant input. Fit a staging rule on alternate weeks, then compare electricity, starts, humidity and unmet heat on the remaining weeks.

## References

- [US Department of Energy · Building America HVAC energy renovations](https://www.energy.gov/sites/default/files/2013/11/f5/hvac_guide.pdf)
- [US Department of Energy · Operations and maintenance best practices guide](https://www.energy.gov/sites/default/files/2020/04/f74/omguide_complete_w-eo-disclaimer.pdf)

# EEC14 · Lighting, occupancy and behaviour

## Where does the heat from a lighting retrofit go?

- Estimate connected power from target illuminance and equivalent full-load hours from metered energy.
- Separate changes due to equipment, planned controls and observed occupant response.
- Calculate how reduced lighting heat changes cooling electricity and heating fuel use.
- Design a persistence check that compares operating hours at equivalent service.

## Start at the working surface

A maintenance technician needs enough light to read a scale without glare or deep shadow. A warehouse picker needs to distinguish labels along a vertical rack face. A lighting project that preserves average horizontal illuminance across an empty floor may still fail one of those tasks. Record occupied work locations, orientation, visual demands and exceptions before measuring connected watts. Repeat the same survey after commissioning with furnishings and racks in their operating positions.

A lumen measures luminous flux weighted to human visual response. A lux is one lumen incident per square metre. Luminaire efficacy divides emitted flux by total electrical input including the driver. Only part of that flux reaches the working plane. Reflectance, distribution, mounting height and dirt change the fraction. A highly efficient fitting that requires additional units to correct poor uniformity can erase much of the expected savings. Treat the connected power in the simulation as a design that has already met the service test.

Take measurements under reproducible daylight conditions. A photocell close to an exterior window can report abundant light while a workstation behind a high partition remains dark. Check the distribution across the task plane and monitor occupant complaints. A more efficient operating sequence may require separate dimming zones for the perimeter and interior. Include driver losses, emergency fixtures that remain energized and any new task lights that occupants bring in after commissioning.

![EEC14 · Lighting, occupancy and behaviour](EEC14_equipment.svg)

The branches describe different seasons. In A the net site saving is 31.32 MWh after accounting for the extra heating fuel.

## Convert a control sequence into a meter reading

A circuit that remains enabled for ten hours does not necessarily consume ten full-load hours. A dimming controller may trim the output under daylight, an occupancy detector may turn off individual rows, and drivers can draw power even when the emitted light is negligible. The equivalent full-load hours equal integrated electricity divided by measured full-load power. This quantity can be recovered from a sufficiently resolved branch meter even when event logs are incomplete.

The example starts with a 24 kW installation operating 4,000 equivalent hours. Replacing the fittings with a 12 kW installation at unchanged hours removes 48 MWh. Removing one quarter of scheduled hours saves another 12 MWh at the new wattage. Calculating the schedule reduction on the old wattage as well would claim an additional 12 MWh that no longer exists. Keep the order explicit whenever hardware and controls are proposed as separate investments.

![EEC14 · Lighting, occupancy and behaviour](EEC14_detail.svg)

Check lighting service and occupancy as well as connected power. The cases differ in schedule, heating coincidence and boiler efficiency.

## Diagnose an apparent rebound

An operator encounters lights switching off while inspecting a stationary part. A manual override solves the immediate problem, and the next shift leaves it enabled across the entire aisle. Other contributors include early starts after an expansion, longer opening hours, poor sensor coverage and occupants choosing brighter scenes. Only some of these changes reflect a response to lower operating cost. The model calls the measured extra use rebound for convenience. The cause requires independent evidence.

The denominator is the controlled schedule. A 70% increase above 3,000 hours yields 5,100 hours. It does not add 70 percentage points to the original schedule reduction. Record overrides by zone and duration. Compare them with badge counts, production time, daylight and alarm reports. A cluster of overrides following false shutoffs suggests that sensor placement or timeout deserves attention. A broad increase after a new shift starts calls for a revised service baseline. Interpreting both as behavioural failure would produce the wrong recommendation.

![EEC14 · Lighting, occupancy and behaviour](EEC14_study.svg)

Vary New connected lighting power with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Trace the lighting heat into the zone

Electrical input becomes heat in drivers and fixtures or leaves as radiation that is absorbed by surfaces. Some energy escapes through glazing or enters an exhaust plenum. Some heats the conditioned zone directly and some is stored temporarily in floors and equipment. The model uses one fraction to represent the energy that influences space conditioning. In a return-air fixture, the relevant fraction depends on the return route and how much of that air is recirculated.

During a heating call, reducing indoor gains forces a heating terminal to provide additional useful heat. The boiler purchases more fuel than that delivered heat because combustion and distribution have losses. During a cooling call the same reduction relieves the cooling plant. A high cooling COP converts a relatively large thermal reduction into a small electricity reduction. During mild free-running hours the thermostat may call for neither service. Allocating every lighting kilowatt-hour to both heating and cooling would count the same change twice in a single-zone model.

![One avoided load changes two others](EEC14_principle.svg)

**Figure 4 · One avoided load changes two others.** Net site energy saved falls by 28.14 MWh from A to B. The last column gives B minus A. Differences use unrounded values. Differences in % rows are percentage points.

## Keep electricity and fuel visible

In the first case the new controls and fixtures remove 60 MWh of lighting electricity. At the assumed zone fraction that corresponds to 54 MWh of indoor gains. Half of those gains previously offset heating. Replacing 27 MWh of useful heat at 85% efficiency requires 31.76 MWh of additional delivered gas on the lower heating value basis. The avoided cooling load is 10.8 MWh, worth 3.09 MWh of electricity. The site total combines quantities that have different prices and different emissions consequences.

During a heating-dominated period a poor boiler can require more extra purchased fuel than the lighting electricity saved. A site energy increase can coexist with a lower bill. Use separate meter deltas to calculate cost and emissions. State the selected factors and whether demand charges respond to lighting at the monthly peak. A daytime saving has little demand value when a night refrigeration cycle sets the peak.

A useful field comparison pairs the same hour of the week before and after commissioning. For each pair classify the zone as heating, cooling or neutral using actual coil or valve records. Apply the marginal equipment performance for that hour. If lighting changes move the zone across a heating threshold, recompute the heat balance instead of multiplying all changed gains by a single seasonal factor. The error can be largest on mild days when a small load change starts or stops a machine.

![What remains after lighting and HVAC interact?](EEC14_decision.svg)

**Figure 5 · What remains after lighting and HVAC interact?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require at least 15 MWh of annual site-energy savings after the heating interaction.

![Operating map · Net site energy saved](EEC14_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for New connected lighting power and vertically for Additional use relative to controlled hours. Require at least 15 MWh of annual site-energy savings after the heating interaction. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Verify persistence through changing seasons

Commissioning week may feature a staffed demonstration, freshly configured schedules and unusually close supervision. Collect a baseline across normal operating weeks and repeat measurements after people have adapted to the installation. Match shifts, occupied area and daylight exposure. Review distributions of first-on time, last-off time and after-hours load. A persistent 2 kW overnight draw can hide in the monthly total while remaining obvious on a weekend profile.

Compare actual illuminance and feedback at the workstation with the original service target. Check the control response with occupied aisles and stationary tasks as well as with moving occupants. Separate independent emergency and security circuits in the meter map. If a savings shortfall is concentrated in one zone, test a change there and retain a comparable zone as a reference. Verify the following season before extrapolating performance across the facility. Preserve the raw time records so that an independent reviewer can reconstruct both hours and heating overlap.

## Scope

Hold task lighting quality constant. The model assumes constant full-load input per lighting installation, with dimming represented by equivalent hours. It allocates the annual change to fixed heating, cooling and neutral shares. Recalculate by interval when added hours occur in different seasons or zones. Fuel and electricity are added here only as delivered energy. Use separate rates and emission factors for other decisions.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P_1$ | New connected lighting power | kW | led |
| $r$ | Additional use relative to controlled hours | % | rebound |
| $s$ | Scheduled hours removed | % | control |
| $f_h$ | Share of lighting change in heating hours | 1 | heat |
| $f_z$ | Lighting heat reaching conditioned zones | 1 | fraction |
| $\eta$ | Seasonal gas heating efficiency | 1 | boiler |
| $C_c$ | Cooling coefficient of performance | 1 | cool |
| $t_s$ | Controlled lighting hours | h | clock |
| $t_1$ | Actual lighting hours | h | hours |
| $E_1$ | New lighting electricity | MWh | new |
| $D$ | Direct electricity saved | MWh | direct |
| $Z$ | Reduction in indoor heat gain | MWh | zone |
| $G$ | Additional gas input | MWh | gas |
| $A$ | Cooling electricity avoided | MWh | chiller |
| $D_e$ | Total electricity saved | MWh | electric |
| $S$ | Net site energy saved | MWh | net |
| $r_*$ | Rebound at lighting break-even | % | threshold |

Both avoided electricity and additional gas are expressed in MWh of purchased energy. Price each carrier separately.

$$
t_s=4000\cdot \left(1-\frac{s}{100}\right)
$$

The original installation operates 4,000 hours per year. Deduct commanded shutoff hours.

$$
t_1=t_s\cdot \left(1+\frac{r}{100}\right)
$$

Overrides and additional use act on the scheduled operating hours.

$$
E_1=\frac{P_1\cdot t_1}{1000}
$$

Convert connected kW times equivalent full-load hours to MWh.

$$
D=\frac{24\cdot 4000}{1000}-E_1
$$

Subtract actual consumption from a 24 kW baseline. A negative result denotes an increase.

$$
Z=D\cdot f_z
$$

Only the part of lighting energy entering conditioned zones changes space conditioning demand.

$$
G=\frac{Z\cdot f_h}{\eta}
$$

Replace lost gains in heating hours using the marginal seasonal fuel efficiency on a lower heating value basis.

$$
A=\frac{Z\cdot 0.2}{C_c}
$$

Assume 20% of the lighting change coincides with cooling. The remaining hours need neither cooling nor heating.

$$
D_e=D+A
$$

Keep grid electricity and delivered gas in separate columns.

$$
S=D_e-G
$$

Subtract additional gas from avoided electricity on a delivered energy basis.

$$
r_*=100\cdot \left(\frac{96000}{P_1\cdot t_s}-1\right)
$$

Solve for the extra use that returns lighting consumption to 96,000 kWh. A negative value signals failure even at the controlled schedule.

## Derivation

### Estimate connected watts from useful flux

With mean target illuminance L over area A, the maintained incident flux is $LA$. If the utilization and maintenance factors are u and m, emitted flux must be $LA/(um)$. At luminaire efficacy e the estimated electrical input is $LA/(ume)$. This average calculation cannot establish glare or minimum uniformity.

### Separate equipment and hours

For original and new powers and times, $P_0t_0-P_1t_1=(P_0-P_1)t_0+P_1(t_0-t_1)$. With $t_1=t_0(1-s)(1+r)$ and fractions s and r, direct break-even occurs at $r=P_0/[P_1(1-s)]-1$.

### Find the net site multiplier

Let D be lighting electricity saved and z the zone fraction. Cooling avoids $0.2zD/C_c$ of electricity. Heating requires $f_h zD/\eta$ of fuel. Therefore $S=D[1+0.2z/C_c-f_hz/\eta]$. The factor multiplying D governs the sign of site savings for a positive direct reduction.

## Go deeper

### Test a sign reversal

Solve the site multiplier for zero. The critical heating fraction is $f_h^*=\eta(1/z+0.2/C_c)$. With unit zone fraction, 65% boiler efficiency and COP 4 the threshold is 0.6825. For 80% heating overlap each MWh of lighting reduction then increases delivered site energy by about 0.181 MWh.

### Measure the effect of standby

A control system drawing 0.35 kW during 5,760 dark hours consumes 2.016 MWh. If the lighting branch meter already captures control input, equivalent full-load hours already include that energy. If it is on a separate panel, add the control meter exactly once and reassign any heat entering the zone.

### Use signed interval changes

If heating hours save 30 MWh and summer overrides add 10 MWh, annual lighting savings are 20 MWh. The heating share of the signed change would be 1.5, outside the simple model. Instead sum each signed reduction against its own marginal cooling and heating factors. Summer overrides can increase cooling consumption despite an annual lighting reduction.

## Schedule holds

Replace a 24 kW lighting installation with equal service at 12 kW. Enforce a 25% reduction in equivalent hours and examine the HVAC interaction.

- New connected lighting power  $P_1=12\,\text{kW}$
- Additional use relative to controlled hours  $r=0\,\text{\%}$
- Scheduled hours removed  $s=25\,\text{\%}$
- Share of lighting change in heating hours  $f_h=0.5$
- Lighting heat reaching conditioned zones  $f_z=0.9$
- Seasonal gas heating efficiency  $\eta=0.85$
- Cooling coefficient of performance  $C_c=3.5$

### Controlled lighting hours

The original installation operates 4,000 hours per year. Deduct commanded shutoff hours.

$$
t_s=4000\cdot \left(1-\frac{s}{100}\right)
$$

$$
t_s\approx 4000\times \left(1-\frac{25}{100}\right)
$$

$$
t_s\approx 3000\,\text{h}
$$

### Actual lighting hours

Overrides and additional use act on the scheduled operating hours.

$$
t_1=t_s\cdot \left(1+\frac{r}{100}\right)
$$

$$
t_1\approx 3000\times \left(1+\frac{0}{100}\right)
$$

$$
t_1\approx 3000\,\text{h}
$$

### New lighting electricity

Convert connected kW times equivalent full-load hours to MWh.

$$
E_1=\frac{P_1\cdot t_1}{1000}
$$

$$
E_1\approx \frac{12\times 3000}{1000}
$$

$$
E_1\approx 36\,\text{MWh}
$$

### Direct electricity saved

Subtract actual consumption from a 24 kW baseline. A negative result denotes an increase.

$$
D=\frac{24\cdot 4000}{1000}-E_1
$$

$$
D\approx \frac{24\times 4000}{1000}-36
$$

$$
D\approx 60\,\text{MWh}
$$

### Reduction in indoor heat gain

Only the part of lighting energy entering conditioned zones changes space conditioning demand.

$$
Z=D\cdot f_z
$$

$$
Z\approx 60\times 0.9
$$

$$
Z\approx 54\,\text{MWh}
$$

### Additional gas input

Replace lost gains in heating hours using the marginal seasonal fuel efficiency on a lower heating value basis.

$$
G=\frac{Z\cdot f_h}{\eta}
$$

$$
G\approx \frac{54\times 0.5}{0.85}
$$

$$
G\approx 31.764706\,\text{MWh}
$$

### Cooling electricity avoided

Assume 20% of the lighting change coincides with cooling. The remaining hours need neither cooling nor heating.

$$
A=\frac{Z\cdot 0.2}{C_c}
$$

$$
A\approx \frac{54\times 0.2}{3.5}
$$

$$
A\approx 3.0857143\,\text{MWh}
$$

### Total electricity saved

Keep grid electricity and delivered gas in separate columns.

$$
D_e=D+A
$$

$$
D_e\approx 60+3.0857143
$$

$$
D_e\approx 63.085714\,\text{MWh}
$$

### Net site energy saved

Subtract additional gas from avoided electricity on a delivered energy basis.

$$
S=D_e-G
$$

$$
S\approx 63.085714-31.764706
$$

$$
S\approx 31.321008\,\text{MWh}
$$

### Rebound at lighting break-even

Solve for the extra use that returns lighting consumption to 96,000 kWh. A negative value signals failure even at the controlled schedule.

$$
r_*=100\cdot \left(\frac{96000}{P_1\cdot t_s}-1\right)
$$

$$
r_*\approx 100\times \left(\frac{96000}{12\times 3000}-1\right)
$$

$$
r_*\approx 166.66667\,\text{\%}
$$

The building meter saves 63.09 MWh of electricity including cooling. Allowing 31.76 MWh of extra gas leaves 31.32 MWh of site savings. Confirm illuminance and heating overlap before accepting the estimate.

## Overrides in a heating-dominated building

Keep the same fittings and scheduled hours. Add occupant overrides and evaluate the resulting changes with more heating overlap and poorer gas efficiency.

- New connected lighting power  $P_1=12\,\text{kW}$
- Additional use relative to controlled hours  $r=70\,\text{\%}$
- Scheduled hours removed  $s=25\,\text{\%}$
- Share of lighting change in heating hours  $f_h=0.8$
- Lighting heat reaching conditioned zones  $f_z=0.9$
- Seasonal gas heating efficiency  $\eta=0.75$
- Cooling coefficient of performance  $C_c=3.5$

### Controlled lighting hours

The original installation operates 4,000 hours per year. Deduct commanded shutoff hours.

$$
t_s=4000\cdot \left(1-\frac{s}{100}\right)
$$

$$
t_s\approx 4000\times \left(1-\frac{25}{100}\right)
$$

$$
t_s\approx 3000\,\text{h}
$$

### Actual lighting hours

Overrides and additional use act on the scheduled operating hours.

$$
t_1=t_s\cdot \left(1+\frac{r}{100}\right)
$$

$$
t_1\approx 3000\times \left(1+\frac{70}{100}\right)
$$

$$
t_1\approx 5100\,\text{h}
$$

### New lighting electricity

Convert connected kW times equivalent full-load hours to MWh.

$$
E_1=\frac{P_1\cdot t_1}{1000}
$$

$$
E_1\approx \frac{12\times 5100}{1000}
$$

$$
E_1\approx 61.2\,\text{MWh}
$$

### Direct electricity saved

Subtract actual consumption from a 24 kW baseline. A negative result denotes an increase.

$$
D=\frac{24\cdot 4000}{1000}-E_1
$$

$$
D\approx \frac{24\times 4000}{1000}-61.2
$$

$$
D\approx 34.8\,\text{MWh}
$$

### Reduction in indoor heat gain

Only the part of lighting energy entering conditioned zones changes space conditioning demand.

$$
Z=D\cdot f_z
$$

$$
Z\approx 34.8\times 0.9
$$

$$
Z\approx 31.32\,\text{MWh}
$$

### Additional gas input

Replace lost gains in heating hours using the marginal seasonal fuel efficiency on a lower heating value basis.

$$
G=\frac{Z\cdot f_h}{\eta}
$$

$$
G\approx \frac{31.32\times 0.8}{0.75}
$$

$$
G\approx 33.408\,\text{MWh}
$$

### Cooling electricity avoided

Assume 20% of the lighting change coincides with cooling. The remaining hours need neither cooling nor heating.

$$
A=\frac{Z\cdot 0.2}{C_c}
$$

$$
A\approx \frac{31.32\times 0.2}{3.5}
$$

$$
A\approx 1.7897143\,\text{MWh}
$$

### Total electricity saved

Keep grid electricity and delivered gas in separate columns.

$$
D_e=D+A
$$

$$
D_e\approx 34.8+1.7897143
$$

$$
D_e\approx 36.589714\,\text{MWh}
$$

### Net site energy saved

Subtract additional gas from avoided electricity on a delivered energy basis.

$$
S=D_e-G
$$

$$
S\approx 36.589714-33.408
$$

$$
S\approx 3.1817143\,\text{MWh}
$$

### Rebound at lighting break-even

Solve for the extra use that returns lighting consumption to 96,000 kWh. A negative value signals failure even at the controlled schedule.

$$
r_*=100\cdot \left(\frac{96000}{P_1\cdot t_s}-1\right)
$$

$$
r_*\approx 100\times \left(\frac{96000}{12\times 3000}-1\right)
$$

$$
r_*\approx 166.66667\,\text{\%}
$$

Lighting runs 5,100 hours. A direct reduction of 34.80 MWh accompanies 33.41 MWh more gas. Net site savings shrink to 3.18 MWh. Investigate overrides and the distribution of gains before extending the programme.

## Plant Reality

### The lights stay on after the shift

A 12 kW lighting retrofit replaces a 24 kW installation. The schedule should reduce operation to 3,000 hours, but a cleaning override and changed occupancy raise actual hours to 5,100. The boiler now provides more of the heat previously released in conditioned areas.

Electricity savings are the difference in lamp energy at the measured hours. The fraction reaching the thermal zone acts as a sensible gain. Removing it reduces chiller work during cooling and adds boiler fuel during heating. The conversion factors on the two sides are different.

Reconcile the field readings · Case B

### Actual lighting hours

Overrides and additional use act on the scheduled operating hours.

$$
t_1=t_s\cdot \left(1+\frac{r}{100}\right)
$$

$$
t_1\approx 3000\times \left(1+\frac{70}{100}\right)
$$

$$
t_1\approx 5100\,\text{h}
$$

### Direct electricity saved

Subtract actual consumption from a 24 kW baseline. A negative result denotes an increase.

$$
D=\frac{24\cdot 4000}{1000}-E_1
$$

$$
D\approx \frac{24\times 4000}{1000}-61.2
$$

$$
D\approx 34.8\,\text{MWh}
$$

### Additional gas input

Replace lost gains in heating hours using the marginal seasonal fuel efficiency on a lower heating value basis.

$$
G=\frac{Z\cdot f_h}{\eta}
$$

$$
G\approx \frac{31.32\times 0.8}{0.75}
$$

$$
G\approx 33.408\,\text{MWh}
$$

### Net site energy saved

Subtract additional gas from avoided electricity on a delivered energy basis.

$$
S=D_e-G
$$

$$
S\approx 36.589714-33.408
$$

$$
S\approx 3.1817143\,\text{MWh}
$$

### What to measure

Read lighting circuit energy, override logs and occupied illuminance together. Separate occupied areas from unconditioned storage. Compare simultaneous heating and lighting schedules. If heating is off at the affected hour, assigning a fuel penalty for that hour would overstate the interaction.

### Operating decision

The lighting circuit saves 34.8 MWh, yet the site result falls to roughly 3.18 MWh after HVAC interaction. Revisit override expiry and confirm task lighting with occupants. Carry separate gas and electricity totals into the bill and emissions calculations.

## Lab

Account for operating schedules, occupant response and the heating and cooling consequences of reduced lighting gains.

Require at least 15 MWh of annual site-energy savings after the heating interaction.

Report electricity and heating-fuel effects separately, with a persistence test.

## Check your reasoning

### How large is the unexplained operating gap?

A 10 kW branch uses 31 MWh annually after commissioning. The control report predicts 2,500 equivalent hours.

Measured hours are 31,000 divided by 10, or 3,100. The excess is 600 hours and 6 MWh. Check the actual full-load input, driver standby and override records before assigning the gap to occupants.

### Does 3 kW meet the mean target?

An inspection area of 500 m² needs an illustrative mean of 400 lux. Utilization is 0.6, maintenance factor 0.8 and efficacy 125 lm/W.

The task plane requires 200,000 lumens. The proposed fittings deliver 3,000 times 125 times 0.6 times 0.8, or 180,000 maintained lumens. The mean is 360 lux. Revisit the design before crediting the lower input.

### Can total site energy rise while the bill falls?

Electricity falls by 50 MWh while delivered gas rises by 55 MWh. Illustrative rates are CAD 110 and CAD 35 per MWh respectively.

Site input rises by 5 MWh. Avoided electricity costs CAD 5,500 and additional gas costs CAD 1,925. The energy charges fall by CAD 3,575 before demand effects. Retain both physical meter changes.

### Do lighting controls still deliver the site target with 30% additional use?

Start from case A. Set New connected lighting power = 11.5 kW, Additional use relative to controlled hours = 30 %. Require at least 15 MWh of annual site-energy savings after the heating interaction.

### Controlled lighting hours

The original installation operates 4,000 hours per year. Deduct commanded shutoff hours.

$$
t_s=4000\cdot \left(1-\frac{s}{100}\right)
$$

$$
t_s\approx 4000\times \left(1-\frac{25}{100}\right)
$$

$$
t_s\approx 3000\,\text{h}
$$

### Actual lighting hours

Overrides and additional use act on the scheduled operating hours.

$$
t_1=t_s\cdot \left(1+\frac{r}{100}\right)
$$

$$
t_1\approx 3000\times \left(1+\frac{30}{100}\right)
$$

$$
t_1\approx 3900\,\text{h}
$$

### New lighting electricity

Convert connected kW times equivalent full-load hours to MWh.

$$
E_1=\frac{P_1\cdot t_1}{1000}
$$

$$
E_1\approx \frac{11.5\times 3900}{1000}
$$

$$
E_1\approx 44.85\,\text{MWh}
$$

### Direct electricity saved

Subtract actual consumption from a 24 kW baseline. A negative result denotes an increase.

$$
D=\frac{24\cdot 4000}{1000}-E_1
$$

$$
D\approx \frac{24\times 4000}{1000}-44.85
$$

$$
D\approx 51.15\,\text{MWh}
$$

### Reduction in indoor heat gain

Only the part of lighting energy entering conditioned zones changes space conditioning demand.

$$
Z=D\cdot f_z
$$

$$
Z\approx 51.15\times 0.9
$$

$$
Z\approx 46.035\,\text{MWh}
$$

### Additional gas input

Replace lost gains in heating hours using the marginal seasonal fuel efficiency on a lower heating value basis.

$$
G=\frac{Z\cdot f_h}{\eta}
$$

$$
G\approx \frac{46.035\times 0.5}{0.85}
$$

$$
G\approx 27.079412\,\text{MWh}
$$

### Cooling electricity avoided

Assume 20% of the lighting change coincides with cooling. The remaining hours need neither cooling nor heating.

$$
A=\frac{Z\cdot 0.2}{C_c}
$$

$$
A\approx \frac{46.035\times 0.2}{3.5}
$$

$$
A\approx 2.6305714\,\text{MWh}
$$

### Total electricity saved

Keep grid electricity and delivered gas in separate columns.

$$
D_e=D+A
$$

$$
D_e\approx 51.15+2.6305714
$$

$$
D_e\approx 53.780571\,\text{MWh}
$$

### Net site energy saved

Subtract additional gas from avoided electricity on a delivered energy basis.

$$
S=D_e-G
$$

$$
S\approx 53.780571-27.079412
$$

$$
S\approx 26.70116\,\text{MWh}
$$

Net site energy saved = 26.7012 MWh. Direct electricity saved = 51.15 MWh. The selected test passes. The HVAC interaction reduces the 51.15 MWh lighting benefit to 26.70 MWh at the site. Track actual control overrides and gas use through the heating season.

### Can a lower connected lighting load increase annual site consumption?

Start from case B. Set New connected lighting power = 20.5 kW, Additional use relative to controlled hours = 75 %. Require at least 15 MWh of annual site-energy savings after the heating interaction.

### Controlled lighting hours

The original installation operates 4,000 hours per year. Deduct commanded shutoff hours.

$$
t_s=4000\cdot \left(1-\frac{s}{100}\right)
$$

$$
t_s\approx 4000\times \left(1-\frac{25}{100}\right)
$$

$$
t_s\approx 3000\,\text{h}
$$

### Actual lighting hours

Overrides and additional use act on the scheduled operating hours.

$$
t_1=t_s\cdot \left(1+\frac{r}{100}\right)
$$

$$
t_1\approx 3000\times \left(1+\frac{75}{100}\right)
$$

$$
t_1\approx 5250\,\text{h}
$$

### New lighting electricity

Convert connected kW times equivalent full-load hours to MWh.

$$
E_1=\frac{P_1\cdot t_1}{1000}
$$

$$
E_1\approx \frac{20.5\times 5250}{1000}
$$

$$
E_1\approx 107.625\,\text{MWh}
$$

### Direct electricity saved

Subtract actual consumption from a 24 kW baseline. A negative result denotes an increase.

$$
D=\frac{24\cdot 4000}{1000}-E_1
$$

$$
D\approx \frac{24\times 4000}{1000}-107.625
$$

$$
D\approx -11.625\,\text{MWh}
$$

### Reduction in indoor heat gain

Only the part of lighting energy entering conditioned zones changes space conditioning demand.

$$
Z=D\cdot f_z
$$

$$
Z\approx (-11.625)\times 0.9
$$

$$
Z\approx -10.4625\,\text{MWh}
$$

### Additional gas input

Replace lost gains in heating hours using the marginal seasonal fuel efficiency on a lower heating value basis.

$$
G=\frac{Z\cdot f_h}{\eta}
$$

$$
G\approx \frac{(-10.4625)\times 0.8}{0.75}
$$

$$
G\approx -11.16\,\text{MWh}
$$

### Cooling electricity avoided

Assume 20% of the lighting change coincides with cooling. The remaining hours need neither cooling nor heating.

$$
A=\frac{Z\cdot 0.2}{C_c}
$$

$$
A\approx \frac{(-10.4625)\times 0.2}{3.5}
$$

$$
A\approx -0.59785714\,\text{MWh}
$$

### Total electricity saved

Keep grid electricity and delivered gas in separate columns.

$$
D_e=D+A
$$

$$
D_e\approx (-11.625)+(-0.59785714)
$$

$$
D_e\approx -12.222857\,\text{MWh}
$$

### Net site energy saved

Subtract additional gas from avoided electricity on a delivered energy basis.

$$
S=D_e-G
$$

$$
S\approx (-12.222857)-(-11.16)
$$

$$
S\approx -1.0628571\,\text{MWh}
$$

Net site energy saved = -1.06286 MWh. Direct electricity saved = -11.625 MWh. The selected test fails. The new installation uses 11.63 MWh more lighting electricity. Reduced heating demand offsets much of that increase, but the site still consumes about 1.06 MWh more.

**Pitfall** · Use fixture wattage alone to prove equal service.

Check maintained task illuminance, orientation and glare under actual occupancy. A lower-power design can require added fixtures.

**Pitfall** · Apply the override percentage to original hours.

Use the stated reference hours. A 25% schedule cut followed by a 25% increase gives 93.75% of original time.

**Pitfall** · Report the electric meter reduction as total energy savings.

Heating can require additional purchased fuel. Show both carriers and state the basis of comparison.

### Predict the map trial

Keep all case A settings except New connected lighting power = 22 kW and Additional use relative to controlled hours = 85 %. How will Net site energy saved change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with New connected lighting power set to 5 kW. Keep the other inputs fixed. Find Net site energy saved (MWh).

1.2 · Use case A with New connected lighting power set to 10 kW. Keep the other inputs fixed. Find Net site energy saved (MWh).

1.3 · Use case A with New connected lighting power set to 15.5 kW. Keep the other inputs fixed. Find Net site energy saved (MWh).

1.4 · Use case A with New connected lighting power set to 20 kW. Keep the other inputs fixed. Find Net site energy saved (MWh).

1.5 · Use case A with New connected lighting power set to 25 kW. Keep the other inputs fixed. Find Net site energy saved (MWh).

## Practice 2

2.1 · Use case B with Additional use relative to controlled hours set to 5 %. Keep the other inputs fixed. Find Direct electricity saved (MWh).

2.2 · Use case B with Additional use relative to controlled hours set to 25 %. Keep the other inputs fixed. Find Direct electricity saved (MWh).

2.3 · Use case B with Additional use relative to controlled hours set to 50 %. Keep the other inputs fixed. Find Direct electricity saved (MWh).

2.4 · Use case B with Additional use relative to controlled hours set to 80 %. Keep the other inputs fixed. Find Direct electricity saved (MWh).

2.5 · Use case B with Additional use relative to controlled hours set to 100 %. Keep the other inputs fixed. Find Direct electricity saved (MWh).

## Knowledge check

1. What establishes equivalent full-load hours for a dimmed installation?

- A. Calendar hours with any occupancy
- B. Count of switch transitions
- C. Annual daylight hours alone
- D. Metered electricity divided by full-load power

2. Which condition reduces useful heating credit from the original luminaires?

- A. Heat leaves in an exhaust stream
- B. A colder outdoor condition alone
- C. A higher electricity tariff
- D. All emitted radiation is absorbed by room surfaces

3. When can a simple annual overlap fraction fail?

- A. Overrides add electricity in one season while another season saves it
- B. Every interval changes in the same direction with constant marginal factors
- C. The invoice separates fuel from electricity
- D. Lighting power is measured in kW

4. Which record best distinguishes a new evening shift from a stuck override?

- A. A catalogue photograph
- B. Occupancy and circuit power aligned in time
- C. The annual boiler rating
- D. The nameplate LED efficacy

5. Given Controlled lighting hours = 4000 h, Additional use relative to controlled hours = 30 %, find Actual lighting hours.

- A. 2800 h
- B. 4040 h
- C. 3076.923 h
- D. 5200 h

6. Given Reduction in indoor heat gain = 20.91 MWh, Share of lighting change in heating hours = 0.45, Seasonal gas heating efficiency = 0.72, find Additional gas input.

- A. 0.625 MWh
- B. 64.53704 MWh
- C. 13.06875 MWh
- D. 6.77484 MWh

7. Given Direct electricity saved = 28.38 MWh, Cooling electricity avoided = 0.8256 MWh, find Total electricity saved.

- A. 16.86186 MWh
- B. 29.2056 MWh
- C. 27.5544 MWh
- D. 1.8256 MWh

8. Given New connected lighting power = 25 kW, Controlled lighting hours = 1600 h, find Rebound at lighting break-even.

- A. 340 %
- B. 80.82904 %
- C. 140 %
- D. 71.42857 %

## Research extension

Compare two similar zones before and after an occupancy-control change. Normalize by occupied hours and daylight. Estimate the difference in changes, inspect pre-intervention trends and report after-hours consumption and task illuminance six months later.

## References

- [US Department of Energy · LED basics](https://www.energy.gov/cmei/ssl/led-basics)
- [US Department of Energy · Wireless occupancy sensors for lighting controls](https://www.energy.gov/sites/prod/files/2019/12/f70/wireless_occupancy_sensor_guide.pdf)

# EEC15 · Demand response and load shifting

## Can a cheaper operating day consume more energy?

- Reconstruct the event and recovery load profile at the billing interval.
- Distinguish net energy, peak reduction, bill savings and programme compensation.
- Solve for the recovery duration that avoids creating a new monthly peak.
- Verify the schedule against process service, the import ceiling and baseline eligibility.

## Name the service that can move

A food plant can postpone a wash cycle, temporarily reduce refrigeration input or defer charging a hot-water store. Each option uses a different form of flexibility. A postponed wash needs a free equipment slot before the next batch. A refrigeration reduction consumes a temperature margin. A thermal store gives up inventory that may have to be restored before morning. The electric meter shows a fall in all three cases. It cannot identify the remaining service obligation.

Draw a time boundary that starts before preparation for the event and ends after recovery. Record production completed, temperature limits, opening and closing inventory and any work transferred to another line. If operators precool a room before the event, include that energy. A single low event reading says little about total conservation. A defensible comparison finishes with equivalent product, process readiness and stored energy. Use a separate quality check for any condition that cannot be recovered later.

![EEC15 · Demand response and load shifting](EEC15_equipment.svg)

Case A. The monthly peak falls from 1,000 to 900 kW even though total use rises by 18 kWh. The orange dashed line marks the other monthly peak.

## Distinguish the utility request from the facility tariff

A utility may value a reduction during a particular network constraint. The facility's monthly demand charge can be set by a completely different interval. A third price signal comes from the energy rate paid for each kilowatt-hour. Identify the objective before choosing a schedule. A load reduction that earns a programme payment can leave monthly demand unchanged or even raise it. The example deliberately retains all three financial terms so that their contributions remain visible.

A programme usually defines how the unobserved event load is estimated and which intervals qualify. The model assumes a verified 1,000 kW baseline and a payment per accepted kilowatt of reduction for one event. In a real assessment, obtain the programme rules and interval records. Weather, production changes and planned shutdowns can change expected demand even without participation. Compare the predicted baseline against similar days without events. Keep an audit trail of exclusions and prohibit deliberate inflation of the reference load.

![EEC15 · Demand response and load shifting](EEC15_detail.svg)

Both schedules earn CAD 90 in event credit and save CAD 41.76 in energy charges. After demand charges, A saves CAD 1,631.76 and B costs CAD 288.24 more.

## Follow the area under the load profile

At a plant drawing 1,000 kW, curtailing 180 kW for two hours removes a rectangle of 360 kWh. If the deferred process requires 5% extra electricity, restoring service requires 378 kWh. Spreading that area over four hours adds 94.5 kW. Compressing it into one hour adds 378 kW. The recovered energy is identical in these two scenarios. The height of the recovery plateau determines whether previously available headroom is enough.

A recovery ratio above one can represent extra heating after cooling, startup losses or less favourable operating conditions. A ratio below one requires a physical explanation. A warmer refrigeration setpoint during a flexible interval may reduce heat gain, or a deferred process may operate more efficiently later. Demonstrate that the same service was eventually delivered. An incomplete batch or depleted tank can also make the ratio look favourable. The energy ledger alone cannot distinguish those mechanisms.

In this example the added energy remains positive regardless of how long recovery takes. A real process can behave differently. Extending a restart might reduce motor starting losses but keep a vessel warm for longer. Reconstruct the energy ratio from repeated events at different recovery rates. If the ratio depends on the schedule, update both the area and the height of the recovery rectangle at every candidate duration. Track any additional preparation energy separately before assessing the full event balance.

![EEC15 · Demand response and load shifting](EEC15_study.svg)

Vary Event load curtailed with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Find the interval that survives the intervention

A noncoincident monthly peak is the largest billing interval anywhere in the month. In the example another part of the month already reaches 900 kW. Reducing the event from 1,000 to 820 kW cannot lower billed demand below 900 kW even if recovery is perfectly flat. The remaining 80 kW of event reduction may still earn a programme credit or protect the network at a critical hour. It has no additional value under this specific demand charge.

Billing interval alignment matters. Turning several compressors on together may create a brief electrical peak that differs from the 15-minute average. The lesson assumes constant power within complete billing intervals. Actual feeder currents, transformer loading and motor starting limits require finer time resolution and reactive power measurements. An acceptable monthly bill does not establish that a synchronized restart is feasible. Conversely, a short pulse may be thermally acceptable but still raise the metered average when repeated throughout one interval.

The monthly peak in a proposal may depend on forecasts. A maintenance shutdown that removes the expected competing peak can increase the value of event curtailment. An unplanned startup later in the month can erase it. When the final bill has yet to arrive, run a range of plausible unaffected maxima and separate the guaranteed payment from uncertain demand savings. Historical months provide a starting distribution if production remains comparable.

![One recovery hour or four?](EEC15_principle.svg)

**Figure 4 · One recovery hour or four?** Demand during recovery rises by 283.5 kW from A to B. The last column gives B minus A. Differences use unrounded values.

## Design recovery around the limiting resource

At each future interval subtract expected underlying load from the desired import ceiling. The positive remainder gives the electrical headroom available to the deferred process. Also limit it by machine capacity, labour availability, changeover time and downstream throughput. The integrated headroom before the deadline must be at least as large as the required recovery energy. For a process that can operate at any fractional rate and stop freely, this provides a useful first feasibility test.

A batch that must run continuously creates a different problem. Three separate half-hour gaps may offer enough total electricity for a one-hour process, yet no single gap can accommodate it. Represent the batch as a fixed sequence of starting, heating, processing, cooling and discharge loads. Slide that sequence across eligible start times. Reject any schedule that breaches an electrical or production constraint. The least-cost feasible start depends on the rate schedule and on other operations that share the same equipment.

![What sets demand during recovery?](EEC15_decision.svg)

**Figure 5 · What sets demand during recovery?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require both a nonnegative financial change and sufficient connection headroom. Use the operating map to check the decision criteria.

![Operating map · Demand during recovery](EEC15_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Event load curtailed and vertically for Recovery duration. Require both a nonnegative financial change and sufficient connection headroom. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Measure programme value and persistence

A four-hour recovery in the teaching case fits underneath the existing peak. A one-hour recovery creates a new 1,028 kW peak. Both schedules reduce event demand by the same amount and qualify for the same assumed credit. This is why coordinators should include the recovery interval in programme design. If many participants all resume at the same time at the end of a price window, the resulting network peak can shift rather than disappear.

Evaluate a programme over a representative set of events. Record successful participation, partial delivery, unavailable equipment, additional operator effort and any production losses. Count monthly demand savings once on the resulting profile. Multiplying a single avoided peak charge by every event in the same month overstates annual value. For policy analysis, distinguish payments transferred between the utility and participants from avoided system costs. A payment supports participation, while actual system value depends on when and where demand falls and which alternative investment or operating cost is avoided.

## Scope

One accepted event in a month with a noncoincident demand charge. All windows align to 15-minute billing intervals. The event is the only original 1,000 kW block group above the indicated unaffected demand when that demand is lower. A reduced-order recovery ratio represents equal final service subject to a separate process test. No ratchets, taxes, penalties, storage wear or capacity-market revenue are included. Rates are illustrative.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $p$ | Event load curtailed | kW | shift |
| $t_r$ | Recovery duration | h | duration |
| $r$ | Recovered energy fraction | 1 | rebound |
| $P_r$ | Underlying recovery load | kW | base |
| $P_m$ | Highest unaffected monthly demand | kW | prior |
| $c$ | Event energy rate | CAD/kWh | price |
| $b$ | Accepted event credit per curtailed kW | CAD/kW | reward |
| $L$ | Grid import ceiling | kW | limit |
| $E_c$ | Event energy removed | kWh | removed |
| $E_r$ | Recovery electricity | kWh | added |
| $S$ | Net electricity saved | kWh | saving |
| $P_e$ | Demand during event | kW | peak |
| $P_a$ | Demand during recovery | kW | catchup |
| $D_0$ | Original billed peak | kW | old |
| $D_1$ | Revised billed peak | kW | new |
| $B_d$ | Monthly demand charge avoided | CAD | demand |
| $B_e$ | Energy charge avoided | CAD | variable |
| $B$ | Bill saving with event credit | CAD | total |
| $M$ | Monthly import headroom | kW | headroom |

Restoring kWh over a shorter window increases kW. Apply the demand rate once to the change in the highest eligible block.

$$
E_c=2\cdot p
$$

The event lasts two full hours at constant curtailment.

$$
E_r=E_c\cdot r
$$

Recovery includes catch-up and any extra losses. Require independent evidence of unchanged service.

$$
S=E_c-E_r
$$

A negative value means energy consumption increases.

$$
P_e=1000-p
$$

The event would otherwise draw 1,000 kW.

$$
P_a=P_r+\frac{E_r}{t_r}
$$

Spread all recovery evenly over the selected window. Assume full aligned 15-minute intervals.

$$
D_0=\max\left(1000,P_m\right)
$$

The underlying recovery demand is always below the original event peak.

$$
D_1=\max\left(\max\left(P_e,P_a\right),P_m\right)
$$

The meter records the maximum across the event, recovery and all other periods.

$$
B_d=15\cdot \left(D_0-D_1\right)
$$

Use an illustrative monthly rate of 15 CAD/kW. A negative saving is an added charge.

$$
B_e=E_c\cdot c-E_r\cdot 0.08
$$

Use 0.08 CAD/kWh during recovery and the selected event rate.

$$
B=B_d+B_e+b\cdot p
$$

Assume the full event credit qualifies. Reject infeasible schedules before counting any saving.

$$
M=L-D_1
$$

Negative headroom identifies a violation somewhere in the revised schedule.

## Derivation

### Reconstruct the two rectangles

Let the event last $t_e$ and cut demand by p. The removed area is $E_c=pt_e$ and the restored area is $E_r=rpt_e$. Net conservation is $S=pt_e(1-r)$. Dividing the restored area by recovery duration gives the added rectangular power $rpt_e/t_r$.

### Solve for permissible recovery duration

For a target ceiling D and underlying load R, require $R+rpt_e/t_r\le D$. If $D>R$, then $t_r\ge rpt_e/(D-R)$. If $D\le R$ no positive recovery fits in that window. Separately verify the event and the highest unaffected load against D.

### Separate bill components

Let original and revised demand be $D_0,D_1$. With rates $c_e,c_r$, demand price d and payment b per accepted kW, the avoided bill is $E_c c_e-E_r c_r+d(D_0-D_1)+bp$. All terms have currency units. Apply the credit only after eligibility and feasibility checks.

## Go deeper

### Find the economic breakpoint

For the one-hour restart, the energy charge saving is CAD 41.76 and the demand penalty is CAD 420. The credit needed to break even is $(420-41.76)/180=2.1013$ CAD/kW. Even a credit of 2 CAD/kW fails to make this schedule profitable under the assumed tariff.

### Use unequal recovery windows

Suppose two one-hour windows have underlying loads of 700 and 820 kW with a 900 kW target. They can accept 200 and 80 kWh respectively. The 378 kWh obligation leaves 98 kWh outstanding. With equal freedom to distribute work, an extra 49 kW in each window closes the gap at a 949 kW peak.

### Value a portfolio at a common clock

An aggregator observes two 100 kW responses on different days. Their sum is 200 kW of individual event reductions but only 100 kW of coincident reduction on either day. Align event and rebound profiles with the constrained network intervals. Test how availability correlations change the lower tail of aggregate delivery.

## Staggered recovery

A plant curtails 180 kW for two hours and restores the deferred service over four hours at a higher total energy input. Test the revised bill.

- Event load curtailed  $p=180\,\text{kW}$
- Recovery duration  $t_r=4\,\text{h}$
- Recovered energy fraction  $r=1.05$
- Underlying recovery load  $P_r=650\,\text{kW}$
- Highest unaffected monthly demand  $P_m=900\,\text{kW}$
- Event energy rate  $c=0.2\,\text{CAD/kWh}$
- Accepted event credit per curtailed kW  $b=0.5\,\text{CAD/kW}$
- Grid import ceiling  $L=1100\,\text{kW}$

### Event energy removed

The event lasts two full hours at constant curtailment.

$$
E_c=2\cdot p
$$

$$
E_c\approx 2\times 180
$$

$$
E_c\approx 360\,\text{kWh}
$$

### Recovery electricity

Recovery includes catch-up and any extra losses. Require independent evidence of unchanged service.

$$
E_r=E_c\cdot r
$$

$$
E_r\approx 360\times 1.05
$$

$$
E_r\approx 378\,\text{kWh}
$$

### Net electricity saved

A negative value means energy consumption increases.

$$
S=E_c-E_r
$$

$$
S\approx 360-378
$$

$$
S\approx -18\,\text{kWh}
$$

### Demand during event

The event would otherwise draw 1,000 kW.

$$
P_e=1000-p
$$

$$
P_e\approx 1000-180
$$

$$
P_e\approx 820\,\text{kW}
$$

### Demand during recovery

Spread all recovery evenly over the selected window. Assume full aligned 15-minute intervals.

$$
P_a=P_r+\frac{E_r}{t_r}
$$

$$
P_a\approx 650+\frac{378}{4}
$$

$$
P_a\approx 744.5\,\text{kW}
$$

### Original billed peak

The underlying recovery demand is always below the original event peak.

$$
D_0=\max\left(1000,P_m\right)
$$

$$
D_0\approx \max\left(1000,900\right)
$$

$$
D_0\approx 1000\,\text{kW}
$$

### Revised billed peak

The meter records the maximum across the event, recovery and all other periods.

$$
D_1=\max\left(\max\left(P_e,P_a\right),P_m\right)
$$

$$
D_1\approx \max\left(\max\left(820,744.5\right),900\right)
$$

$$
D_1\approx 900\,\text{kW}
$$

### Monthly demand charge avoided

Use an illustrative monthly rate of 15 CAD/kW. A negative saving is an added charge.

$$
B_d=15\cdot \left(D_0-D_1\right)
$$

$$
B_d\approx 15\times \left(1000-900\right)
$$

$$
B_d\approx 1500\,\text{CAD}
$$

### Energy charge avoided

Use 0.08 CAD/kWh during recovery and the selected event rate.

$$
B_e=E_c\cdot c-E_r\cdot 0.08
$$

$$
B_e\approx 360\times 0.2-378\times 0.08
$$

$$
B_e\approx 41.76\,\text{CAD}
$$

### Bill saving with event credit

Assume the full event credit qualifies. Reject infeasible schedules before counting any saving.

$$
B=B_d+B_e+b\cdot p
$$

$$
B\approx 1500+41.76+0.5\times 180
$$

$$
B\approx 1631.76\,\text{CAD}
$$

### Monthly import headroom

Negative headroom identifies a violation somewhere in the revised schedule.

$$
M=L-D_1
$$

$$
M\approx 1100-900
$$

$$
M\approx 200\,\text{kW}
$$

The event draws 820 kW and recovery draws 744.5 kW. A different 900 kW peak limits demand savings to CAD 1,500. The total bill falls by CAD 1,631.76 despite 18 kWh of extra consumption.

## Synchronized restart

Return the same deferred service during one hour. The credit and recovery energy remain unchanged. Check both import capacity and monthly cost.

- Event load curtailed  $p=180\,\text{kW}$
- Recovery duration  $t_r=1\,\text{h}$
- Recovered energy fraction  $r=1.05$
- Underlying recovery load  $P_r=650\,\text{kW}$
- Highest unaffected monthly demand  $P_m=900\,\text{kW}$
- Event energy rate  $c=0.2\,\text{CAD/kWh}$
- Accepted event credit per curtailed kW  $b=0.5\,\text{CAD/kW}$
- Grid import ceiling  $L=1100\,\text{kW}$

### Event energy removed

The event lasts two full hours at constant curtailment.

$$
E_c=2\cdot p
$$

$$
E_c\approx 2\times 180
$$

$$
E_c\approx 360\,\text{kWh}
$$

### Recovery electricity

Recovery includes catch-up and any extra losses. Require independent evidence of unchanged service.

$$
E_r=E_c\cdot r
$$

$$
E_r\approx 360\times 1.05
$$

$$
E_r\approx 378\,\text{kWh}
$$

### Net electricity saved

A negative value means energy consumption increases.

$$
S=E_c-E_r
$$

$$
S\approx 360-378
$$

$$
S\approx -18\,\text{kWh}
$$

### Demand during event

The event would otherwise draw 1,000 kW.

$$
P_e=1000-p
$$

$$
P_e\approx 1000-180
$$

$$
P_e\approx 820\,\text{kW}
$$

### Demand during recovery

Spread all recovery evenly over the selected window. Assume full aligned 15-minute intervals.

$$
P_a=P_r+\frac{E_r}{t_r}
$$

$$
P_a\approx 650+\frac{378}{1}
$$

$$
P_a\approx 1028\,\text{kW}
$$

### Original billed peak

The underlying recovery demand is always below the original event peak.

$$
D_0=\max\left(1000,P_m\right)
$$

$$
D_0\approx \max\left(1000,900\right)
$$

$$
D_0\approx 1000\,\text{kW}
$$

### Revised billed peak

The meter records the maximum across the event, recovery and all other periods.

$$
D_1=\max\left(\max\left(P_e,P_a\right),P_m\right)
$$

$$
D_1\approx \max\left(\max\left(820,1028\right),900\right)
$$

$$
D_1\approx 1028\,\text{kW}
$$

### Monthly demand charge avoided

Use an illustrative monthly rate of 15 CAD/kW. A negative saving is an added charge.

$$
B_d=15\cdot \left(D_0-D_1\right)
$$

$$
B_d\approx 15\times \left(1000-1028\right)
$$

$$
B_d\approx -420\,\text{CAD}
$$

### Energy charge avoided

Use 0.08 CAD/kWh during recovery and the selected event rate.

$$
B_e=E_c\cdot c-E_r\cdot 0.08
$$

$$
B_e\approx 360\times 0.2-378\times 0.08
$$

$$
B_e\approx 41.76\,\text{CAD}
$$

### Bill saving with event credit

Assume the full event credit qualifies. Reject infeasible schedules before counting any saving.

$$
B=B_d+B_e+b\cdot p
$$

$$
B\approx (-420)+41.76+0.5\times 180
$$

$$
B\approx -288.24\,\text{CAD}
$$

### Monthly import headroom

Negative headroom identifies a violation somewhere in the revised schedule.

$$
M=L-D_1
$$

$$
M\approx 1100-1028
$$

$$
M\approx 72\,\text{kW}
$$

Recovery draws 1,028 kW and fits the 1,100 kW connection. The additional CAD 420 demand charge exceeds the CAD 90 event credit and CAD 41.76 energy-charge saving. Consumption rises by 18 kWh. The monthly bill increases by CAD 288.24. Preserve the longer recovery if production permits.

## Plant Reality

### A successful event creates the next monthly peak

During a two-hour event the plant reduces its load by 180 kW. The operator restores production as quickly as possible. The post-event baseline is only 650 kW, so the afternoon originally appeared to have plenty of room.

The shift removes 360 kWh but requires 378 kWh of recovery. Compressing that work into one hour adds 378 kW. A monthly maximum records the largest block across the whole billing period. The event reward and the new demand cost belong in the same decision.

Reconcile the field readings · Case B

### Event energy removed

The event lasts two full hours at constant curtailment.

$$
E_c=2\cdot p
$$

$$
E_c\approx 2\times 180
$$

$$
E_c\approx 360\,\text{kWh}
$$

### Recovery electricity

Recovery includes catch-up and any extra losses. Require independent evidence of unchanged service.

$$
E_r=E_c\cdot r
$$

$$
E_r\approx 360\times 1.05
$$

$$
E_r\approx 378\,\text{kWh}
$$

### Demand during recovery

Spread all recovery evenly over the selected window. Assume full aligned 15-minute intervals.

$$
P_a=P_r+\frac{E_r}{t_r}
$$

$$
P_a\approx 650+\frac{378}{1}
$$

$$
P_a\approx 1028\,\text{kW}
$$

### Bill saving with event credit

Assume the full event credit qualifies. Reject infeasible schedules before counting any saving.

$$
B=B_d+B_e+b\cdot p
$$

$$
B\approx (-420)+41.76+0.5\times 180
$$

$$
B\approx -288.24\,\text{CAD}
$$

### What to measure

Compare the event settlement meter with the actual scheduling record. Check whether batches were cancelled, shifted or made up on another shift. Rebuild demand over the whole billing month, including other starts during recovery. Validate the event baseline against comparable non-event days.

### Operating decision

The one-hour return produces 1,028 kW and loses about CAD 288 under this assumed contract. A four-hour recovery stays below the unaffected 900 kW maximum and improves cost. Both schedules increase energy by 18 kWh. Report load flexibility separately from conservation.

## Lab

Move a flexible load through a tariff window and examine the recovery peak under a production constraint.

Require both a nonnegative financial change and sufficient connection headroom.

Submit a feasible schedule and distinguish peak, energy and bill changes.

## Check your reasoning

### What is the shortest recovery using complete quarter-hours?

A refrigeration programme must recover 378 kWh above a 650 kW base. Management wants to remain at or below 900 kW.

Available power is 250 kW. Divide 378 by 250 to obtain 1.512 hours. Round upward to seven quarter-hours, or 1.75 hours. Six intervals yield 902 kW and miss the target.

### How does baseline correction affect the credit at CAD 0.50 per kW?

Metered event demand is 820 kW. A revised baseline is 940 kW rather than 1,000 kW.

The accepted reduction falls from 180 to 120 kW. Credit falls from CAD 90 to CAD 60. A changed counterfactual affects settlement while the observed 820 kW remains the same.

### How much monthly demand charge is avoided at CAD 15 per kW?

Three events in one month each reduce a 1,000 kW peak to 800 kW. Another unaffected interval reaches 920 kW, and recovery stays below it.

Compare the two monthly maxima. The peak falls by 80 kW, saving CAD 1,200 once. Programme credits may accrue on each event under the contract, but the monthly maximum changes only once.

### Does a nine-interval recovery protect the monthly demand saving?

Start from case A. Set Event load curtailed = 110 kW, Recovery duration = 2.25 h. Require both a nonnegative financial change and sufficient connection headroom.

### Event energy removed

The event lasts two full hours at constant curtailment.

$$
E_c=2\cdot p
$$

$$
E_c\approx 2\times 110
$$

$$
E_c\approx 220\,\text{kWh}
$$

### Recovery electricity

Recovery includes catch-up and any extra losses. Require independent evidence of unchanged service.

$$
E_r=E_c\cdot r
$$

$$
E_r\approx 220\times 1.05
$$

$$
E_r\approx 231\,\text{kWh}
$$

### Demand during event

The event would otherwise draw 1,000 kW.

$$
P_e=1000-p
$$

$$
P_e\approx 1000-110
$$

$$
P_e\approx 890\,\text{kW}
$$

### Demand during recovery

Spread all recovery evenly over the selected window. Assume full aligned 15-minute intervals.

$$
P_a=P_r+\frac{E_r}{t_r}
$$

$$
P_a\approx 650+\frac{231}{2.25}
$$

$$
P_a\approx 752.66667\,\text{kW}
$$

### Original billed peak

The underlying recovery demand is always below the original event peak.

$$
D_0=\max\left(1000,P_m\right)
$$

$$
D_0\approx \max\left(1000,900\right)
$$

$$
D_0\approx 1000\,\text{kW}
$$

### Revised billed peak

The meter records the maximum across the event, recovery and all other periods.

$$
D_1=\max\left(\max\left(P_e,P_a\right),P_m\right)
$$

$$
D_1\approx \max\left(\max\left(890,752.66667\right),900\right)
$$

$$
D_1\approx 900\,\text{kW}
$$

### Monthly demand charge avoided

Use an illustrative monthly rate of 15 CAD/kW. A negative saving is an added charge.

$$
B_d=15\cdot \left(D_0-D_1\right)
$$

$$
B_d\approx 15\times \left(1000-900\right)
$$

$$
B_d\approx 1500\,\text{CAD}
$$

### Energy charge avoided

Use 0.08 CAD/kWh during recovery and the selected event rate.

$$
B_e=E_c\cdot c-E_r\cdot 0.08
$$

$$
B_e\approx 220\times 0.2-231\times 0.08
$$

$$
B_e\approx 25.52\,\text{CAD}
$$

### Bill saving with event credit

Assume the full event credit qualifies. Reject infeasible schedules before counting any saving.

$$
B=B_d+B_e+b\cdot p
$$

$$
B\approx 1500+25.52+0.5\times 110
$$

$$
B\approx 1580.52\,\text{CAD}
$$

### Monthly import headroom

Negative headroom identifies a violation somewhere in the revised schedule.

$$
M=L-D_1
$$

$$
M\approx 1100-900
$$

$$
M\approx 200\,\text{kW}
$$

Demand during recovery = 752.667 kW. Bill saving with event credit = 1580.52 CAD. The selected test passes. Recovery remains below the unaffected 900 kW maximum. The programme saves money while adding 11 kWh. Confirm the deferred work finishes on time.

### Can a deeper response avoid a new monthly peak with a 4.75-hour recovery?

Start from case B. Set Event load curtailed = 230 kW, Recovery duration = 4.75 h. Require both a nonnegative financial change and sufficient connection headroom.

### Event energy removed

The event lasts two full hours at constant curtailment.

$$
E_c=2\cdot p
$$

$$
E_c\approx 2\times 230
$$

$$
E_c\approx 460\,\text{kWh}
$$

### Recovery electricity

Recovery includes catch-up and any extra losses. Require independent evidence of unchanged service.

$$
E_r=E_c\cdot r
$$

$$
E_r\approx 460\times 1.05
$$

$$
E_r\approx 483\,\text{kWh}
$$

### Demand during event

The event would otherwise draw 1,000 kW.

$$
P_e=1000-p
$$

$$
P_e\approx 1000-230
$$

$$
P_e\approx 770\,\text{kW}
$$

### Demand during recovery

Spread all recovery evenly over the selected window. Assume full aligned 15-minute intervals.

$$
P_a=P_r+\frac{E_r}{t_r}
$$

$$
P_a\approx 650+\frac{483}{4.75}
$$

$$
P_a\approx 751.68421\,\text{kW}
$$

### Original billed peak

The underlying recovery demand is always below the original event peak.

$$
D_0=\max\left(1000,P_m\right)
$$

$$
D_0\approx \max\left(1000,900\right)
$$

$$
D_0\approx 1000\,\text{kW}
$$

### Revised billed peak

The meter records the maximum across the event, recovery and all other periods.

$$
D_1=\max\left(\max\left(P_e,P_a\right),P_m\right)
$$

$$
D_1\approx \max\left(\max\left(770,751.68421\right),900\right)
$$

$$
D_1\approx 900\,\text{kW}
$$

### Monthly demand charge avoided

Use an illustrative monthly rate of 15 CAD/kW. A negative saving is an added charge.

$$
B_d=15\cdot \left(D_0-D_1\right)
$$

$$
B_d\approx 15\times \left(1000-900\right)
$$

$$
B_d\approx 1500\,\text{CAD}
$$

### Energy charge avoided

Use 0.08 CAD/kWh during recovery and the selected event rate.

$$
B_e=E_c\cdot c-E_r\cdot 0.08
$$

$$
B_e\approx 460\times 0.2-483\times 0.08
$$

$$
B_e\approx 53.36\,\text{CAD}
$$

### Bill saving with event credit

Assume the full event credit qualifies. Reject infeasible schedules before counting any saving.

$$
B=B_d+B_e+b\cdot p
$$

$$
B\approx 1500+53.36+0.5\times 230
$$

$$
B\approx 1668.36\,\text{CAD}
$$

### Monthly import headroom

Negative headroom identifies a violation somewhere in the revised schedule.

$$
M=L-D_1
$$

$$
M\approx 1100-900
$$

$$
M\approx 200\,\text{kW}
$$

Demand during recovery = 751.684 kW. Bill saving with event credit = 1668.36 CAD. The selected test passes. The extended recovery remains below the 900 kW monthly peak. The bill improves despite 23 kWh of extra electricity. Confirm the process can tolerate a 4.75-hour return.

**Pitfall** · Label all curtailed energy as conservation.

Integrate the full profile through recovery and verify unchanged final service. Deferred consumption can exceed the original event reduction.

**Pitfall** · Treat the event credit as the demand charge saving.

Confirm programme settlement separately. Billing demand can be set by a different hour and may increase after the event.

**Pitfall** · Approve recovery from the daily energy total.

Check the deadline and available headroom interval by interval. A noninterruptible machine may require a contiguous slot.

### Predict the map trial

Keep all case A settings except Event load curtailed = 260 kW and Recovery duration = 1.25 h. How will Demand during recovery change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Event load curtailed set to 20 kW. Keep the other inputs fixed. Find Demand during recovery (kW).

1.2 · Use case A with Event load curtailed set to 90 kW. Keep the other inputs fixed. Find Demand during recovery (kW).

1.3 · Use case A with Event load curtailed set to 160 kW. Keep the other inputs fixed. Find Demand during recovery (kW).

1.4 · Use case A with Event load curtailed set to 230 kW. Keep the other inputs fixed. Find Demand during recovery (kW).

1.5 · Use case A with Event load curtailed set to 300 kW. Keep the other inputs fixed. Find Demand during recovery (kW).

## Practice 2

2.1 · Use case B with Event load curtailed set to 20 kW. Keep the other inputs fixed. Find Bill saving with event credit (CAD).

2.2 · Use case B with Event load curtailed set to 90 kW. Keep the other inputs fixed. Find Bill saving with event credit (CAD).

2.3 · Use case B with Event load curtailed set to 160 kW. Keep the other inputs fixed. Find Bill saving with event credit (CAD).

2.4 · Use case B with Event load curtailed set to 230 kW. Keep the other inputs fixed. Find Bill saving with event credit (CAD).

2.5 · Use case B with Event load curtailed set to 300 kW. Keep the other inputs fixed. Find Bill saving with event credit (CAD).

## Knowledge check

1. What determines the post-event plateau for a fixed recovery energy?

- A. The sum of monthly energy and demand charges
- B. Only the original event peak
- C. The event price alone
- D. Underlying demand plus recovered energy divided by recovery duration

2. What is a necessary check before calling a response an efficiency improvement?

- A. A lower event meter reading alone
- B. Equivalent final production and inventory
- C. A positive incentive payment
- D. One month with a lower demand charge

3. When does another event reduction stop lowering the monthly peak?

- A. Event electricity is more expensive
- B. An unaffected or recovery interval already sets a higher maximum
- C. Two loads share a meter
- D. The programme pays per kilowatt

4. Which programme design can reduce synchronized recovery?

- A. Stagger restart permissions across participants
- B. Ignore all post-event metering
- C. Use a single compulsory restart minute
- D. Raise every baseline identically

5. Given Event energy removed = 560 kWh, Recovered energy fraction = 1, find Recovery electricity.

- A. 969.9485 kWh
- B. 323.3162 kWh
- C. 509.0909 kWh
- D. 560 kWh

6. Given Highest unaffected monthly demand = 1060 kW, find Original billed peak.

- A. 1060 kW
- B. 1000 kW
- C. 1835.974 kW
- D. 611.9913 kW

7. Given Event energy removed = 380 kWh, Event energy rate = 0.31 CAD/kWh, Recovery electricity = 494 kWh, find Energy charge avoided.

- A. -39.21 CAD
- B. 1186.286 CAD
- C. 78.28 CAD
- D. 157.32 CAD

8. Given Grid import ceiling = 900 kW, Revised billed peak = 1034 kW, find Monthly import headroom.

- A. 1934 kW
- B. -1033 kW
- C. -134 kW
- D. 899 kW

## Research extension

Build a quarter-hour dispatcher for three batches with different deadlines and one shared production line. Compare event-only scheduling with a full-day optimization. Test a second event before inventory has recovered and report service failure, demand, energy, bill and programme delivery separately.

## References

- [US Department of Energy · Benefits of demand response in electricity markets](https://www.energy.gov/oe/articles/benefits-demand-response-electricity-markets-and-recommendations-achieving-them-report)
- [US Department of Energy · Understanding your electricity bills](https://www.energy.gov/sites/default/files/2021-11/Presentation%20-%20Understanding%20Your%20Electricity%20Bills.pdf)

# EEC16 · Measurement and verification design

## Which meters must be installed before the contractor starts?

- Specify which variables need measurement and which may be estimated for a retrofit.
- Compare isolation with whole-site verification at equal annual service.
- Determine sample size and the uncertainty floor due to a shared calibration error.
- Prepare adjustment rules before observing the reporting-period outcome.

## Write down the promise that will be tested

A plant replaces controls on 200 drives. The supplier promises lower electricity consumption while delivering the same production. The performance statement must identify equipment, operating states, output and time period. Energy per hour can fall if a drive spends more time stopped. Total annual consumption can rise if the plant expands. A verification plan must say which changes count toward the promise before the first control panel is replaced.

Select the comparison period and identify records needed to reconstruct operation without the retrofit. Include enough pre-retrofit observations to cover product grades, seasonal loads and startup states. Photograph or otherwise document the metering arrangement, instrument identifiers and control versions. Once a new controller changes the old operating sequence, measurements on the new equipment alone may never recover the original response.

![EEC16 · Measurement and verification design](EEC16_equipment.svg)

The dashed boundary encloses the site. The blue strip isolates a sample. The green arrow represents the estimated annual saving, not an energy export.

## Choose a measurement boundary that can see the claim

A meter at a motor feeder has a strong signal from that motor but cannot see a parallel pump starting more often. A plant meter captures interactions inside the site while also recording weather, new production and unrelated faults. Compare the size of the expected saving with the variation left after adjustment. A meter covering more equipment can be more representative of the service and still have worse precision.

For these drives, an isolated estimate may require matched speed, pressure and flow records on both sides of the change. If the retrofit intentionally reduces set pressure, matching the old setpoint would remove an intended benefit. Hold the delivered service at the user boundary instead. Record any additional cooling or auxiliary effects and agree whether they fall within the claim.

![EEC16 · Measurement and verification design](EEC16_detail.svg)

The expected saving remains 1,600 MWh. More readings reduce random sampling uncertainty but cannot remove a systematic error shared by every instrument.

## Match the verification option to the missing evidence

In the IPMVP framework, Option A isolates an affected system and measures key parameters while estimating other quantities. This can suit a repeatable lighting load when operating hours are defensibly established. A schedule that occupants can override makes estimated hours a material risk. Option B isolates the system and measures all relevant performance parameters. A variable-speed pumping application may require power, flow and pressure over representative operating conditions.

Option C uses whole-facility measurements and an adjusted baseline. It can capture a package of interacting changes if the joint effect is distinguishable from unexplained site variation. Option D uses calibrated simulation, useful where a comparison condition lacks adequate direct measurements. Calibration must reproduce the important operating behaviour. Agreement with a single annual total leaves many possible end-use models. Document the applicable protocol edition, the scope and the evidence supporting the choice.

![EEC16 · Measurement and verification design](EEC16_study.svg)

Vary Units sampled without replacement with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Use paired changes instead of two unrelated samples

Suppose a large drive consumes more than a small drive both before and after retrofit. Comparing one group of large drives with a different group of small drives confounds size with performance. Pair each selected drive with its own adjusted baseline, then estimate the distribution of changes. Sample the fleet using a documented random selection rule. A list containing only easily accessible panels can miss difficult operating environments.

The sampling term in this lesson uses the dispersion of those paired changes across drives. It excludes a common calibration contribution that will be added separately. As the measured fraction approaches the entire fleet, uncertainty about which units entered the sample falls. Measuring all drives removes this selection uncertainty. The meter chain and baseline model can still be wrong for every drive in the same direction.

![The error that survives a census](EEC16_principle.svg)

**Figure 4 · The error that survives a census.** Isolation relative half-width falls by 3.122 percentage points from A to B. The last column gives B minus A. Differences use unrounded values. Differences in % rows are percentage points.

## Decide whether the next dollar should buy coverage or calibration

A shared measurement effect can arise when every portable logger is referenced to the same uncertain standard or when the same conversion factor is used throughout. Estimate its effect on the paired difference. Some common errors cancel between periods. Others, especially a changed scaling factor, survive. Multiplying uncertainty per drive by the fleet size is appropriate here because the surviving contribution moves all estimates together.

Compare the attainable precision floor with the contract target before placing instruments. If that floor already exceeds the target, additional sample size alone cannot work. Seek an independent calibration check, a better reference or an alternative boundary. If sampling dominates, allocate instruments to operating groups that contribute most variability. Keep pilot variance estimates, assay methods and survey costs visible so that reviewers can reproduce the trade-off.

![What narrows the relative uncertainty interval?](EEC16_decision.svg)

**Figure 5 · What narrows the relative uncertainty interval?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require the sampling approach to give precision at least as good as the site estimate. Use the operating map to check the decision criteria.

![Operating map · Isolation relative half-width](EEC16_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Units sampled without replacement and vertically for SD of paired savings per unit. Require the sampling approach to give precision at least as good as the site estimate. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Freeze the rules for exceptions and reporting

Routine adjustments can use measured production, weather and other agreed drivers. Non-routine changes such as a new process line require evidence of their independent effects. Specify the responsible reviewer, data source and sign for each adjustment. For a newly added load outside the claim, subtracting it from reporting consumption and adding it to the baseline are equivalent alternatives. Applying both inflates savings.

Before commissioning, define the treatment of missing intervals, meter replacement, operation outside the fitted range, uncertain production records and early termination. Set a reporting calendar and a minimum evidence requirement. Retain original readings alongside edited values. When plausible adjustments can reverse the recommendation, present the alternatives and identify the measurement that would resolve the disagreement.

## Scope

Compare equivalent annual savings boundaries with no unmetered interactions. The variance and common uncertainty are pilot planning values for paired changes. All units have equal sampling probability. Account for clustering, drift, shared schedule errors and uncertain variance estimates in a field plan.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $n$ | Units sampled without replacement | units | sample |
| $s$ | SD of paired savings per unit | MWh | spread |
| $m$ | Anticipated saving per unit | MWh | mean |
| $u_c$ | Shared measurement standard uncertainty per unit | MWh | common |
| $u_w$ | Whole-site savings standard uncertainty | MWh | site |
| $c$ | Cost per sampled unit | CAD | price |
| $S$ | Anticipated annual saving | MWh | saving |
| $f$ | Finite population multiplier | 1 | factor |
| $u_s$ | Sampling uncertainty of total | MWh | sampling |
| $u_g$ | Common uncertainty of total | MWh | systematic |
| $u_i$ | Isolation standard uncertainty | MWh | combined |
| $R_i$ | Isolation relative half-width | % | relative |
| $R_w$ | Whole-site relative half-width | % | whole |
| $D$ | Precision advantage of isolation | percentage points | gap |
| $C_i$ | Isolation study cost | CAD | budget |
| $R_f$ | Isolation half-width at a census | % | floor |

The per-drive spread and the calibration uncertainty have energy units. A relative half-width is dimensionless before conversion to percent.

$$
S=200\cdot m
$$

Extrapolate the planned annual mean saving to all 200 units on the same intervention boundary.

$$
f=\sqrt{\frac{200-n}{200}}
$$

For simple random sampling use the population variance convention with denominator 199.

$$
u_s=\frac{200\cdot s\cdot f}{\sqrt{n}}
$$

Scale the corrected standard error of the mean to the fleet total.

$$
u_g=200\cdot u_c
$$

A shared calibration effect moves all unit estimates together. It survives a census.

$$
u_i=\sqrt{{u_s}^{2}+{u_g}^{2}}
$$

Assume sampling deviations and the shared contribution are independent.

$$
R_i=\frac{100\cdot 1.96\cdot u_i}{S}
$$

Scale the approximate 95% half-width by planned savings. Use a normal planning approximation.

$$
R_w=\frac{100\cdot 1.96\cdot u_w}{S}
$$

Use a separate pilot estimate of whole-site standard uncertainty on the same annual savings basis.

$$
D=R_w-R_i
$$

A positive difference favours the isolation design for precision.

$$
C_i=4000+c\cdot n
$$

Include 4,000 CAD of shared planning and data processing plus the per-unit instrumentation cost.

$$
R_f=\frac{100\cdot 1.96\cdot u_g}{S}
$$

The minimum relative half-width is governed by the common effect even when every unit is measured.

## Derivation

### Obtain total savings from a sample

For a population of $N$ drives with annual paired savings $y_i$, estimate the fleet total by $\hat S=N\bar y$. Under equal probability sampling without replacement, each drive has inclusion probability $n/N$. Taking expectation gives $N(1/n)(n/N)\sum y_i=\sum y_i$.

### Apply the finite population correction

With population variance $s^2$ defined using denominator $N-1$, the mean has sampling variance $(1-n/N)s^2/n$. Scaling to the total multiplies variance by $N^2$. At $n=N$ the sampling term vanishes. This result assumes a simple random sample from a complete fixed list.

### Add the common uncertainty

A shared error $b$ shifts the total by $Nb$. With independent sampling and calibration effects, $u_i^2=N^2[s^2(1/n-1/N)+u_c^2]$. Divide $1.96u_i$ by planned savings and multiply by 100 to express the approximate relative half-width as a percentage.

## Go deeper

### Solve for the required sample

For target fractional half-width $h$, rearrangement gives $n\ge s^2/[(hm/1.96)^2-u_c^2+s^2/N]$ when the target is attainable. For $h=0.40$, $m=8$, $s=12$, $u_c=0.5$ and $N=200$, the bound is about 45.92 drives. Round up to 46 and check the result on the original equation.

### Stratify a heterogeneous fleet

Divide drives into identified duty groups. Estimate total savings by $\sum_g N_g\bar y_g$. With independent samples, sampling variance is $\sum_g N_g^2 s_g^2(1/n_g-1/N_g)$. Under equal measurement cost, allocate approximately in proportion to $N_gs_g$, then respect whole-unit and coverage limits. Retain common calibration effects separately.

### Interrogate an apparent precision advantage

A narrow isolation interval can exclude a large interaction. Suppose the isolated drives save 1,600 MWh while an auxiliary uses 200 MWh more. Whole-site savings on a matched service basis become 1,400 MWh. Compare the designs only after bringing the interaction and its measurement uncertainty into the isolation scope.

## Paired measurements with an independent calibration check

Select 25 of 200 similar drives at random. The expected mean annual saving is 8 MWh per drive. The common standard uncertainty is 0.5 MWh per drive.

- Units sampled without replacement  $n=25\,\text{units}$
- SD of paired savings per unit  $s=12\,\text{MWh}$
- Anticipated saving per unit  $m=8\,\text{MWh}$
- Shared measurement standard uncertainty per unit  $u_c=0.5\,\text{MWh}$
- Whole-site savings standard uncertainty  $u_w=350\,\text{MWh}$
- Cost per sampled unit  $c=300\,\text{CAD}$

### Anticipated annual saving

Extrapolate the planned annual mean saving to all 200 units on the same intervention boundary.

$$
S=200\cdot m
$$

$$
S\approx 200\times 8
$$

$$
S\approx 1600\,\text{MWh}
$$

### Finite population multiplier

For simple random sampling use the population variance convention with denominator 199.

$$
f=\sqrt{\frac{200-n}{200}}
$$

$$
f\approx \sqrt{\frac{200-25}{200}}
$$

$$
f\approx 0.93541435
$$

### Sampling uncertainty of total

Scale the corrected standard error of the mean to the fleet total.

$$
u_s=\frac{200\cdot s\cdot f}{\sqrt{n}}
$$

$$
u_s\approx \frac{200\times 12\times 0.93541435}{\sqrt{25}}
$$

$$
u_s\approx 448.99889\,\text{MWh}
$$

### Common uncertainty of total

A shared calibration effect moves all unit estimates together. It survives a census.

$$
u_g=200\cdot u_c
$$

$$
u_g\approx 200\times 0.5
$$

$$
u_g\approx 100\,\text{MWh}
$$

### Isolation standard uncertainty

Assume sampling deviations and the shared contribution are independent.

$$
u_i=\sqrt{{u_s}^{2}+{u_g}^{2}}
$$

$$
u_i\approx \sqrt{{448.99889}^{2}+{100}^{2}}
$$

$$
u_i\approx 460\,\text{MWh}
$$

### Isolation relative half-width

Scale the approximate 95% half-width by planned savings. Use a normal planning approximation.

$$
R_i=\frac{100\cdot 1.96\cdot u_i}{S}
$$

$$
R_i\approx \frac{100\times 1.96\times 460}{1600}
$$

$$
R_i\approx 56.35\,\text{\%}
$$

### Whole-site relative half-width

Use a separate pilot estimate of whole-site standard uncertainty on the same annual savings basis.

$$
R_w=\frac{100\cdot 1.96\cdot u_w}{S}
$$

$$
R_w\approx \frac{100\times 1.96\times 350}{1600}
$$

$$
R_w\approx 42.875\,\text{\%}
$$

### Precision advantage of isolation

A positive difference favours the isolation design for precision.

$$
D=R_w-R_i
$$

$$
D\approx 42.875-56.35
$$

$$
D\approx -13.475\,\text{percentage points}
$$

### Isolation study cost

Include 4,000 CAD of shared planning and data processing plus the per-unit instrumentation cost.

$$
C_i=4000+c\cdot n
$$

$$
C_i\approx 4000+300\times 25
$$

$$
C_i\approx 11500\,\text{CAD}
$$

### Isolation half-width at a census

The minimum relative half-width is governed by the common effect even when every unit is measured.

$$
R_f=\frac{100\cdot 1.96\cdot u_g}{S}
$$

$$
R_f\approx \frac{100\times 1.96\times 100}{1600}
$$

$$
R_f\approx 12.25\,\text{\%}
$$

Isolation gives an approximate 56.35% relative half-width. Whole-site analysis gives 42.88%. The 11,500 CAD isolation study needs better sampling precision to beat the site alternative.

## More meters sharing a weak calibration

Expand to 100 drives but use a shared calibration with 2 MWh of standard uncertainty per estimated annual saving. The site estimate is unchanged.

- Units sampled without replacement  $n=100\,\text{units}$
- SD of paired savings per unit  $s=12\,\text{MWh}$
- Anticipated saving per unit  $m=8\,\text{MWh}$
- Shared measurement standard uncertainty per unit  $u_c=2\,\text{MWh}$
- Whole-site savings standard uncertainty  $u_w=350\,\text{MWh}$
- Cost per sampled unit  $c=300\,\text{CAD}$

### Anticipated annual saving

Extrapolate the planned annual mean saving to all 200 units on the same intervention boundary.

$$
S=200\cdot m
$$

$$
S\approx 200\times 8
$$

$$
S\approx 1600\,\text{MWh}
$$

### Finite population multiplier

For simple random sampling use the population variance convention with denominator 199.

$$
f=\sqrt{\frac{200-n}{200}}
$$

$$
f\approx \sqrt{\frac{200-100}{200}}
$$

$$
f\approx 0.70710678
$$

### Sampling uncertainty of total

Scale the corrected standard error of the mean to the fleet total.

$$
u_s=\frac{200\cdot s\cdot f}{\sqrt{n}}
$$

$$
u_s\approx \frac{200\times 12\times 0.70710678}{\sqrt{100}}
$$

$$
u_s\approx 169.70563\,\text{MWh}
$$

### Common uncertainty of total

A shared calibration effect moves all unit estimates together. It survives a census.

$$
u_g=200\cdot u_c
$$

$$
u_g\approx 200\times 2
$$

$$
u_g\approx 400\,\text{MWh}
$$

### Isolation standard uncertainty

Assume sampling deviations and the shared contribution are independent.

$$
u_i=\sqrt{{u_s}^{2}+{u_g}^{2}}
$$

$$
u_i\approx \sqrt{{169.70563}^{2}+{400}^{2}}
$$

$$
u_i\approx 434.51122\,\text{MWh}
$$

### Isolation relative half-width

Scale the approximate 95% half-width by planned savings. Use a normal planning approximation.

$$
R_i=\frac{100\cdot 1.96\cdot u_i}{S}
$$

$$
R_i\approx \frac{100\times 1.96\times 434.51122}{1600}
$$

$$
R_i\approx 53.227624\,\text{\%}
$$

### Whole-site relative half-width

Use a separate pilot estimate of whole-site standard uncertainty on the same annual savings basis.

$$
R_w=\frac{100\cdot 1.96\cdot u_w}{S}
$$

$$
R_w\approx \frac{100\times 1.96\times 350}{1600}
$$

$$
R_w\approx 42.875\,\text{\%}
$$

### Precision advantage of isolation

A positive difference favours the isolation design for precision.

$$
D=R_w-R_i
$$

$$
D\approx 42.875-53.227624
$$

$$
D\approx -10.352624\,\text{percentage points}
$$

### Isolation study cost

Include 4,000 CAD of shared planning and data processing plus the per-unit instrumentation cost.

$$
C_i=4000+c\cdot n
$$

$$
C_i\approx 4000+300\times 100
$$

$$
C_i\approx 34000\,\text{CAD}
$$

### Isolation half-width at a census

The minimum relative half-width is governed by the common effect even when every unit is measured.

$$
R_f=\frac{100\cdot 1.96\cdot u_g}{S}
$$

$$
R_f\approx \frac{100\times 1.96\times 400}{1600}
$$

$$
R_f\approx 49\,\text{\%}
$$

Despite lower sampling error, the isolation half-width remains above 53%. Even a census has a 49% floor, worse than the site estimate. Improve the calibration before expanding coverage.

## Plant Reality

### A larger sample still misses the precision target

A retrofit covers 200 drives. Operations can release 100 for paired tests using a common instrument. The site-level model has a standard uncertainty of 350 MWh. The purchasing team assumes sampling half the fleet must be superior.

A simple random sample without replacement reduces uncertainty from unequal duty. A calibration component common to every tested unit is carried through the population expansion. It cannot be divided by the square root of the number sampled. Comparison requires the same reporting horizon and service boundary.

Reconcile the field readings · Case B

### Sampling uncertainty of total

Scale the corrected standard error of the mean to the fleet total.

$$
u_s=\frac{200\cdot s\cdot f}{\sqrt{n}}
$$

$$
u_s\approx \frac{200\times 12\times 0.70710678}{\sqrt{100}}
$$

$$
u_s\approx 169.70563\,\text{MWh}
$$

### Common uncertainty of total

A shared calibration effect moves all unit estimates together. It survives a census.

$$
u_g=200\cdot u_c
$$

$$
u_g\approx 200\times 2
$$

$$
u_g\approx 400\,\text{MWh}
$$

### Isolation relative half-width

Scale the approximate 95% half-width by planned savings. Use a normal planning approximation.

$$
R_i=\frac{100\cdot 1.96\cdot u_i}{S}
$$

$$
R_i\approx \frac{100\times 1.96\times 434.51122}{1600}
$$

$$
R_i\approx 53.227624\,\text{\%}
$$

### Whole-site relative half-width

Use a separate pilot estimate of whole-site standard uncertainty on the same annual savings basis.

$$
R_w=\frac{100\cdot 1.96\cdot u_w}{S}
$$

$$
R_w\approx \frac{100\times 1.96\times 350}{1600}
$$

$$
R_w\approx 42.875\,\text{\%}
$$

### What to measure

Review calibration traceability, selection probabilities and paired before-and-after shaft service. Look for a maintenance crew selecting only accessible units. If inaccessible machines run longer, a narrow interval around their accessible neighbours will not remedy selection bias.

### Operating decision

The common component alone contributes 400 MWh, above the whole-site uncertainty. Even a census with this instrument cannot beat that comparator under the stated assumptions. Improve calibration or partition truly independent instrument groups before buying more observation hours.

## Lab

Choose a measurement boundary, sampling intensity and adjustment rules appropriate to the size of the claim.

Require the sampling approach to give precision at least as good as the site estimate.

Freeze an M&V plan with exclusions and acceptance criteria before opening the reporting file.

## Check your reasoning

### Can measuring every drive meet a 40% relative half-width target?

Calibration contributes 2 MWh per drive to the paired annual estimate.

At a census, the common standard uncertainty is 400 MWh. Multiply by 1.96 and divide by 1,600 MWh to get 49%. A different calibration approach or measurement boundary is required.

### Does the larger sample outperform the site pilot?

With case A uncertainty inputs the team can instrument 50 drives.

Sampling variance is 86,400 MWh². Add 10,000 MWh² of shared variance and take the square root to get 310.48 MWh. The relative half-width is 38.03%, below 42.88%. Study cost rises to 19,000 CAD.

### How should the line enter the comparison?

A new process line outside the claim draws 120 MWh during reporting. The adjusted original baseline is 5,000 MWh and the site meter records 4,820 MWh.

Remove 120 MWh from the reporting meter to obtain 4,700 MWh. The saving becomes 300 MWh. Adding the same 120 MWh to the baseline as well would falsely report 420 MWh.

### How much precision does the 70-unit sample gain over whole-site analysis?

Start from case A. Set Units sampled without replacement = 70 units, SD of paired savings per unit = 9.5 MWh. Require the sampling approach to give precision at least as good as the site estimate.

### Anticipated annual saving

Extrapolate the planned annual mean saving to all 200 units on the same intervention boundary.

$$
S=200\cdot m
$$

$$
S\approx 200\times 8
$$

$$
S\approx 1600\,\text{MWh}
$$

### Finite population multiplier

For simple random sampling use the population variance convention with denominator 199.

$$
f=\sqrt{\frac{200-n}{200}}
$$

$$
f\approx \sqrt{\frac{200-70}{200}}
$$

$$
f\approx 0.80622577
$$

### Sampling uncertainty of total

Scale the corrected standard error of the mean to the fleet total.

$$
u_s=\frac{200\cdot s\cdot f}{\sqrt{n}}
$$

$$
u_s\approx \frac{200\times 9.5\times 0.80622577}{\sqrt{70}}
$$

$$
u_s\approx 183.08858\,\text{MWh}
$$

### Common uncertainty of total

A shared calibration effect moves all unit estimates together. It survives a census.

$$
u_g=200\cdot u_c
$$

$$
u_g\approx 200\times 0.5
$$

$$
u_g\approx 100\,\text{MWh}
$$

### Isolation standard uncertainty

Assume sampling deviations and the shared contribution are independent.

$$
u_i=\sqrt{{u_s}^{2}+{u_g}^{2}}
$$

$$
u_i\approx \sqrt{{183.08858}^{2}+{100}^{2}}
$$

$$
u_i\approx 208.6179\,\text{MWh}
$$

### Isolation relative half-width

Scale the approximate 95% half-width by planned savings. Use a normal planning approximation.

$$
R_i=\frac{100\cdot 1.96\cdot u_i}{S}
$$

$$
R_i\approx \frac{100\times 1.96\times 208.6179}{1600}
$$

$$
R_i\approx 25.555693\,\text{\%}
$$

### Whole-site relative half-width

Use a separate pilot estimate of whole-site standard uncertainty on the same annual savings basis.

$$
R_w=\frac{100\cdot 1.96\cdot u_w}{S}
$$

$$
R_w\approx \frac{100\times 1.96\times 350}{1600}
$$

$$
R_w\approx 42.875\,\text{\%}
$$

### Precision advantage of isolation

A positive difference favours the isolation design for precision.

$$
D=R_w-R_i
$$

$$
D\approx 42.875-25.555693
$$

$$
D\approx 17.319307\,\text{percentage points}
$$

Isolation relative half-width = 25.5557 %. Sampling uncertainty of total = 183.089 MWh. The selected test passes. Isolation improves relative precision by about 17.32 percentage points. Confirm the sampling frame represents the installed population before choosing it over whole-site analysis.

### Can testing 155 units overcome the shared uncertainty in the instruments?

Start from case B. Set Units sampled without replacement = 155 units, SD of paired savings per unit = 19.5 MWh. Require the sampling approach to give precision at least as good as the site estimate.

### Anticipated annual saving

Extrapolate the planned annual mean saving to all 200 units on the same intervention boundary.

$$
S=200\cdot m
$$

$$
S\approx 200\times 8
$$

$$
S\approx 1600\,\text{MWh}
$$

### Finite population multiplier

For simple random sampling use the population variance convention with denominator 199.

$$
f=\sqrt{\frac{200-n}{200}}
$$

$$
f\approx \sqrt{\frac{200-155}{200}}
$$

$$
f\approx 0.47434165
$$

### Sampling uncertainty of total

Scale the corrected standard error of the mean to the fleet total.

$$
u_s=\frac{200\cdot s\cdot f}{\sqrt{n}}
$$

$$
u_s\approx \frac{200\times 19.5\times 0.47434165}{\sqrt{155}}
$$

$$
u_s\approx 148.59015\,\text{MWh}
$$

### Common uncertainty of total

A shared calibration effect moves all unit estimates together. It survives a census.

$$
u_g=200\cdot u_c
$$

$$
u_g\approx 200\times 2
$$

$$
u_g\approx 400\,\text{MWh}
$$

### Isolation standard uncertainty

Assume sampling deviations and the shared contribution are independent.

$$
u_i=\sqrt{{u_s}^{2}+{u_g}^{2}}
$$

$$
u_i\approx \sqrt{{148.59015}^{2}+{400}^{2}}
$$

$$
u_i\approx 426.7072\,\text{MWh}
$$

### Isolation relative half-width

Scale the approximate 95% half-width by planned savings. Use a normal planning approximation.

$$
R_i=\frac{100\cdot 1.96\cdot u_i}{S}
$$

$$
R_i\approx \frac{100\times 1.96\times 426.7072}{1600}
$$

$$
R_i\approx 52.271632\,\text{\%}
$$

### Whole-site relative half-width

Use a separate pilot estimate of whole-site standard uncertainty on the same annual savings basis.

$$
R_w=\frac{100\cdot 1.96\cdot u_w}{S}
$$

$$
R_w\approx \frac{100\times 1.96\times 350}{1600}
$$

$$
R_w\approx 42.875\,\text{\%}
$$

### Precision advantage of isolation

A positive difference favours the isolation design for precision.

$$
D=R_w-R_i
$$

$$
D\approx 42.875-52.271632
$$

$$
D\approx -9.3966317\,\text{percentage points}
$$

Isolation relative half-width = 52.2716 %. Sampling uncertainty of total = 148.59 MWh. The selected test fails. The common error alone sets a 49% relative half-width, already wider than the site estimate of 42.88%. Improve the measurement system before expanding the sample.

**Pitfall** · Sample only drives close to the control room.

An accessible subset can have a different duty profile. Preserve a complete sampling frame and randomize within appropriate groups.

**Pitfall** · Divide a shared calibration uncertainty by the square root of sample size.

A common error survives averaging. Quantify the effect remaining in the paired difference.

**Pitfall** · Choose the verification option from the quoted meter price alone.

Compare precision, interactions, data availability and lifecycle verification cost against the actual claim.

### Predict the map trial

Keep all case A settings except Units sampled without replacement = 170 units and SD of paired savings per unit = 21.5 MWh. How will Isolation relative half-width change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Units sampled without replacement set to 10 units. Keep the other inputs fixed. Find Isolation relative half-width (%).

1.2 · Use case A with Units sampled without replacement set to 60 units. Keep the other inputs fixed. Find Isolation relative half-width (%).

1.3 · Use case A with Units sampled without replacement set to 105 units. Keep the other inputs fixed. Find Isolation relative half-width (%).

1.4 · Use case A with Units sampled without replacement set to 155 units. Keep the other inputs fixed. Find Isolation relative half-width (%).

1.5 · Use case A with Units sampled without replacement set to 200 units. Keep the other inputs fixed. Find Isolation relative half-width (%).

## Practice 2

2.1 · Use case B with SD of paired savings per unit set to 2 MWh. Keep the other inputs fixed. Find Sampling uncertainty of total (MWh).

2.2 · Use case B with SD of paired savings per unit set to 7.5 MWh. Keep the other inputs fixed. Find Sampling uncertainty of total (MWh).

2.3 · Use case B with SD of paired savings per unit set to 13.5 MWh. Keep the other inputs fixed. Find Sampling uncertainty of total (MWh).

2.4 · Use case B with SD of paired savings per unit set to 19.5 MWh. Keep the other inputs fixed. Find Sampling uncertainty of total (MWh).

2.5 · Use case B with SD of paired savings per unit set to 25 MWh. Keep the other inputs fixed. Find Sampling uncertainty of total (MWh).

## Knowledge check

1. Which approach measures all relevant performance parameters across an isolated boundary?

- A. Option A by definition in every case
- B. Option C
- C. Option B
- D. Option D exclusively

2. Why measure the same drives before and after intervention?

- A. Pairing can remove persistent differences among units
- B. It guarantees independent calibration errors
- C. It eliminates every scheduling effect
- D. It replaces the need for an equipment list

3. Which uncertainty remains under a fleet census in the teaching model?

- A. Unobserved drives outside the sampled population list when the list is complete
- B. Probability of drawing the same unit twice without replacement
- C. Random selection of units
- D. Shared calibration contribution

4. Which event normally requires investigation as a non-routine change?

- A. Installation of an unrelated production line inside the monitored site boundary
- B. The planned reporting frequency
- C. A usual daily temperature variation within model coverage
- D. An existing scheduled weekly shutdown already modelled

5. Given Units sampled without replacement = 155 units, find Finite population multiplier.

- A. 0.9974969
- B. 0.4743416
- C. 0.2738613
- D. 1.332291

6. Given Isolation standard uncertainty = 578.96459305 MWh, Anticipated annual saving = 1000 MWh, find Isolation relative half-width.

- A. 29.53901 %
- B. 65.51601 %
- C. 196.548 %
- D. 113.4771 %

7. Given Whole-site relative half-width = 30.947368421 %, Isolation relative half-width = 13.050821418 %, find Precision advantage of isolation.

- A. -12.05082 percentage points
- B. 43.99819 percentage points
- C. 17.89655 percentage points
- D. 29.94737 percentage points

8. Given Cost per sampled unit = 420 CAD, Units sampled without replacement = 45 units, find Isolation study cost.

- A. 13221.32 CAD
- B. 22900 CAD
- C. 4009.333 CAD
- D. -14900 CAD

## Research extension

Write two competing verification plans for 200 drives in three duty groups. Specify the sampling frame, shared calibration test, operating covariates and exception rules. Compare total measurement cost at a common precision target and quantify the effect of an omitted auxiliary.

## References

- [US Dept. of Energy • Measurement and Verification Guidelines, Version 5.0](https://www.energy.gov/sites/default/files/2024-10/mv_guide_5_0.pdf)
- [Statistics Canada • Survey Methods and Practices](https://www150.statcan.gc.ca/n1/en/pub/12-587-x/12-587-x2003001-eng.pdf)
- [NIST • Law of propagation of uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty)

# EEC17 · Uncertainty and detectable savings

## Is the reported improvement distinguishable from noise?

- Calculate an interval for avoided energy over a specified reporting window.
- Distinguish serial correlation across weeks from covariance between persistent errors.
- Calculate the number of independent weeks that a correlated series of weekly readings represents.
- Defend the wording of a savings claim when uncertainty crosses a contractual threshold.

## State which energy difference was observed

The reporting meter registers an average of 116 MWh per week after a control change. A frozen model predicts 120 MWh per week under the same production and weather with the previous controls. Multiplying the difference by 16 gives 64 MWh of estimated avoided energy. Only one side of this comparison was measured on the reporting days. Uncertainty about what the old controls would have consumed remains even with an accurate revenue meter.

Define the claim over a specific interval. A precise estimate of the historical regression mean addresses uncertainty in a fitted relationship. Predicting the energy that would have occurred over a particular reporting period also requires allowance for ordinary deviations around that relationship. Keep a register of parameter, residual, adjustment and meter contributions. Include each once, with the appropriate dependence structure.

![EEC17 · Uncertainty and detectable savings](EEC17_equipment.svg)

Each matrix shows the first eight weeks of the 16-week calculation. The row and column select a pair of weeks. Darker blue means stronger positive correlation.

## Identify what can average away

Suppose one week includes an exceptional cleaning load and the next returns to normal. Independent disturbances tend to cancel when many weekly deviations are averaged. The standard deviation of the sum still grows with the square root of duration. It is the uncertainty of the mean that falls. This distinction matters when communicating a cumulative benefit in MWh alongside a weekly rate.

A changed meter multiplier or an uncertain correction applied identically to every week behaves differently. A shift of half a megawatt-hour in each weekly estimate moves the 16-week total by 8 MWh. More weeks do little to resolve that shared component. Correct known bias first and express the residual uncertainty in the correction. Treating a known fault as ordinary zero-mean noise can make a misleading estimate look precise.

![EEC17 · Uncertainty and detectable savings](EEC17_detail.svg)

Subtract 116 from 120 MWh for each week and multiply by 16. The midpoint is fixed. The whiskers extend 1.96 combined standard uncertainties on either side.

## Trace serial dependence to an operating state

A cooling loop can stay in an inefficient staging sequence for several weeks. Weather, inventory or production disturbances may also persist after the simple predictors have been removed. If an unusually high residual tends to be followed by another high residual, adjacent weeks provide less independent evidence than the sample count suggests. Inspect residuals in time order before applying a formula for independent observations.

This example uses a stationary first-order autoregressive process for the unexplained component. A one-week lag has correlation equal to the persistence setting. A two-week lag has its square. The scatter input is the standard deviation of the weekly process in operation. A statistical package may instead return the standard deviation of the new shock entering at each time step. Those two quantities differ whenever persistence is nonzero.

![EEC17 · Uncertainty and detectable savings](EEC17_study.svg)

Vary Reporting weeks with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Count pairs before approximating a long series

A window of 16 weeks contains 15 pairs one week apart and only one pair 15 weeks apart. Each pair contributes to the variance of the sum because the weekly errors move together. The diagonal contains the individual variances. Both triangles of the covariance matrix contain the pair contributions. Ignoring a triangle gives an incorrect variance even when the modelled correlations are correct.

A long-series approximation can distort a short reporting period with strong persistence. Use the actual pair counts. An effective sample size translates the random uncertainty of the observed mean into the number of independent weeks with the same marginal scatter. It can be fractional. That number is an explanatory comparison for the random component. It is insufficient to determine a valid small-sample critical value for a fitted model.

![When sixteen weeks behave like two](EEC17_principle.svg)

**Figure 4 · When sixteen weeks behave like two.** Lower endpoint falls by 70.59 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Correlation can increase or decrease the uncertainty

Serially correlated residuals enter a sum with the same sign, so positive correlation raises its variance. Baseline and reporting errors enter the savings difference with opposite signs. A positively correlated component in the two measurements can partly cancel. Determine which quantities enter with which sign before assigning an error budget.

For example, a common additive calibration offset affecting both estimates equally cancels in their difference. A meter replaced between periods may lose that cancellation. A shared proportional scale factor on two different energy values leaves some error on the difference even when the underlying scale uncertainty is identical. Estimate the sensitivity to that factor explicitly. The simulator’s correlation slider represents dependence of two already expressed weekly uncertainty contributions.

![When does the lower endpoint become positive?](EEC17_decision.svg)

**Figure 5 · When does the lower endpoint become positive?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require the lower endpoint to reach zero. A strictly positive endpoint is needed to exclude zero.

![Operating map · Lower endpoint](EEC17_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Reporting weeks and vertically for Lag-one residual correlation. Require the lower endpoint to reach zero. A strictly positive endpoint is needed to exclude zero. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Match the interval to the decision

A positive estimate with a lower endpoint below zero is compatible with a range of outcomes under this uncertainty model. It is inappropriate to translate that observation into either a guaranteed gain or proof of no saving. If payment requires a minimum saving, compare the entire pre-agreed interval or decision statistic with that threshold. Merely excluding zero may be insufficient.

When uncertainty prevents a decision, ask what dominates it. More independent operation can reduce a random component, while a second calibrated reference can reduce a shared contribution. A structural change in production can invalidate the model itself. Neither a longer time series nor an extra decimal place repairs that problem. Report the estimated saving, the interval, assumptions and the next evidence that could materially change the conclusion.

## Scope

Assume a stationary first-order autoregressive residual process with known marginal standard deviation, normal errors and two persistent offsets independent of that process. Account separately for model selection, uncertain parameters and structural changes before granting a field guarantee.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $B$ | Adjusted baseline per week | MWh | baseline |
| $A$ | Mean reporting use per week | MWh | reading |
| $n$ | Reporting weeks | weeks | weeks |
| $s$ | Weekly residual SD | MWh | scatter |
| $\phi$ | Lag-one residual correlation | 1 | persistence |
| $u_b$ | Persistent baseline uncertainty per week | MWh | common |
| $u_m$ | Persistent reporting meter uncertainty per week | MWh | meter |
| $\rho$ | Correlation of persistent errors | 1 | correlation |
| $S$ | Avoided energy over reporting period | MWh | saving |
| $L$ | Sum of weighted lag correlations | 1 | lag |
| $V$ | Variance multiplier for the sum | 1 | inflation |
| $u_r$ | Random prediction uncertainty | MWh | randompart |
| $u_s$ | Persistent uncertainty of the difference | MWh | shared |
| $u$ | Combined standard uncertainty | MWh | combined |
| $W$ | Approximate 95% half-width | MWh | width |
| $S_l$ | Lower endpoint | MWh | lower |
| $S_h$ | Upper endpoint | MWh | upper |
| $n_e$ | Equivalent independent weeks | weeks | effective |
| $d$ | Weekly saving to clear zero | MWh | detect |

Covariance terms use squared energy. Take a square root only after summing variances and covariance contributions.

$$
S=\left(B-A\right)\cdot n
$$

Compare adjusted and observed means over the same weeks. Positive values denote avoided energy.

$$
L=\frac{\phi\cdot \left(n\cdot \left(1-\phi\right)-1+{\phi}^{n}\right)}{{\left(1-\phi\right)}^{2}}
$$

Sum each positive lag correlation once per pair of weeks that far apart.

$$
V=n+2\cdot L
$$

Count the diagonal terms and both triangles of the covariance matrix.

$$
u_r=s\cdot \sqrt{V}
$$

Use marginal weekly residual standard deviation and the finite-window variance multiplier.

$$
u_s=n\cdot \sqrt{{\left(u_b-u_m\right)}^{2}+2\cdot u_b\cdot u_m\cdot \left(1-\rho\right)}
$$

Persistent offsets scale with duration. This nonnegative variance form avoids round-off error near perfect correlation.

$$
u=\sqrt{{u_r}^{2}+{u_s}^{2}}
$$

The residual process is assumed independent of both persistent sources.

$$
W=1.96\cdot u
$$

Apply the two-sided normal multiplier to the standard uncertainty of the full interval.

$$
S_l=S-W
$$

A positive lower endpoint supports a positive effect conditional on this model and the stated boundary.

$$
S_h=S+W
$$

Keep the upper endpoint even when the interval crosses zero.

$$
n_e=\frac{{n}^{2}}{V}
$$

Equate the random variance of the mean to that of independent weeks. Persistent errors are excluded.

$$
d=\frac{W}{n}
$$

Divide the interval half-width by the number of weeks. This is a reporting threshold at the assumed precision, not a statistical power calculation.

## Derivation

### Build the covariance sum

For random weekly errors with variance $s^2$ and correlation $\phi^h$ at lag $h$, write $\operatorname{Var}(\sum e_t)=s^2[n+2\sum_{h=1}^{n-1}(n-h)\phi^h]$. There are $n-h$ distinct pairs at lag $h$. Each unordered pair contributes twice when the sum is squared.

### Evaluate the finite lag sum

Let $L=\sum_{h=1}^{n-1}(n-h)\phi^h$. Subtract $\phi L$ to obtain $(1-\phi)L=(n-1)\phi-\sum_{h=2}^{n}\phi^h$. Evaluate the geometric sum and simplify to $L=\phi[n(1-\phi)-1+\phi^n]/(1-\phi)^2$. At zero persistence only the diagonal variance remains.

### Combine persistent and random contributions

A shared weekly difference has variance $u_b^2+u_m^2-2\rho u_bu_m$. Multiply by $n^2$ to express uncertainty of the total. Add $s^2(n+2L)$ for independent residual variation. Under the stated normal model, the interval is $S\pm1.96u$. Its coverage depends on the assumed uncertainties and model being applicable.

## Go deeper

### Recover the innovation scale

For $e_t=\phi e_{t-1}+z_t$ with independent shocks, stationarity gives $s^2=\phi^2s^2+\sigma_z^2$. At $\phi=0.8$ and marginal scatter 6 MWh, the shock standard deviation is $6\sqrt{1-0.8^2}=3.6$ MWh. Supplying 6 as the shock scale would instead imply 10 MWh of marginal scatter.

### Compare a finite window with the long-run approximation

Equating the variance of the observed mean with $s^2/n_e$ yields $n_e=n^2/(n+2L)$. At 16 weeks and persistence 0.8, the exact value is 2.44. The long-series estimate $n(1-\phi)/(1+\phi)$ gives 1.78. Boundary effects matter here. As persistence approaches one at fixed duration, the exact count tends to one.

### Separate an observed threshold from design power

A lower bound above zero requires a measured saving greater than $1.96u$. If repeated estimates are normal with true mean exactly at that threshold, only half will exceed it. To obtain an 80% chance of exceeding the same cutoff at fixed uncertainty, the true saving must be about $(1.96+0.842)u$. Recompute uncertainty when changing study length.

## Independent weekly residuals

Over 16 weeks the adjusted mean baseline is 120 MWh and reported consumption averages 116 MWh. Weekly residuals have 6 MWh standard deviation and are independent.

- Adjusted baseline per week  $B=120\,\text{MWh}$
- Mean reporting use per week  $A=116\,\text{MWh}$
- Reporting weeks  $n=16\,\text{weeks}$
- Weekly residual SD  $s=6\,\text{MWh}$
- Lag-one residual correlation  $\phi=0$
- Persistent baseline uncertainty per week  $u_b=0.5\,\text{MWh}$
- Persistent reporting meter uncertainty per week  $u_m=0.5\,\text{MWh}$
- Correlation of persistent errors  $\rho=0$

### Avoided energy over reporting period

Compare adjusted and observed means over the same weeks. Positive values denote avoided energy.

$$
S=\left(B-A\right)\cdot n
$$

$$
S\approx \left(120-116\right)\times 16
$$

$$
S\approx 64\,\text{MWh}
$$

### Sum of weighted lag correlations

Sum each positive lag correlation once per pair of weeks that far apart.

$$
L=\frac{\phi\cdot \left(n\cdot \left(1-\phi\right)-1+{\phi}^{n}\right)}{{\left(1-\phi\right)}^{2}}
$$

$$
L\approx \frac{0\times \left(16\times \left(1-0\right)-1+{0}^{16}\right)}{{\left(1-0\right)}^{2}}
$$

$$
L\approx 0
$$

### Variance multiplier for the sum

Count the diagonal terms and both triangles of the covariance matrix.

$$
V=n+2\cdot L
$$

$$
V\approx 16+2\times 0
$$

$$
V\approx 16
$$

### Random prediction uncertainty

Use marginal weekly residual standard deviation and the finite-window variance multiplier.

$$
u_r=s\cdot \sqrt{V}
$$

$$
u_r\approx 6\times \sqrt{16}
$$

$$
u_r\approx 24\,\text{MWh}
$$

### Persistent uncertainty of the difference

Persistent offsets scale with duration. This nonnegative variance form avoids round-off error near perfect correlation.

$$
u_s=n\cdot \sqrt{{\left(u_b-u_m\right)}^{2}+2\cdot u_b\cdot u_m\cdot \left(1-\rho\right)}
$$

$$
u_s\approx 16\times \sqrt{{\left(0.5-0.5\right)}^{2}+2\times 0.5\times 0.5\times \left(1-0\right)}
$$

$$
u_s\approx 11.313708\,\text{MWh}
$$

### Combined standard uncertainty

The residual process is assumed independent of both persistent sources.

$$
u=\sqrt{{u_r}^{2}+{u_s}^{2}}
$$

$$
u\approx \sqrt{{24}^{2}+{11.313708}^{2}}
$$

$$
u\approx 26.532998\,\text{MWh}
$$

### Approximate 95% half-width

Apply the two-sided normal multiplier to the standard uncertainty of the full interval.

$$
W=1.96\cdot u
$$

$$
W\approx 1.96\times 26.532998
$$

$$
W\approx 52.004677\,\text{MWh}
$$

### Lower endpoint

A positive lower endpoint supports a positive effect conditional on this model and the stated boundary.

$$
S_l=S-W
$$

$$
S_l\approx 64-52.004677
$$

$$
S_l\approx 11.995323\,\text{MWh}
$$

### Upper endpoint

Keep the upper endpoint even when the interval crosses zero.

$$
S_h=S+W
$$

$$
S_h\approx 64+52.004677
$$

$$
S_h\approx 116.00468\,\text{MWh}
$$

### Equivalent independent weeks

Equate the random variance of the mean to that of independent weeks. Persistent errors are excluded.

$$
n_e=\frac{{n}^{2}}{V}
$$

$$
n_e\approx \frac{{16}^{2}}{16}
$$

$$
n_e\approx 16\,\text{weeks}
$$

### Weekly saving to clear zero

Divide the interval half-width by the number of weeks. This is a reporting threshold at the assumed precision, not a statistical power calculation.

$$
d=\frac{W}{n}
$$

$$
d\approx \frac{52.004677}{16}
$$

$$
d\approx 3.2502923\,\text{MWh}
$$

The estimated saving is 64 MWh. The approximate 95% interval runs from 12 to 116 MWh. A positive effect is supported if the model, adjustments and physical scope hold.

## A long-lived control disturbance

Keep the weekly readings and marginal standard deviation fixed. A sustained disturbance makes successive residuals correlated at 0.8.

- Adjusted baseline per week  $B=120\,\text{MWh}$
- Mean reporting use per week  $A=116\,\text{MWh}$
- Reporting weeks  $n=16\,\text{weeks}$
- Weekly residual SD  $s=6\,\text{MWh}$
- Lag-one residual correlation  $\phi=0.8$
- Persistent baseline uncertainty per week  $u_b=0.5\,\text{MWh}$
- Persistent reporting meter uncertainty per week  $u_m=0.5\,\text{MWh}$
- Correlation of persistent errors  $\rho=0$

### Avoided energy over reporting period

Compare adjusted and observed means over the same weeks. Positive values denote avoided energy.

$$
S=\left(B-A\right)\cdot n
$$

$$
S\approx \left(120-116\right)\times 16
$$

$$
S\approx 64\,\text{MWh}
$$

### Sum of weighted lag correlations

Sum each positive lag correlation once per pair of weeks that far apart.

$$
L=\frac{\phi\cdot \left(n\cdot \left(1-\phi\right)-1+{\phi}^{n}\right)}{{\left(1-\phi\right)}^{2}}
$$

$$
L\approx \frac{0.8\times \left(16\times \left(1-0.8\right)-1+{0.8}^{16}\right)}{{\left(1-0.8\right)}^{2}}
$$

$$
L\approx 44.56295
$$

### Variance multiplier for the sum

Count the diagonal terms and both triangles of the covariance matrix.

$$
V=n+2\cdot L
$$

$$
V\approx 16+2\times 44.56295
$$

$$
V\approx 105.1259
$$

### Random prediction uncertainty

Use marginal weekly residual standard deviation and the finite-window variance multiplier.

$$
u_r=s\cdot \sqrt{V}
$$

$$
u_r\approx 6\times \sqrt{105.1259}
$$

$$
u_r\approx 61.518553\,\text{MWh}
$$

### Persistent uncertainty of the difference

Persistent offsets scale with duration. This nonnegative variance form avoids round-off error near perfect correlation.

$$
u_s=n\cdot \sqrt{{\left(u_b-u_m\right)}^{2}+2\cdot u_b\cdot u_m\cdot \left(1-\rho\right)}
$$

$$
u_s\approx 16\times \sqrt{{\left(0.5-0.5\right)}^{2}+2\times 0.5\times 0.5\times \left(1-0\right)}
$$

$$
u_s\approx 11.313708\,\text{MWh}
$$

### Combined standard uncertainty

The residual process is assumed independent of both persistent sources.

$$
u=\sqrt{{u_r}^{2}+{u_s}^{2}}
$$

$$
u\approx \sqrt{{61.518553}^{2}+{11.313708}^{2}}
$$

$$
u\approx 62.550239\,\text{MWh}
$$

### Approximate 95% half-width

Apply the two-sided normal multiplier to the standard uncertainty of the full interval.

$$
W=1.96\cdot u
$$

$$
W\approx 1.96\times 62.550239
$$

$$
W\approx 122.59847\,\text{MWh}
$$

### Lower endpoint

A positive lower endpoint supports a positive effect conditional on this model and the stated boundary.

$$
S_l=S-W
$$

$$
S_l\approx 64-122.59847
$$

$$
S_l\approx -58.598468\,\text{MWh}
$$

### Upper endpoint

Keep the upper endpoint even when the interval crosses zero.

$$
S_h=S+W
$$

$$
S_h\approx 64+122.59847
$$

$$
S_h\approx 186.59847\,\text{MWh}
$$

### Equivalent independent weeks

Equate the random variance of the mean to that of independent weeks. Persistent errors are excluded.

$$
n_e=\frac{{n}^{2}}{V}
$$

$$
n_e\approx \frac{{16}^{2}}{105.1259}
$$

$$
n_e\approx 2.4351753\,\text{weeks}
$$

### Weekly saving to clear zero

Divide the interval half-width by the number of weeks. This is a reporting threshold at the assumed precision, not a statistical power calculation.

$$
d=\frac{W}{n}
$$

$$
d\approx \frac{122.59847}{16}
$$

$$
d\approx 7.6624043\,\text{MWh}
$$

The same 64 MWh estimate now has a lower bound below zero. Only about 2.44 independent weeks remain for the random component. Qualify the result and investigate the persistence.

## Plant Reality

### Sixteen weekly readings do not give sixteen independent tests

Each week appears to save 4 MWh. The plant historian shows runs of positive and negative residuals lasting several weeks. The contractor treats each reading as independent and presents a positive lower endpoint. A reviewer examines the covariance structure.

For the accumulated saving, each lag contributes a covariance term for every pair at that separation. Positive persistence increases the uncertainty of the sum. Calibration errors that remain fixed throughout the period contribute in proportion to duration. Neither component vanishes simply because the interval count increases.

Reconcile the field readings · Case B

### Equivalent independent weeks

Equate the random variance of the mean to that of independent weeks. Persistent errors are excluded.

$$
n_e=\frac{{n}^{2}}{V}
$$

$$
n_e\approx \frac{{16}^{2}}{105.1259}
$$

$$
n_e\approx 2.4351753\,\text{weeks}
$$

### Random prediction uncertainty

Use marginal weekly residual standard deviation and the finite-window variance multiplier.

$$
u_r=s\cdot \sqrt{V}
$$

$$
u_r\approx 6\times \sqrt{105.1259}
$$

$$
u_r\approx 61.518553\,\text{MWh}
$$

### Approximate 95% half-width

Apply the two-sided normal multiplier to the standard uncertainty of the full interval.

$$
W=1.96\cdot u
$$

$$
W\approx 1.96\times 62.550239
$$

$$
W\approx 122.59847\,\text{MWh}
$$

### Lower endpoint

A positive lower endpoint supports a positive effect conditional on this model and the stated boundary.

$$
S_l=S-W
$$

$$
S_l\approx 64-122.59847
$$

$$
S_l\approx -58.598468\,\text{MWh}
$$

### What to measure

Plot residuals by production campaign and weather regime before fitting a correlation coefficient. An untreated structural break can masquerade as persistence. Compare blocked resampling with the finite-series calculation and check the meter calibration history for a shared reference.

### Operating decision

At persistence 0.8 the effective random sample is about 2.44 independent weeks. The lower endpoint falls below zero despite the same 64 MWh central estimate. Withhold an unconditional claim and obtain evidence from additional operating regimes or a better-isolated measurement boundary.

## Lab

Combine baseline and meter uncertainty, examine correlation and decide whether the evidence supports a claim.

Require the lower endpoint to reach zero. A strictly positive endpoint is needed to exclude zero.

State the savings interval and the one additional measurement that would change your decision.

## Check your reasoning

### Does this evidence earn the payment?

An auditor quotes 64 MWh saved with an interval from 12 to 116 MWh. A payment requires at least 40 MWh supported by the lower bound.

The estimate exceeds 40 MWh by 24 MWh, but the lower bound misses the contractual minimum by 28 MWh. Report evidence for positive savings while withholding the stronger contractual claim.

### How large is their contribution over 16 weeks?

Two persistent weekly contributions each have 0.5 MWh standard uncertainty and correlation 0.8.

The difference variance is 0.25 plus 0.25 minus 0.40, or 0.10 MWh² per weekly estimate. Multiply its square root by 16 for a 5.06 MWh standard uncertainty of the total. Verify the common calibration history before claiming cancellation.

### How badly does independence understate random uncertainty over 16 weeks?

A model reports a weekly residual scatter of 6 MWh and lag-one correlation of 0.8.

The independent calculation gives 6 times 4, or 24 MWh. The finite covariance multiplier is 105.126. Its square root times 6 gives 61.52 MWh, about 2.56 times the independent result.

### Do 19 reporting weeks distinguish a positive saving from zero?

Start from case A. Set Reporting weeks = 19 weeks, Lag-one residual correlation = 0.3. Require the lower endpoint to reach zero. A strictly positive endpoint is needed to exclude zero.

### Avoided energy over reporting period

Compare adjusted and observed means over the same weeks. Positive values denote avoided energy.

$$
S=\left(B-A\right)\cdot n
$$

$$
S\approx \left(120-116\right)\times 19
$$

$$
S\approx 76\,\text{MWh}
$$

### Sum of weighted lag correlations

Sum each positive lag correlation once per pair of weeks that far apart.

$$
L=\frac{\phi\cdot \left(n\cdot \left(1-\phi\right)-1+{\phi}^{n}\right)}{{\left(1-\phi\right)}^{2}}
$$

$$
L\approx \frac{0.3\times \left(19\times \left(1-0.3\right)-1+{0.3}^{19}\right)}{{\left(1-0.3\right)}^{2}}
$$

$$
L\approx 7.5306122
$$

### Variance multiplier for the sum

Count the diagonal terms and both triangles of the covariance matrix.

$$
V=n+2\cdot L
$$

$$
V\approx 19+2\times 7.5306122
$$

$$
V\approx 34.061224
$$

### Random prediction uncertainty

Use marginal weekly residual standard deviation and the finite-window variance multiplier.

$$
u_r=s\cdot \sqrt{V}
$$

$$
u_r\approx 6\times \sqrt{34.061224}
$$

$$
u_r\approx 35.017197\,\text{MWh}
$$

### Persistent uncertainty of the difference

Persistent offsets scale with duration. This nonnegative variance form avoids round-off error near perfect correlation.

$$
u_s=n\cdot \sqrt{{\left(u_b-u_m\right)}^{2}+2\cdot u_b\cdot u_m\cdot \left(1-\rho\right)}
$$

$$
u_s\approx 19\times \sqrt{{\left(0.5-0.5\right)}^{2}+2\times 0.5\times 0.5\times \left(1-0\right)}
$$

$$
u_s\approx 13.435029\,\text{MWh}
$$

### Combined standard uncertainty

The residual process is assumed independent of both persistent sources.

$$
u=\sqrt{{u_r}^{2}+{u_s}^{2}}
$$

$$
u\approx \sqrt{{35.017197}^{2}+{13.435029}^{2}}
$$

$$
u\approx 37.506054\,\text{MWh}
$$

### Approximate 95% half-width

Apply the two-sided normal multiplier to the standard uncertainty of the full interval.

$$
W=1.96\cdot u
$$

$$
W\approx 1.96\times 37.506054
$$

$$
W\approx 73.511866\,\text{MWh}
$$

### Lower endpoint

A positive lower endpoint supports a positive effect conditional on this model and the stated boundary.

$$
S_l=S-W
$$

$$
S_l\approx 76-73.511866
$$

$$
S_l\approx 2.4881343\,\text{MWh}
$$

Lower endpoint = 2.48813 MWh. Approximate 95% half-width = 73.5119 MWh. The selected test passes. The lower endpoint is positive by just 2.49 MWh. The interval excludes zero under this model. Test the sensitivity of that conclusion to estimated persistence.

### Does a longer series settle the claim when weekly errors persist?

Start from case B. Set Reporting weeks = 41 weeks, Lag-one residual correlation = 0.7. Require the lower endpoint to reach zero. A strictly positive endpoint is needed to exclude zero.

### Avoided energy over reporting period

Compare adjusted and observed means over the same weeks. Positive values denote avoided energy.

$$
S=\left(B-A\right)\cdot n
$$

$$
S\approx \left(120-116\right)\times 41
$$

$$
S\approx 164\,\text{MWh}
$$

### Sum of weighted lag correlations

Sum each positive lag correlation once per pair of weeks that far apart.

$$
L=\frac{\phi\cdot \left(n\cdot \left(1-\phi\right)-1+{\phi}^{n}\right)}{{\left(1-\phi\right)}^{2}}
$$

$$
L\approx \frac{0.7\times \left(41\times \left(1-0.7\right)-1+{0.7}^{41}\right)}{{\left(1-0.7\right)}^{2}}
$$

$$
L\approx 87.888892
$$

### Variance multiplier for the sum

Count the diagonal terms and both triangles of the covariance matrix.

$$
V=n+2\cdot L
$$

$$
V\approx 41+2\times 87.888892
$$

$$
V\approx 216.77778
$$

### Random prediction uncertainty

Use marginal weekly residual standard deviation and the finite-window variance multiplier.

$$
u_r=s\cdot \sqrt{V}
$$

$$
u_r\approx 6\times \sqrt{216.77778}
$$

$$
u_r\approx 88.340253\,\text{MWh}
$$

### Persistent uncertainty of the difference

Persistent offsets scale with duration. This nonnegative variance form avoids round-off error near perfect correlation.

$$
u_s=n\cdot \sqrt{{\left(u_b-u_m\right)}^{2}+2\cdot u_b\cdot u_m\cdot \left(1-\rho\right)}
$$

$$
u_s\approx 41\times \sqrt{{\left(0.5-0.5\right)}^{2}+2\times 0.5\times 0.5\times \left(1-0\right)}
$$

$$
u_s\approx 28.991378\,\text{MWh}
$$

### Combined standard uncertainty

The residual process is assumed independent of both persistent sources.

$$
u=\sqrt{{u_r}^{2}+{u_s}^{2}}
$$

$$
u\approx \sqrt{{88.340253}^{2}+{28.991378}^{2}}
$$

$$
u\approx 92.975805\,\text{MWh}
$$

### Approximate 95% half-width

Apply the two-sided normal multiplier to the standard uncertainty of the full interval.

$$
W=1.96\cdot u
$$

$$
W\approx 1.96\times 92.975805
$$

$$
W\approx 182.23258\,\text{MWh}
$$

### Lower endpoint

A positive lower endpoint supports a positive effect conditional on this model and the stated boundary.

$$
S_l=S-W
$$

$$
S_l\approx 164-182.23258
$$

$$
S_l\approx -18.232577\,\text{MWh}
$$

Lower endpoint = -18.2326 MWh. Approximate 95% half-width = 182.233 MWh. The selected test fails. Even 41 reported weeks yield only about 7.75 independent weeks for the random component. The lower endpoint is negative, so the evidence cannot exclude zero saving.

**Pitfall** · Use the confidence interval for a fitted mean as a complete savings interval.

Include future residual variation, model uncertainty and independent measurement effects on the appropriate basis.

**Pitfall** · Count the same meter uncertainty twice.

Determine which measurement noise is already represented by the residual scatter before adding a separate term.

**Pitfall** · Treat every observation as independent after aggregation.

Weekly totals can still retain serial dependence. Inspect their residual correlation and physical operating cycles.

### Predict the map trial

Keep all case A settings except Reporting weeks = 44 weeks and Lag-one residual correlation = 0.8. How will Lower endpoint change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Reporting weeks set to 4 weeks. Keep the other inputs fixed. Find Lower endpoint (MWh).

1.2 · Use case A with Reporting weeks set to 17 weeks. Keep the other inputs fixed. Find Lower endpoint (MWh).

1.3 · Use case A with Reporting weeks set to 29 weeks. Keep the other inputs fixed. Find Lower endpoint (MWh).

1.4 · Use case A with Reporting weeks set to 40 weeks. Keep the other inputs fixed. Find Lower endpoint (MWh).

1.5 · Use case A with Reporting weeks set to 52 weeks. Keep the other inputs fixed. Find Lower endpoint (MWh).

## Practice 2

2.1 · Use case B with Lag-one residual correlation set to 0.05. Keep the other inputs fixed. Find Approximate 95% half-width (MWh).

2.2 · Use case B with Lag-one residual correlation set to 0.25. Keep the other inputs fixed. Find Approximate 95% half-width (MWh).

2.3 · Use case B with Lag-one residual correlation set to 0.45. Keep the other inputs fixed. Find Approximate 95% half-width (MWh).

2.4 · Use case B with Lag-one residual correlation set to 0.7. Keep the other inputs fixed. Find Approximate 95% half-width (MWh).

2.5 · Use case B with Lag-one residual correlation set to 0.95. Keep the other inputs fixed. Find Approximate 95% half-width (MWh).

## Knowledge check

1. What happens to effective independent weeks as positive persistence increases at fixed duration?

- A. They remain equal to the calendar count
- B. They decrease
- C. They increase
- D. They become negative

2. When can two persistent uncertainty terms cancel exactly in this model?

- A. Equal magnitudes and perfect negative correlation
- B. Equal magnitudes and perfect positive correlation
- C. Any two independent terms
- D. Any two terms from the same manufacturer

3. What does an interval spanning zero establish?

- A. The evidence does not resolve the sign at the stated interval level
- B. The meter must be defective
- C. Savings are exactly zero
- D. Savings are definitely positive

4. Which intervention directly addresses a dominant shared calibration contribution?

- A. Plotting cumulative estimated savings alone
- B. Duplicating every data row
- C. Shortening the billing interval without changing equipment
- D. An independent reference comparison

5. Given Reporting weeks = 18 weeks, Sum of weighted lag correlations = 16.000007629, find Variance multiplier for the sum.

- A. 18.125
- B. -14.00002
- C. 50.00002
- D. 33.00002

6. Given Random prediction uncertainty = 42.884858763 MWh, Persistent uncertainty of the difference = 81.873072496 MWh, find Combined standard uncertainty.

- A. 53.36138 MWh
- B. 42.89652 MWh
- C. 81.87918 MWh
- D. 92.42462 MWh

7. Given Avoided energy over reporting period = -56 MWh, Approximate 95% half-width = 160.64167732 MWh, find Upper endpoint.

- A. 161.6417 MWh
- B. -55 MWh
- C. 104.6417 MWh
- D. -216.6417 MWh

8. Given Approximate 95% half-width = 28.165411412 MWh, Reporting weeks = 10 weeks, find Weekly saving to clear zero.

- A. 2.816541 MWh
- B. 0.1 MWh
- C. 28.16541 MWh
- D. 1.626131 MWh

## Research extension

Simulate 5,000 reporting windows from a stationary autoregressive process with persistent meter contributions. Compare empirical interval coverage under independent and correlated assumptions. Repeat with estimated persistence and an unmodelled operating shift. Report where additional data improve the decision.

## References

- [NIST • Autocorrelation plot](https://www.itl.nist.gov/div898/handbook/eda/section3/eda331.htm)
- [NIST • Law of propagation of uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty)
- [US Dept. of Energy • Measurement and Verification Guidelines, Version 5.0](https://www.energy.gov/sites/default/files/2024-10/mv_guide_5_0.pdf)

# EEC18 · Retrofit interactions and sequencing

## Why do two good projects save less together?

- Identify overlapping duty in independently proposed savings estimates.
- Rebuild residual thermal demand and split it between heat sources.
- Calculate changes in fuel, electrical import and available capacity.
- Select a retrofit sequence and defend its energy allocation.

## Start from the service that must survive

Three contractors submit proposals for the same heated process. One estimates heat loss through the enclosure. Another sizes exhaust recovery using the current production rate. A third proposes a heat pump for the entire original load. Each proposal can be internally consistent and still overstate the benefit available in a combined project. All three depend on what remains of one thermal duty.

Record the useful service at the process boundary before comparing purchased energy. In the classroom plant a product must leave at prescribed temperature and throughput. Avoidable loss forms part of the original useful-side equipment duty. Insulation lowers the heat supplied to meet the same production requirement. It cannot eliminate the product’s minimum enthalpy rise. Treat the slider as an assessed fraction of total duty and verify that much avoidable loss exists.

![EEC18 · Retrofit interactions and sequencing](EEC18_equipment.svg)

Each row accounts for the same 1,200 kW. Reading across the last row avoids giving the same heat saving to two different measures.

## Distinguish heat avoided from heat supplied differently

Insulation reduces the amount of heat that has to cross into the equipment. Recovery supplies part of what remains from an internal stream. Electrification changes the purchased carriers used to provide the final portion. Keeping these three quantities separate makes it possible to identify a smaller heat pump, a lower boiler load or a larger electrical connection requirement without mixing thermal and electrical kilowatts.

The model assumes a recoverable exhaust resource proportional to the post-insulation heating duty. A 25% reduction in a 1,200 kW thermal load leaves 900 kW. A recovery fraction of 40% now yields 360 kW. Pricing the original 480 kW recovery estimate alongside the full insulation credit counts 120 kW twice. This proportional dependence is a stated mechanism of the case. A separately heated upstream stream could preserve the available heat instead.

![EEC18 · Retrofit interactions and sequencing](EEC18_detail.svg)

The import limit is 1,100 kW. Lower annual energy use does not establish that the site can carry the new coincident load.

## Installation order and allocation are different questions

Apply insulation first and assign its contractor 300 kW. Recovery then earns 360 kW. Reverse the bookkeeping order and recovery initially earns 480 kW, while insulation earns a further 180 kW after the recovery estimate is resized. Each sequence produces 660 kW of combined reduction because both fractional transformations act on the same duty.

An actual installation decision can introduce different results. Purchasing a fixed exchanger before insulating may leave excess area, changed approach temperatures or inadequate control range. Buying a heat pump for the original peak can leave it cycling at low load after the reductions. Preserve separate calculations for physical design, contractual attribution and implementation timing. An accounting rule can divide a benefit between contractors. It cannot resize equipment already purchased.

![EEC18 · Retrofit interactions and sequencing](EEC18_study.svg)

Vary Fraction of useful duty avoided by insulation with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points.

## A heat pump still needs a source

A heating COP of three means each electrical kilowatt consumed supplies three kilowatts of useful heat at the assumed conditions. The missing two kilowatts cross into the heat pump at its low-temperature side. In case A the residual heat is 540 kW. Of that, 180 kW enters as electricity and 360 kW must be extracted from a suitable independent stream.

If a proposed evaporator draws from the same exhaust used by the recovery exchanger, assigning the full original exhaust enthalpy to both units violates the source balance. Determine the remaining temperature and enthalpy after direct recovery. The cooler source can also increase compressor lift and reduce COP. Measure the two sides simultaneously and check minimum approach temperatures before crediting both projects in the same hour.

![One heat duty, two electrical outcomes](EEC18_principle.svg)

**Figure 4 · One heat duty, two electrical outcomes.** Net purchased site power avoided falls by 90 kW from A to B. The last column gives B minus A. Differences use unrounded values.

## A site can save energy and overload its feeder

The original boiler draws 1,500 kW of fuel energy for a 1,200 kW duty at 80% efficiency. Replacing this fuel input with a smaller electrical input lowers purchased site energy. The new load nevertheless appears on an electrical meter that previously supplied other equipment. A recovery pump drawing 4% of recovered thermal power adds 14.4 kW even if the heat pump is stopped.

At COP three, the 850 kW background rises to 1,044.4 kW. At COP two the same production pushes import above the 1,100 kW connection limit. Both cases show substantial site energy reduction. A proposal can thus pass the annual conservation screen and fail in one cold operating block. A real feeder assessment also needs reactive demand, actual voltage and allowable current. The real-power limit here represents only one constraint.

![How much purchased power does the package avoid?](EEC18_decision.svg)

**Figure 5 · How much purchased power does the package avoid?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Keep simultaneous grid import at or below 1,100 kW. Check the availability of source heat independently. Use the operating map to check the decision criteria.

![Operating map · Net purchased site power avoided](EEC18_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Fraction of useful duty avoided by insulation and vertically for Recoverable fraction of remaining duty. Keep simultaneous grid import at or below 1,100 kW. Check the availability of source heat independently. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Hand the residual load to the next design team

Create one row per synchronized interval. Preserve production, useful duty, independently available source heat, COP, background electricity and recovery availability. For each row calculate the retained fuel demand and electrical import separately. A duration curve can display hours above a threshold but loses the order of events needed to assess battery recharge or thermal storage recovery.

Compare the revised energy totals with independent measurements. If the package experiences cleaning outages, restore the unrecovered thermal duty in those hours and check whether backup equipment can carry it. Apply carrier-specific tariffs and emissions factors after the physical ledger is complete. Electricity and fuel receive equal energy weights in this particular site balance. Equal financial value, primary energy or climate effect does not follow from that convention.

## Scope

Single coincident interval with proportional recovery, independent heat-pump source, fixed COP and no turndown penalty. Confirm physical availability of losses, heat quality, equipment ratings, electrical kVA and all relevant intervals before committing.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $f$ | Fraction of useful duty avoided by insulation | 1 | insul |
| $r$ | Recoverable fraction of remaining duty | 1 | recovery |
| $C$ | Heat-pump heating COP | 1 | cop |
| $a$ | Recovery pump electricity per heat transferred | 1 | aux |
| $Q$ | Original useful duty | kW | heat |
| $e$ | Electrified fraction of residual duty | 1 | share |
| $P_o$ | Other coincident power | kW | other |
| $F_o$ | Original boiler input | kW | fuel |
| $Q_i$ | Insulation heat saving | kW | reduce |
| $Q_a$ | Recovery heat if installed alone | kW | alone |
| $Q_r$ | Recovery heat after insulation | kW | joint |
| $I$ | Double-counted useful heat | kW | overlap |
| $Q_n$ | Residual heat to supply | kW | residual |
| $F_n$ | Retained fuel rate | kW | boiler |
| $P_h$ | Heat pump plus recovery electricity | kW | electric |
| $Q_s$ | Independent source heat required | kW | source |
| $S$ | Net purchased site power avoided | kW | saving |
| $P_g$ | New coincident import | kW | grid |
| $G$ | Capacity margin | kW | margin |

The heat pump uses kW of electricity and kW of source heat to deliver kW of useful heat. Only electrical inputs enter the feeder check.

$$
F_o=\frac{Q}{0.8}
$$

Use 80% efficiency on a lower heating value basis.

$$
Q_i=Q\cdot f
$$

Here the selected fraction applies to the original total duty.

$$
Q_a=Q\cdot r
$$

An exhaust stream scales with heating duty in this case.

$$
Q_r=\left(Q-Q_i\right)\cdot r
$$

Resize recovery for the smaller exhaust and sink loads.

$$
I=Q_a-Q_r
$$

The overlap removes part of the sum of independent estimates.

$$
Q_n=Q-Q_i-Q_r
$$

The heat pump and retained boiler split this duty.

$$
F_n=\frac{Q_n\cdot \left(1-e\right)}{0.8}
$$

The retained boiler efficiency is assumed independent of turndown.

$$
P_h=\frac{Q_n\cdot e}{C}+Q_r\cdot a
$$

The recovery loop draws in proportion to useful heat recovered. COP includes heat-pump auxiliaries.

$$
Q_s=Q_n\cdot e\cdot \left(1-\frac{1}{C}\right)
$$

Check low-temperature heat availability separately from the exhaust recovery stream.

$$
S=F_o-F_n-P_h
$$

Subtract both purchased carriers using equal energy weights. Unaffected electrical loads cancel.

$$
P_g=P_o+P_h
$$

The original electric demand excludes the new heat pump and recovery loop.

$$
G=1100-P_g
$$

Negative headroom violates the assumed 1,100 kW import limit.

## Derivation

### Expose the interaction

Let $f$ be insulation fraction and $r$ recovery fraction. Residual duty is $Q_n=Q(1-f)(1-r)$. Expand to obtain $Q-Q_n=Q(f+r-fr)$. Independent addition omits the overlap correction $Qfr$.

### Split residual heat by carrier

For electrified fraction $e$ and heating COP $C$, compressor input including its auxiliaries is $eQ_n/C$. The source contributes $eQ_n(1-1/C)$ and the boiler supplies $(1-e)Q_n$. Summing these three terms returns $Q_n$.

### Derive the electrical constraint

Add recovery pumping $aQ_r$ and background $P_o$. Requiring $P_o+aQ_r+eQ_n/C\le P_{\max}$ gives $e\le C(P_{\max}-P_o-aQ_r)/Q_n$ for positive residual duty. Negative availability means even recovery alone exceeds the available headroom.

## Go deeper

### Allocate the joint benefit symmetrically

Average the two implementation orders. Insulation receives $(300+180)/2=240$ kW and recovery receives $(360+480)/2=420$ kW. Together these equal the 660 kW reduction. This two-party marginal allocation shares the overlap equally without claiming either order occurred.

### Change the recovery mechanism

For a fixed external resource $Q_a$, use $Q_r=\min[Q_a,Q(1-f)]$ subject to temperature compatibility. A 480 kW independent supply with 900 kW remaining demand gives 420 kW residual instead of 540 kW. Testing resource dependence can matter more than refining COP.

### Solve the feasible electrification share

At case B conditions, $e_{\max}=2(1100-850-14.4)/540=0.8726$. The remaining thermal duty is 68.8 kW, requiring 86 kW of boiler input at fixed efficiency. Verify whether the retained boiler can actually operate at that low load.

## Heat pump under design conditions

Insulate a 1,200 kW service, recover 40% of the remaining heat and electrify the residual duty at a heating COP of three.

- Fraction of useful duty avoided by insulation  $f=0.25$
- Recoverable fraction of remaining duty  $r=0.4$
- Heat-pump heating COP  $C=3$
- Recovery pump electricity per heat transferred  $a=0.04$
- Original useful duty  $Q=1200\,\text{kW}$
- Electrified fraction of residual duty  $e=1$
- Other coincident power  $P_o=850\,\text{kW}$

### Original boiler input

Use 80% efficiency on a lower heating value basis.

$$
F_o=\frac{Q}{0.8}
$$

$$
F_o\approx \frac{1200}{0.8}
$$

$$
F_o\approx 1500\,\text{kW}
$$

### Insulation heat saving

Here the selected fraction applies to the original total duty.

$$
Q_i=Q\cdot f
$$

$$
Q_i\approx 1200\times 0.25
$$

$$
Q_i\approx 300\,\text{kW}
$$

### Recovery heat if installed alone

An exhaust stream scales with heating duty in this case.

$$
Q_a=Q\cdot r
$$

$$
Q_a\approx 1200\times 0.4
$$

$$
Q_a\approx 480\,\text{kW}
$$

### Recovery heat after insulation

Resize recovery for the smaller exhaust and sink loads.

$$
Q_r=\left(Q-Q_i\right)\cdot r
$$

$$
Q_r\approx \left(1200-300\right)\times 0.4
$$

$$
Q_r\approx 360\,\text{kW}
$$

### Double-counted useful heat

The overlap removes part of the sum of independent estimates.

$$
I=Q_a-Q_r
$$

$$
I\approx 480-360
$$

$$
I\approx 120\,\text{kW}
$$

### Residual heat to supply

The heat pump and retained boiler split this duty.

$$
Q_n=Q-Q_i-Q_r
$$

$$
Q_n\approx 1200-300-360
$$

$$
Q_n\approx 540\,\text{kW}
$$

### Retained fuel rate

The retained boiler efficiency is assumed independent of turndown.

$$
F_n=\frac{Q_n\cdot \left(1-e\right)}{0.8}
$$

$$
F_n\approx \frac{540\times \left(1-1\right)}{0.8}
$$

$$
F_n\approx 0\,\text{kW}
$$

### Heat pump plus recovery electricity

The recovery loop draws in proportion to useful heat recovered. COP includes heat-pump auxiliaries.

$$
P_h=\frac{Q_n\cdot e}{C}+Q_r\cdot a
$$

$$
P_h\approx \frac{540\times 1}{3}+360\times 0.04
$$

$$
P_h\approx 194.4\,\text{kW}
$$

### Independent source heat required

Check low-temperature heat availability separately from the exhaust recovery stream.

$$
Q_s=Q_n\cdot e\cdot \left(1-\frac{1}{C}\right)
$$

$$
Q_s\approx 540\times 1\times \left(1-\frac{1}{3}\right)
$$

$$
Q_s\approx 360\,\text{kW}
$$

### Net purchased site power avoided

Subtract both purchased carriers using equal energy weights. Unaffected electrical loads cancel.

$$
S=F_o-F_n-P_h
$$

$$
S\approx 1500-0-194.4
$$

$$
S\approx 1305.6\,\text{kW}
$$

### New coincident import

The original electric demand excludes the new heat pump and recovery loop.

$$
P_g=P_o+P_h
$$

$$
P_g\approx 850+194.4
$$

$$
P_g\approx 1044.4\,\text{kW}
$$

### Capacity margin

Negative headroom violates the assumed 1,100 kW import limit.

$$
G=1100-P_g
$$

$$
G\approx 1100-1044.4
$$

$$
G\approx 55.6\,\text{kW}
$$

The two thermal measures overlap by 120 kW. Import reaches 1,044.4 kW, leaving 55.6 kW. Confirm 360 kW of independent source heat before crediting full electrification.

## Poorer temperature conditions

Repeat at a COP of two with identical service, other loads and recovery.

- Fraction of useful duty avoided by insulation  $f=0.25$
- Recoverable fraction of remaining duty  $r=0.4$
- Heat-pump heating COP  $C=2$
- Recovery pump electricity per heat transferred  $a=0.04$
- Original useful duty  $Q=1200\,\text{kW}$
- Electrified fraction of residual duty  $e=1$
- Other coincident power  $P_o=850\,\text{kW}$

### Original boiler input

Use 80% efficiency on a lower heating value basis.

$$
F_o=\frac{Q}{0.8}
$$

$$
F_o\approx \frac{1200}{0.8}
$$

$$
F_o\approx 1500\,\text{kW}
$$

### Insulation heat saving

Here the selected fraction applies to the original total duty.

$$
Q_i=Q\cdot f
$$

$$
Q_i\approx 1200\times 0.25
$$

$$
Q_i\approx 300\,\text{kW}
$$

### Recovery heat if installed alone

An exhaust stream scales with heating duty in this case.

$$
Q_a=Q\cdot r
$$

$$
Q_a\approx 1200\times 0.4
$$

$$
Q_a\approx 480\,\text{kW}
$$

### Recovery heat after insulation

Resize recovery for the smaller exhaust and sink loads.

$$
Q_r=\left(Q-Q_i\right)\cdot r
$$

$$
Q_r\approx \left(1200-300\right)\times 0.4
$$

$$
Q_r\approx 360\,\text{kW}
$$

### Double-counted useful heat

The overlap removes part of the sum of independent estimates.

$$
I=Q_a-Q_r
$$

$$
I\approx 480-360
$$

$$
I\approx 120\,\text{kW}
$$

### Residual heat to supply

The heat pump and retained boiler split this duty.

$$
Q_n=Q-Q_i-Q_r
$$

$$
Q_n\approx 1200-300-360
$$

$$
Q_n\approx 540\,\text{kW}
$$

### Retained fuel rate

The retained boiler efficiency is assumed independent of turndown.

$$
F_n=\frac{Q_n\cdot \left(1-e\right)}{0.8}
$$

$$
F_n\approx \frac{540\times \left(1-1\right)}{0.8}
$$

$$
F_n\approx 0\,\text{kW}
$$

### Heat pump plus recovery electricity

The recovery loop draws in proportion to useful heat recovered. COP includes heat-pump auxiliaries.

$$
P_h=\frac{Q_n\cdot e}{C}+Q_r\cdot a
$$

$$
P_h\approx \frac{540\times 1}{2}+360\times 0.04
$$

$$
P_h\approx 284.4\,\text{kW}
$$

### Independent source heat required

Check low-temperature heat availability separately from the exhaust recovery stream.

$$
Q_s=Q_n\cdot e\cdot \left(1-\frac{1}{C}\right)
$$

$$
Q_s\approx 540\times 1\times \left(1-\frac{1}{2}\right)
$$

$$
Q_s\approx 270\,\text{kW}
$$

### Net purchased site power avoided

Subtract both purchased carriers using equal energy weights. Unaffected electrical loads cancel.

$$
S=F_o-F_n-P_h
$$

$$
S\approx 1500-0-284.4
$$

$$
S\approx 1215.6\,\text{kW}
$$

### New coincident import

The original electric demand excludes the new heat pump and recovery loop.

$$
P_g=P_o+P_h
$$

$$
P_g\approx 850+284.4
$$

$$
P_g\approx 1134.4\,\text{kW}
$$

### Capacity margin

Negative headroom violates the assumed 1,100 kW import limit.

$$
G=1100-P_g
$$

$$
G\approx 1100-1134.4
$$

$$
G\approx -34.4\,\text{kW}
$$

The project saves 1,215.6 kW of purchased site power yet misses the electrical limit by 34.4 kW. Reduce coincidence or retain part of the boiler duty before committing.

## Plant Reality

### The heat retrofit moves the bottleneck to the feeder

An insulation contractor claims 300 kW and a recovery supplier claims 480 kW, each against the original 1,200 kW process. The owner plans to electrify all remaining heat. The food plant already imports 850 kW for other uses during the coincident peak.

The recovery fraction acts on the smaller duty after insulation. Its 360 kW contribution overlaps the stand-alone claim by 120 kW. Compressor work follows the remaining 540 kW of useful heat. The recovery pump is a separate electrical load. A reduction in gas purchases can coexist with an electrical capacity violation.

Reconcile the field readings · Case B

### Recovery heat after insulation

Resize recovery for the smaller exhaust and sink loads.

$$
Q_r=\left(Q-Q_i\right)\cdot r
$$

$$
Q_r\approx \left(1200-300\right)\times 0.4
$$

$$
Q_r\approx 360\,\text{kW}
$$

### Double-counted useful heat

The overlap removes part of the sum of independent estimates.

$$
I=Q_a-Q_r
$$

$$
I\approx 480-360
$$

$$
I\approx 120\,\text{kW}
$$

### New coincident import

The original electric demand excludes the new heat pump and recovery loop.

$$
P_g=P_o+P_h
$$

$$
P_g\approx 850+284.4
$$

$$
P_g\approx 1134.4\,\text{kW}
$$

### Capacity margin

Negative headroom violates the assumed 1,100 kW import limit.

$$
G=1100-P_g
$$

$$
G\approx 1100-1134.4
$$

$$
G\approx -34.4\,\text{kW}
$$

### What to measure

Verify the coldest simultaneous process load, available source heat, compressor COP and pump kW. Meter the heat source independently from the recovered stream. If both draw from the same waste stream, their combined extraction must respect its temperature and enthalpy limit.

### Operating decision

At COP 2 the plant needs 1,134.4 kW, exceeding the limit by 34.4 kW. The COP 3 case fits. Examine staged operation or a constrained hybrid system and export the actual hourly residual to EST. A storage proposal still needs a recharge window.

## Lab

Recalculate downstream duties after each improvement and evaluate their joint effect on purchased energy.

Keep simultaneous grid import at or below 1,100 kW. Check the availability of source heat independently.

Allocate the overlap once and deliver a revised load profile.

## Check your reasoning

### How much saving is available under proportional sequencing?

Two measures each promise 30% of a common 1,000 kW thermal load.

The final duty is $1000(0.7)^2=490$ kW. The reduction is 510 kW. Independent estimates add to 600 kW, overstating the result by 90 kW.

### How much heat can the machine deliver on this source?

The heat pump must supply 540 kW at COP three but its independent source offers only 300 kW.

Each delivered kW requires two thirds of a source kW. The limit is $300/(1-1/3)=450$ kW. The missing 90 kW requires another heat path even with spare electrical capacity.

### Can full electrification continue under a 1,100 kW limit?

An outage bypasses recovery while insulation remains available. Background demand is 850 kW and COP is three.

Heating duty rises to 900 kW. With recovery pumping stopped, import reaches $850+900/3=1150$ kW. At least 150 kW of thermal duty must shift to another source at the same COP and background load.

### Will partial insulation and recovery keep electrification within the connection limit?

Start from case A. Set Fraction of useful duty avoided by insulation = 0.15, Recoverable fraction of remaining duty = 0.225. Keep simultaneous grid import at or below 1,100 kW. Check the availability of source heat independently.

### Original boiler input

Use 80% efficiency on a lower heating value basis.

$$
F_o=\frac{Q}{0.8}
$$

$$
F_o\approx \frac{1200}{0.8}
$$

$$
F_o\approx 1500\,\text{kW}
$$

### Insulation heat saving

Here the selected fraction applies to the original total duty.

$$
Q_i=Q\cdot f
$$

$$
Q_i\approx 1200\times 0.15
$$

$$
Q_i\approx 180\,\text{kW}
$$

### Recovery heat after insulation

Resize recovery for the smaller exhaust and sink loads.

$$
Q_r=\left(Q-Q_i\right)\cdot r
$$

$$
Q_r\approx \left(1200-180\right)\times 0.225
$$

$$
Q_r\approx 229.5\,\text{kW}
$$

### Residual heat to supply

The heat pump and retained boiler split this duty.

$$
Q_n=Q-Q_i-Q_r
$$

$$
Q_n\approx 1200-180-229.5
$$

$$
Q_n\approx 790.5\,\text{kW}
$$

### Retained fuel rate

The retained boiler efficiency is assumed independent of turndown.

$$
F_n=\frac{Q_n\cdot \left(1-e\right)}{0.8}
$$

$$
F_n\approx \frac{790.5\times \left(1-1\right)}{0.8}
$$

$$
F_n\approx 0\,\text{kW}
$$

### Heat pump plus recovery electricity

The recovery loop draws in proportion to useful heat recovered. COP includes heat-pump auxiliaries.

$$
P_h=\frac{Q_n\cdot e}{C}+Q_r\cdot a
$$

$$
P_h\approx \frac{790.5\times 1}{3}+229.5\times 0.04
$$

$$
P_h\approx 272.68\,\text{kW}
$$

### Net purchased site power avoided

Subtract both purchased carriers using equal energy weights. Unaffected electrical loads cancel.

$$
S=F_o-F_n-P_h
$$

$$
S\approx 1500-0-272.68
$$

$$
S\approx 1227.32\,\text{kW}
$$

### New coincident import

The original electric demand excludes the new heat pump and recovery loop.

$$
P_g=P_o+P_h
$$

$$
P_g\approx 850+272.68
$$

$$
P_g\approx 1122.68\,\text{kW}
$$

### Capacity margin

Negative headroom violates the assumed 1,100 kW import limit.

$$
G=1100-P_g
$$

$$
G\approx 1100-1122.68
$$

$$
G\approx -22.68\,\text{kW}
$$

Net purchased site power avoided = 1227.32 kW. New coincident import = 1122.68 kW. The selected test fails. The site uses less purchased energy but exceeds the import limit by 22.68 kW. Shift at least that much coincident demand or retain an alternative heating path.

### Can stronger thermal improvements make the lower-COP case feasible?

Start from case B. Set Fraction of useful duty avoided by insulation = 0.375, Recoverable fraction of remaining duty = 0.575. Keep simultaneous grid import at or below 1,100 kW. Check the availability of source heat independently.

### Original boiler input

Use 80% efficiency on a lower heating value basis.

$$
F_o=\frac{Q}{0.8}
$$

$$
F_o\approx \frac{1200}{0.8}
$$

$$
F_o\approx 1500\,\text{kW}
$$

### Insulation heat saving

Here the selected fraction applies to the original total duty.

$$
Q_i=Q\cdot f
$$

$$
Q_i\approx 1200\times 0.375
$$

$$
Q_i\approx 450\,\text{kW}
$$

### Recovery heat after insulation

Resize recovery for the smaller exhaust and sink loads.

$$
Q_r=\left(Q-Q_i\right)\cdot r
$$

$$
Q_r\approx \left(1200-450\right)\times 0.575
$$

$$
Q_r\approx 431.25\,\text{kW}
$$

### Residual heat to supply

The heat pump and retained boiler split this duty.

$$
Q_n=Q-Q_i-Q_r
$$

$$
Q_n\approx 1200-450-431.25
$$

$$
Q_n\approx 318.75\,\text{kW}
$$

### Retained fuel rate

The retained boiler efficiency is assumed independent of turndown.

$$
F_n=\frac{Q_n\cdot \left(1-e\right)}{0.8}
$$

$$
F_n\approx \frac{318.75\times \left(1-1\right)}{0.8}
$$

$$
F_n\approx 0\,\text{kW}
$$

### Heat pump plus recovery electricity

The recovery loop draws in proportion to useful heat recovered. COP includes heat-pump auxiliaries.

$$
P_h=\frac{Q_n\cdot e}{C}+Q_r\cdot a
$$

$$
P_h\approx \frac{318.75\times 1}{2}+431.25\times 0.04
$$

$$
P_h\approx 176.625\,\text{kW}
$$

### Net purchased site power avoided

Subtract both purchased carriers using equal energy weights. Unaffected electrical loads cancel.

$$
S=F_o-F_n-P_h
$$

$$
S\approx 1500-0-176.625
$$

$$
S\approx 1323.375\,\text{kW}
$$

### New coincident import

The original electric demand excludes the new heat pump and recovery loop.

$$
P_g=P_o+P_h
$$

$$
P_g\approx 850+176.625
$$

$$
P_g\approx 1026.625\,\text{kW}
$$

### Capacity margin

Negative headroom violates the assumed 1,100 kW import limit.

$$
G=1100-P_g
$$

$$
G\approx 1100-1026.625
$$

$$
G\approx 73.375\,\text{kW}
$$

Net purchased site power avoided = 1323.38 kW. New coincident import = 1026.62 kW. The selected test passes. The import margin is about 73.38 kW. Confirm that a separate source can supply approximately 159.38 kW of low-temperature heat before crediting the full retrofit.

**Pitfall** · Apply every saving to the untouched baseline.

Recalculate remaining duty after each measure and identify shared resources explicitly.

**Pitfall** · Use one exhaust stream twice.

Deduct direct recovery and re-evaluate the available temperature and heat before assigning an evaporator load.

**Pitfall** · Treat fuel savings as spare electrical capacity.

Check the post-retrofit import in every critical interval, including backup states.

### Predict the map trial

Keep all case A settings except Fraction of useful duty avoided by insulation = 0.075 and Recoverable fraction of remaining duty = 0.125. How will Net purchased site power avoided change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Fraction of useful duty avoided by insulation set to 0. Keep the other inputs fixed. Find Net purchased site power avoided (kW).

1.2 · Use case A with Fraction of useful duty avoided by insulation set to 0.125. Keep the other inputs fixed. Find Net purchased site power avoided (kW).

1.3 · Use case A with Fraction of useful duty avoided by insulation set to 0.275. Keep the other inputs fixed. Find Net purchased site power avoided (kW).

1.4 · Use case A with Fraction of useful duty avoided by insulation set to 0.375. Keep the other inputs fixed. Find Net purchased site power avoided (kW).

1.5 · Use case A with Fraction of useful duty avoided by insulation set to 0.5. Keep the other inputs fixed. Find Net purchased site power avoided (kW).

## Practice 2

2.1 · Use case B with Recoverable fraction of remaining duty set to 0. Keep the other inputs fixed. Find New coincident import (kW).

2.2 · Use case B with Recoverable fraction of remaining duty set to 0.175. Keep the other inputs fixed. Find New coincident import (kW).

2.3 · Use case B with Recoverable fraction of remaining duty set to 0.35. Keep the other inputs fixed. Find New coincident import (kW).

2.4 · Use case B with Recoverable fraction of remaining duty set to 0.575. Keep the other inputs fixed. Find New coincident import (kW).

2.5 · Use case B with Recoverable fraction of remaining duty set to 0.75. Keep the other inputs fixed. Find New coincident import (kW).

## Knowledge check

1. What causes the proportional overlap term?

- A. Fuel and electricity have equal prices.
- B. Meter intervals become shorter.
- C. The first measure reduces the duty available to the second.
- D. The boiler changes pressure.

2. What must accompany compressor input in a heat-pump heating balance?

- A. Heat extracted from the source
- B. All original boiler fuel
- C. The avoided insulation loss
- D. The entire grid import

3. Which dataset supports storage recharge analysis?

- A. Chronologically ordered residual loads
- B. An annual mean only
- C. Annual fuel expenditure
- D. A sorted peak list alone

4. What can change when the proportional measures are credited in reverse order?

- A. The energy unit conversion
- B. The common product specification
- C. The mathematical product of the remaining fractions
- D. The incremental saving assigned to each measure

5. Given Original useful duty = 1700 kW, Recoverable fraction of remaining duty = 0.6, find Recovery heat if installed alone.

- A. 2833.333 kW
- B. 1020 kW
- C. 588.8973 kW
- D. 1700 kW

6. Given Residual heat to supply = 382.5 kW, Electrified fraction of residual duty = 0.65, find Retained fuel rate.

- A. 788.9062 kW
- B. 107.1 kW
- C. 1366.071 kW
- D. 167.3438 kW

7. Given Original boiler input = 750 kW, Retained fuel rate = 0 kW, Heat pump plus recovery electricity = 211.11111111 kW, find Net purchased site power avoided.

- A. -210.1111 kW
- B. 538.8889 kW
- C. 961.1111 kW
- D. 749 kW

8. Given New coincident import = 994.5 kW, find Capacity margin.

- A. 60.91045 kW
- B. 1099 kW
- C. 105.5 kW
- D. 2094.5 kW

## Research extension

Build an hourly comparison of proportional and independently limited heat recovery. Include an overlapping source constraint and at least one cleaning outage. Report changes in annual fuel, peak import and required backup capacity before selecting a sequence.

## References

- [US DOE · Industrial heat pumps for steam and fuel savings](https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/heatpump.pdf)
- [US DOE · Industrial waste heat recovery](https://www.energy.gov/cmei/ito/waste-heat-recovery-basics)

# EEC19 · Investment and implementation

## Which projects deserve the next shutdown window?

- Convert a declining savings forecast to discounted energy.
- Calculate lifecycle value and the break-even cost of conserved energy.
- Quantify delay and maintenance effects under a fixed closure date.
- Select feasible projects under capital and shutdown constraints.

## Value the difference between two futures

A process line is due for overhaul. Management can replace equipment in kind or pay for an efficiency upgrade. The relevant initial investment is the extra cost caused by choosing the upgrade, including its incremental installation, commissioning and outage consequences. Charging the full replacement cost to efficiency makes routine renewal appear to be a project penalty. Ignoring installation labour has the opposite effect.

Write a reference timeline first. Include what the plant would purchase and maintain if it rejected the proposal. Then construct the alternative with the same production, quality and operating obligations. Subtract reference expenses from proposed expenses and reference revenues from proposed revenues. Cash flows that are identical cancel. The laboratory starts with an already reconciled incremental investment and assumes the annual energy saving has passed a separate engineering review.

![EEC19 · Investment and implementation](EEC19_equipment.svg)

Case A. Green bar heights show operating cash flows. The orange arrows indicate separate outlays and are not scaled to the bars. Discount each cash flow from its actual date.

## A kilowatt-hour has a time and a price

The avoided cost of a unit of energy depends on when and where it disappears. A project reducing overnight electricity may leave the billed peak untouched. Another measure may lower demand for several months but trigger a new peak elsewhere. A blended bill price often includes fixed charges that continue after the project. In this exercise the input price represents a constant real marginal energy value.

For an actual tariff reconstruct both bills at the interval resolution used for settlement. Treat demand charges, fixed charges, energy charges and incentives according to their own rules. If the plant changes fuels, calculate separate avoided and added purchases. Add the resulting cash differences to the same timeline. Multiplying a net site energy reduction by one carrier price is defensible only under much stronger assumptions.

![EEC19 · Investment and implementation](EEC19_detail.svg)

Each blue point is a calendar-year saving. The dashed curve discounts that quantity at 6% to obtain its present value (PV) equivalent for a constant real energy price.

## Discounting and physical deterioration answer different questions

An installed system may save less energy as surfaces foul, seals wear or operators override controls. The deterioration fraction in the simulation reduces annual conserved MWh after the first operating year. A 1,200 MWh first year and 8% deterioration yield 1,104 MWh in the second year. This physical decline can be checked against normalized meter data.

Discounting instead expresses future financial consequences on a common present date. With a constant real energy price, dividing each future energy quantity by the same discount factor creates a convenient denominator for a levelized cost. Discounted MWh are an economic weighting. The total physical energy conserved for an environmental report comes from the undiscounted annual series. Confusing the two can materially understate physical conservation.

![EEC19 · Investment and implementation](EEC19_study.svg)

Vary First-year energy conserved with the remaining inputs fixed at A or B. Markers show the two specified cases.

## A delay can remove the most valuable years

The classroom facility closes at the end of calendar year 15. Investment occurs today, whether the next installation window is immediately available or delayed. A two-year delay moves the first annual benefit to the end of year three and removes two service years. Maintenance also starts later. A separate contribution to a site-wide overhaul remains contractually due in calendar year eight even if commissioning occurs later.

This timeline deliberately distinguishes a fixed calendar obligation from a replacement triggered by equipment age. A component lasting eight service years would instead need its first payment eight years after commissioning, provided the plant is still open. A project whose capital can also be postponed deserves a different cash-flow schedule. Date each material item before using an annuity factor. An apparently straightforward delay penalty may contain several offsetting changes.

![Delay and decay affect different years](EEC19_principle.svg)

**Figure 4 · Delay and decay affect different years.** Net present value falls by 389.48 kCAD from A to B. The last column gives B minus A. Differences use unrounded values.

## Payback can disagree with value

Simple payback divides investment by a representative annual net benefit. It ignores changes in savings, replacement dates and benefits beyond recovery of initial capital. The two classroom proposals have identical initial outlay and first operating year net benefit. Their operating-year simple paybacks therefore coincide. Yet one loses service years and deteriorates more rapidly. The difference remains visible in the present value of all cash flows.

A positive net present value means that discounted benefits exceed incremental costs at the selected rate. The cost of conserved energy divides present costs by discounted conserved MWh. For a constant real avoided price, a project creates value when its avoided price exceeds this unit cost. An alternative with a lower unit cost may still generate less total value if its opportunity is small. Compare mutually exclusive designs using total incremental value.

![Can the project recover its costs?](EEC19_decision.svg)

**Figure 5 · Can the project recover its costs?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require nonnegative NPV and installed capital within the budget. Use the operating map to check the decision criteria.

![Operating map · Net present value](EEC19_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for First-year energy conserved and vertically for Annual fractional deterioration. Require nonnegative NPV and installed capital within the budget. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Build an executable project list

Capital approval, engineering resources and outage access can each restrict implementation. A portfolio selected by independent payback ranking can omit a more valuable combination. Two measures sharing an exchanger may have overlapping energy credits or a common installation cost. Recalculate their combined physical performance and package cost before ranking. A shutdown slot occupied by one option may delay another into the next year.

In the simulation a 650,000 CAD initial allocation is tested independently of long-run value. A positive headroom does not establish that future maintenance or overhaul funding is available. Present a proposed commissioning window, an owner for verification and an action threshold for deteriorating performance. Identify the energy price, delay or physical deterioration rate that would reverse the recommendation. A decision is easier to revisit when those boundaries are explicit.

## Scope

Constant real marginal price, real end-of-year cash flows, fixed year-15 closure, immediate committed capital and a nondeferrable year-eight site payment. Taxes, financing, incentives, salvage and demand charges are excluded. Compare equal service before valuing energy.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $E_1$ | First-year energy conserved | MWh | amount |
| $d$ | Annual fractional deterioration | 1 | decay |
| $p$ | Real avoided energy price | CAD/MWh | price |
| $K$ | Initial investment | kCAD | capital |
| $i$ | Annual real discount rate | 1 | rate |
| $M$ | Annual maintenance premium | kCAD | maintenance |
| $L$ | Whole years lost to delay | yr | delay |
| $R$ | Year-eight overhaul | kCAD | renew |
| $N$ | Remaining service years | yr | years |
| $v$ | Discount to commissioning | 1 | factor |
| $q$ | Successive discounted energy ratio | 1 | ratio |
| $E_{PV}$ | Discounted energy conserved | MWh | energy |
| $A$ | Maintenance present-value factor | yr | annuity |
| $R_0$ | Present overhaul cost | kCAD | replacement |
| $C_0$ | Total present cost | kCAD | cost |
| $B_0$ | Present energy benefit | kCAD | value |
| $V$ | Net present value | kCAD | npv |
| $c_*$ | Cost of conserved energy | CAD/MWh | cce |
| $G$ | Upfront capital margin | kCAD | margin |

Divide thousands of dollars by discounted MWh then multiply by 1,000 for CAD per MWh. Use one consistent real price basis.

$$
N=15-L
$$

The site closes at year 15. Capital is committed today and operating cash flows start at the end of the first service year.

$$
v=\frac{1}{{\left(1+i\right)}^{L}}
$$

Discount values at the start of service back to the commitment date.

$$
q=\frac{1-d}{1+i}
$$

Apply deterioration to physical energy and the discount rate to its timing.

$$
E_{PV}=\frac{v\cdot E_1\cdot \left(1-{q}^{N}\right)}{i+d}
$$

Sum the declining savings stream over the remaining operating life.

$$
A=\frac{v\cdot \left(1-\frac{1}{{\left(1+i\right)}^{N}}\right)}{i}
$$

Maintenance is constant in real money and starts with operation.

$$
R_0=\frac{R}{{\left(1+i\right)}^{8}}
$$

A contractual site-wide overhaul payment falls in calendar year eight even if startup slips.

$$
C_0=K+M\cdot A+R_0
$$

Include investment, operating premium and contractual payment. No salvage is credited.

$$
B_0=\frac{p\cdot E_{PV}}{1000}
$$

Multiply MWh by CAD per MWh and divide by 1,000 for thousands of dollars.

$$
V=B_0-C_0
$$

Positive values create financial surplus under the stated service and price assumptions.

$$
c_*=\frac{1000\cdot C_0}{E_{PV}}
$$

This equals the constant real avoided price at zero net present value.

$$
G=650-K
$$

The project has a 650 kCAD initial allocation. Later expenses use separate budgets.

## Derivation

### Shift the first receipt

For commissioning delay $L$ and service year $j$ starting at one, calendar payment time is $L+j$. Physical energy is $E_1(1-d)^{j-1}$. Divide each term by $(1+i)^{L+j}$ to place its monetary equivalent at the decision date.

### Sum the declining stream

The first discounted term is $E_1/(1+i)^{L+1}$ and successive terms have ratio $q=(1-d)/(1+i)$. Sum $N=15-L$ terms using $(1-q^N)/(1-q)$. Since $1-q=(i+d)/(1+i)$, the result reduces to $E_1(1-q^N)/[(1+i)^L(i+d)]$.

### Recover the break-even price

For total present cost $C$ in kCAD, discounted energy $E$ in MWh and price $p$ in CAD/MWh, $V=pE/1000-C$. Set $V=0$ and rearrange to obtain $p_*=1000C/E$. A zero denominator requires direct cash-flow analysis.

## Go deeper

### Compare price escalation with deterioration

If real price rises by $g$ annually from the first service year, the benefit ratio becomes $(1+g)(1-d)/(1+i)$. Use a direct finite sum near a ratio of one. Keep a real rate for constant purchasing power and convert nominal rates consistently using $1+i_{\rm nom}=(1+i)(1+\pi)$ for inflation $\pi$.

### Check competing financial metrics

Case A has a first-year net cash benefit of 96 kCAD and a simple payback of 5.73 operating years. The internal rate of return solves zero present value using each dated net receipt. A large midlife outlay can cause multiple sign changes. Plot value against rate before interpreting a root.

### Include a carbon objective

If annual emissions avoided are $A_j$, one cost convention divides discounted project cost net of energy benefits by discounted tonnes avoided. State whether tonnes are discounted. Price and emissions can vary independently by hour. Reconstruct both series before ranking by marginal abatement cost.

## Prompt commissioning

Commit 550,000 CAD today for an initial saving of 1,200 MWh per year declining at 1% a year. Service starts immediately.

- First-year energy conserved  $E_1=1200\,\text{MWh}$
- Annual fractional deterioration  $d=0.01$
- Real avoided energy price  $p=90\,\text{CAD/MWh}$
- Initial investment  $K=550\,\text{kCAD}$
- Annual real discount rate  $i=0.06$
- Annual maintenance premium  $M=12\,\text{kCAD}$
- Whole years lost to delay  $L=0\,\text{yr}$
- Year-eight overhaul  $R=100\,\text{kCAD}$

### Remaining service years

The site closes at year 15. Capital is committed today and operating cash flows start at the end of the first service year.

$$
N=15-L
$$

$$
N\approx 15-0
$$

$$
N\approx 15\,\text{yr}
$$

### Discount to commissioning

Discount values at the start of service back to the commitment date.

$$
v=\frac{1}{{\left(1+i\right)}^{L}}
$$

$$
v\approx \frac{1}{{\left(1+0.06\right)}^{0}}
$$

$$
v\approx 1
$$

### Successive discounted energy ratio

Apply deterioration to physical energy and the discount rate to its timing.

$$
q=\frac{1-d}{1+i}
$$

$$
q\approx \frac{1-0.01}{1+0.06}
$$

$$
q\approx 0.93396226
$$

### Discounted energy conserved

Sum the declining savings stream over the remaining operating life.

$$
E_{PV}=\frac{v\cdot E_1\cdot \left(1-{q}^{N}\right)}{i+d}
$$

$$
E_{PV}\approx \frac{1\times 1200\times \left(1-{0.93396226}^{15}\right)}{0.06+0.01}
$$

$$
E_{PV}\approx 10990.761\,\text{MWh}
$$

### Maintenance present-value factor

Maintenance is constant in real money and starts with operation.

$$
A=\frac{v\cdot \left(1-\frac{1}{{\left(1+i\right)}^{N}}\right)}{i}
$$

$$
A\approx \frac{1\times \left(1-\frac{1}{{\left(1+0.06\right)}^{15}}\right)}{0.06}
$$

$$
A\approx 9.712249\,\text{yr}
$$

### Present overhaul cost

A contractual site-wide overhaul payment falls in calendar year eight even if startup slips.

$$
R_0=\frac{R}{{\left(1+i\right)}^{8}}
$$

$$
R_0\approx \frac{100}{{\left(1+0.06\right)}^{8}}
$$

$$
R_0\approx 62.741237\,\text{kCAD}
$$

### Total present cost

Include investment, operating premium and contractual payment. No salvage is credited.

$$
C_0=K+M\cdot A+R_0
$$

$$
C_0\approx 550+12\times 9.712249+62.741237
$$

$$
C_0\approx 729.28822\,\text{kCAD}
$$

### Present energy benefit

Multiply MWh by CAD per MWh and divide by 1,000 for thousands of dollars.

$$
B_0=\frac{p\cdot E_{PV}}{1000}
$$

$$
B_0\approx \frac{90\times 10990.761}{1000}
$$

$$
B_0\approx 989.16845\,\text{kCAD}
$$

### Net present value

Positive values create financial surplus under the stated service and price assumptions.

$$
V=B_0-C_0
$$

$$
V\approx 989.16845-729.28822
$$

$$
V\approx 259.88022\,\text{kCAD}
$$

### Cost of conserved energy

This equals the constant real avoided price at zero net present value.

$$
c_*=\frac{1000\cdot C_0}{E_{PV}}
$$

$$
c_*\approx \frac{1000\times 729.28822}{10990.761}
$$

$$
c_*\approx 66.354664\,\text{CAD/MWh}
$$

### Upfront capital margin

The project has a 650 kCAD initial allocation. Later expenses use separate budgets.

$$
G=650-K
$$

$$
G\approx 650-550
$$

$$
G\approx 100\,\text{kCAD}
$$

At 90 CAD/MWh, net present value reaches about 259.88 thousand CAD. Conserved energy costs 66.35 CAD/MWh. Reserve the year-eight cash requirement separately.

## Late start and poor persistence

Lose two years of service and allow annual savings to decay by 8% after the first operating year. The investment and calendar obligation are unchanged.

- First-year energy conserved  $E_1=1200\,\text{MWh}$
- Annual fractional deterioration  $d=0.08$
- Real avoided energy price  $p=90\,\text{CAD/MWh}$
- Initial investment  $K=550\,\text{kCAD}$
- Annual real discount rate  $i=0.06$
- Annual maintenance premium  $M=12\,\text{kCAD}$
- Whole years lost to delay  $L=2\,\text{yr}$
- Year-eight overhaul  $R=100\,\text{kCAD}$

### Remaining service years

The site closes at year 15. Capital is committed today and operating cash flows start at the end of the first service year.

$$
N=15-L
$$

$$
N\approx 15-2
$$

$$
N\approx 13\,\text{yr}
$$

### Discount to commissioning

Discount values at the start of service back to the commitment date.

$$
v=\frac{1}{{\left(1+i\right)}^{L}}
$$

$$
v\approx \frac{1}{{\left(1+0.06\right)}^{2}}
$$

$$
v\approx 0.88999644
$$

### Successive discounted energy ratio

Apply deterioration to physical energy and the discount rate to its timing.

$$
q=\frac{1-d}{1+i}
$$

$$
q\approx \frac{1-0.08}{1+0.06}
$$

$$
q\approx 0.86792453
$$

### Discounted energy conserved

Sum the declining savings stream over the remaining operating life.

$$
E_{PV}=\frac{v\cdot E_1\cdot \left(1-{q}^{N}\right)}{i+d}
$$

$$
E_{PV}\approx \frac{0.88999644\times 1200\times \left(1-{0.86792453}^{13}\right)}{0.06+0.08}
$$

$$
E_{PV}\approx 6418.7593\,\text{MWh}
$$

### Maintenance present-value factor

Maintenance is constant in real money and starts with operation.

$$
A=\frac{v\cdot \left(1-\frac{1}{{\left(1+i\right)}^{N}}\right)}{i}
$$

$$
A\approx \frac{0.88999644\times \left(1-\frac{1}{{\left(1+0.06\right)}^{13}}\right)}{0.06}
$$

$$
A\approx 7.8788563\,\text{yr}
$$

### Present overhaul cost

A contractual site-wide overhaul payment falls in calendar year eight even if startup slips.

$$
R_0=\frac{R}{{\left(1+i\right)}^{8}}
$$

$$
R_0\approx \frac{100}{{\left(1+0.06\right)}^{8}}
$$

$$
R_0\approx 62.741237\,\text{kCAD}
$$

### Total present cost

Include investment, operating premium and contractual payment. No salvage is credited.

$$
C_0=K+M\cdot A+R_0
$$

$$
C_0\approx 550+12\times 7.8788563+62.741237
$$

$$
C_0\approx 707.28751\,\text{kCAD}
$$

### Present energy benefit

Multiply MWh by CAD per MWh and divide by 1,000 for thousands of dollars.

$$
B_0=\frac{p\cdot E_{PV}}{1000}
$$

$$
B_0\approx \frac{90\times 6418.7593}{1000}
$$

$$
B_0\approx 577.68834\,\text{kCAD}
$$

### Net present value

Positive values create financial surplus under the stated service and price assumptions.

$$
V=B_0-C_0
$$

$$
V\approx 577.68834-707.28751
$$

$$
V\approx -129.59918\,\text{kCAD}
$$

### Cost of conserved energy

This equals the constant real avoided price at zero net present value.

$$
c_*=\frac{1000\cdot C_0}{E_{PV}}
$$

$$
c_*\approx \frac{1000\times 707.28751}{6418.7593}
$$

$$
c_*\approx 110.19069\,\text{CAD/MWh}
$$

### Upfront capital margin

The project has a 650 kCAD initial allocation. Later expenses use separate budgets.

$$
G=650-K
$$

$$
G\approx 650-550
$$

$$
G\approx 100\,\text{kCAD}
$$

Discounted savings fall to 6,419 MWh. Despite lower total maintenance, value falls to approximately −129.60 thousand CAD. The price needed to break even rises to 110.19 CAD/MWh.

## Plant Reality

### The investment misses two shutdown windows

The retrofit can be installed only during a scheduled shutdown. Two missed windows delay useful operation while the original capital commitment and fixed evaluation horizon remain in place. A second risk is faster degradation if the maintenance contract is reduced.

Discount each benefit from the date it occurs. The first commissioned year establishes the saving from which subsequent erosion is measured. Delay removes benefit years at the far end as well as discounting the remaining stream. The renewal date in this study is fixed to the project calendar.

Reconcile the field readings · Case B

### Remaining service years

The site closes at year 15. Capital is committed today and operating cash flows start at the end of the first service year.

$$
N=15-L
$$

$$
N\approx 15-2
$$

$$
N\approx 13\,\text{yr}
$$

### Discounted energy conserved

Sum the declining savings stream over the remaining operating life.

$$
E_{PV}=\frac{v\cdot E_1\cdot \left(1-{q}^{N}\right)}{i+d}
$$

$$
E_{PV}\approx \frac{0.88999644\times 1200\times \left(1-{0.86792453}^{13}\right)}{0.06+0.08}
$$

$$
E_{PV}\approx 6418.7593\,\text{MWh}
$$

### Total present cost

Include investment, operating premium and contractual payment. No salvage is credited.

$$
C_0=K+M\cdot A+R_0
$$

$$
C_0\approx 550+12\times 7.8788563+62.741237
$$

$$
C_0\approx 707.28751\,\text{kCAD}
$$

### Net present value

Positive values create financial surplus under the stated service and price assumptions.

$$
V=B_0-C_0
$$

$$
V\approx 577.68834-707.28751
$$

$$
V\approx -129.59918\,\text{kCAD}
$$

### What to measure

Check the commissioning milestone, payment schedule, retained performance warranty and maintenance exclusions against the cash-flow model. Separate contract prices from avoided variable costs. A tariff escalation scenario must stay consistent with the selected real discount convention.

### Operating decision

The delayed, faster-decaying case destroys about CAD 129,600 of present value despite staying within the capital limit. Reprice the contract against guaranteed availability, then vary delay and decay one at a time. Keep the next-best compliant alternative on the same horizon.

## Lab

Discount the energy benefits and costs, then test persistence, implementation delays and capital limits.

Require nonnegative NPV and installed capital within the budget.

Defend a phased investment package and identify the assumption most likely to reverse it.

## Check your reasoning

### Does a five-year operating life recover the cost at 6%?

Investment is 200 kCAD. A 10 kCAD annual maintenance premium accompanies 50 kCAD of annual energy benefit.

Simple payback is $200/(50-10)=5$ years. The five-year annuity factor at 6% is 4.2124. Net present value is $40(4.2124)-200=-31.50$ kCAD. Reject on financial grounds under these assumptions.

### What price reverses the decision?

A project costs 720 kCAD in present terms and conserves 9,000 discounted MWh.

Break-even price is $720000/9000=80$ CAD/MWh. At 74 CAD/MWh the shortfall is $6(9000)=54000$ CAD. Confirm the applicable marginal rate.

### Which combination maximizes value?

Independent projects A, B and C cost 400, 300 and 300 kCAD and generate net values of 150, 105 and 100 kCAD. Capital is 600 kCAD.

A alone returns 150 kCAD and leaves insufficient capital for either other project. B plus C costs 600 kCAD and returns 205 kCAD. Choose the pair only after checking interactions and shutdown compatibility.

### Does an affordable project still create value at 3.5% annual deterioration?

Start from case A. Set First-year energy conserved = 950 MWh, Annual fractional deterioration = 0.035. Require nonnegative NPV and installed capital within the budget.

### Remaining service years

The site closes at year 15. Capital is committed today and operating cash flows start at the end of the first service year.

$$
N=15-L
$$

$$
N\approx 15-0
$$

$$
N\approx 15\,\text{yr}
$$

### Discount to commissioning

Discount values at the start of service back to the commitment date.

$$
v=\frac{1}{{\left(1+i\right)}^{L}}
$$

$$
v\approx \frac{1}{{\left(1+0.06\right)}^{0}}
$$

$$
v\approx 1
$$

### Successive discounted energy ratio

Apply deterioration to physical energy and the discount rate to its timing.

$$
q=\frac{1-d}{1+i}
$$

$$
q\approx \frac{1-0.035}{1+0.06}
$$

$$
q\approx 0.91037736
$$

### Discounted energy conserved

Sum the declining savings stream over the remaining operating life.

$$
E_{PV}=\frac{v\cdot E_1\cdot \left(1-{q}^{N}\right)}{i+d}
$$

$$
E_{PV}\approx \frac{1\times 950\times \left(1-{0.91037736}^{15}\right)}{0.06+0.035}
$$

$$
E_{PV}\approx 7554.7587\,\text{MWh}
$$

### Maintenance present-value factor

Maintenance is constant in real money and starts with operation.

$$
A=\frac{v\cdot \left(1-\frac{1}{{\left(1+i\right)}^{N}}\right)}{i}
$$

$$
A\approx \frac{1\times \left(1-\frac{1}{{\left(1+0.06\right)}^{15}}\right)}{0.06}
$$

$$
A\approx 9.712249\,\text{yr}
$$

### Present overhaul cost

A contractual site-wide overhaul payment falls in calendar year eight even if startup slips.

$$
R_0=\frac{R}{{\left(1+i\right)}^{8}}
$$

$$
R_0\approx \frac{100}{{\left(1+0.06\right)}^{8}}
$$

$$
R_0\approx 62.741237\,\text{kCAD}
$$

### Total present cost

Include investment, operating premium and contractual payment. No salvage is credited.

$$
C_0=K+M\cdot A+R_0
$$

$$
C_0\approx 550+12\times 9.712249+62.741237
$$

$$
C_0\approx 729.28822\,\text{kCAD}
$$

### Present energy benefit

Multiply MWh by CAD per MWh and divide by 1,000 for thousands of dollars.

$$
B_0=\frac{p\cdot E_{PV}}{1000}
$$

$$
B_0\approx \frac{90\times 7554.7587}{1000}
$$

$$
B_0\approx 679.92828\,\text{kCAD}
$$

### Net present value

Positive values create financial surplus under the stated service and price assumptions.

$$
V=B_0-C_0
$$

$$
V\approx 679.92828-729.28822
$$

$$
V\approx -49.359941\,\text{kCAD}
$$

### Cost of conserved energy

This equals the constant real avoided price at zero net present value.

$$
c_*=\frac{1000\cdot C_0}{E_{PV}}
$$

$$
c_*\approx \frac{1000\times 729.28822}{7554.7587}
$$

$$
c_*\approx 96.533622\,\text{CAD/MWh}
$$

### Upfront capital margin

The project has a 650 kCAD initial allocation. Later expenses use separate budgets.

$$
G=650-K
$$

$$
G\approx 650-550
$$

$$
G\approx 100\,\text{kCAD}
$$

Net present value = -49.3599 kCAD. Cost of conserved energy = 96.5336 CAD/MWh. The selected test fails. The investment is within the initial budget but each discounted MWh costs about CAD 96.53 against CAD 90 avoided. The present shortfall is about CAD 49,360.

### Is the larger initial saving sufficient to absorb both late startup and faster decline?

Start from case B. Set First-year energy conserved = 1650 MWh, Annual fractional deterioration = 0.09. Require nonnegative NPV and installed capital within the budget.

### Remaining service years

The site closes at year 15. Capital is committed today and operating cash flows start at the end of the first service year.

$$
N=15-L
$$

$$
N\approx 15-2
$$

$$
N\approx 13\,\text{yr}
$$

### Discount to commissioning

Discount values at the start of service back to the commitment date.

$$
v=\frac{1}{{\left(1+i\right)}^{L}}
$$

$$
v\approx \frac{1}{{\left(1+0.06\right)}^{2}}
$$

$$
v\approx 0.88999644
$$

### Successive discounted energy ratio

Apply deterioration to physical energy and the discount rate to its timing.

$$
q=\frac{1-d}{1+i}
$$

$$
q\approx \frac{1-0.09}{1+0.06}
$$

$$
q\approx 0.85849057
$$

### Discounted energy conserved

Sum the declining savings stream over the remaining operating life.

$$
E_{PV}=\frac{v\cdot E_1\cdot \left(1-{q}^{N}\right)}{i+d}
$$

$$
E_{PV}\approx \frac{0.88999644\times 1650\times \left(1-{0.85849057}^{13}\right)}{0.06+0.09}
$$

$$
E_{PV}\approx 8443.0377\,\text{MWh}
$$

### Maintenance present-value factor

Maintenance is constant in real money and starts with operation.

$$
A=\frac{v\cdot \left(1-\frac{1}{{\left(1+i\right)}^{N}}\right)}{i}
$$

$$
A\approx \frac{0.88999644\times \left(1-\frac{1}{{\left(1+0.06\right)}^{13}}\right)}{0.06}
$$

$$
A\approx 7.8788563\,\text{yr}
$$

### Present overhaul cost

A contractual site-wide overhaul payment falls in calendar year eight even if startup slips.

$$
R_0=\frac{R}{{\left(1+i\right)}^{8}}
$$

$$
R_0\approx \frac{100}{{\left(1+0.06\right)}^{8}}
$$

$$
R_0\approx 62.741237\,\text{kCAD}
$$

### Total present cost

Include investment, operating premium and contractual payment. No salvage is credited.

$$
C_0=K+M\cdot A+R_0
$$

$$
C_0\approx 550+12\times 7.8788563+62.741237
$$

$$
C_0\approx 707.28751\,\text{kCAD}
$$

### Present energy benefit

Multiply MWh by CAD per MWh and divide by 1,000 for thousands of dollars.

$$
B_0=\frac{p\cdot E_{PV}}{1000}
$$

$$
B_0\approx \frac{90\times 8443.0377}{1000}
$$

$$
B_0\approx 759.8734\,\text{kCAD}
$$

### Net present value

Positive values create financial surplus under the stated service and price assumptions.

$$
V=B_0-C_0
$$

$$
V\approx 759.8734-707.28751
$$

$$
V\approx 52.585882\,\text{kCAD}
$$

### Cost of conserved energy

This equals the constant real avoided price at zero net present value.

$$
c_*=\frac{1000\cdot C_0}{E_{PV}}
$$

$$
c_*\approx \frac{1000\times 707.28751}{8443.0377}
$$

$$
c_*\approx 83.771687\,\text{CAD/MWh}
$$

### Upfront capital margin

The project has a 650 kCAD initial allocation. Later expenses use separate budgets.

$$
G=650-K
$$

$$
G\approx 650-550
$$

$$
G\approx 100\,\text{kCAD}
$$

Net present value = 52.5859 kCAD. Cost of conserved energy = 83.7717 CAD/MWh. The selected test passes. Despite losing two operating years the project clears both screens. The avoided price exceeds the break-even cost by only about CAD 6.23/MWh. Test lower tariffs and worse persistence.

**Pitfall** · Discount constant-dollar savings at a nominal rate.

Use a consistent real or nominal convention for every dated cash flow and the discount rate.

**Pitfall** · Shift every future obligation with commissioning.

Identify fixed contractual dates separately from age-triggered maintenance and renewal.

**Pitfall** · Rank exclusively by simple payback.

Check discounted lifetime value and feasible combinations under the available capital and shutdown windows.

### Predict the map trial

Keep all case A settings except First-year energy conserved = 750 MWh and Annual fractional deterioration = 0.1. How will Net present value change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with First-year energy conserved set to 500 MWh. Keep the other inputs fixed. Find Net present value (kCAD).

1.2 · Use case A with First-year energy conserved set to 850 MWh. Keep the other inputs fixed. Find Net present value (kCAD).

1.3 · Use case A with First-year energy conserved set to 1250 MWh. Keep the other inputs fixed. Find Net present value (kCAD).

1.4 · Use case A with First-year energy conserved set to 1650 MWh. Keep the other inputs fixed. Find Net present value (kCAD).

1.5 · Use case A with First-year energy conserved set to 2000 MWh. Keep the other inputs fixed. Find Net present value (kCAD).

## Practice 2

2.1 · Use case B with Annual fractional deterioration set to 0. Keep the other inputs fixed. Find Cost of conserved energy (CAD/MWh).

2.2 · Use case B with Annual fractional deterioration set to 0.03. Keep the other inputs fixed. Find Cost of conserved energy (CAD/MWh).

2.3 · Use case B with Annual fractional deterioration set to 0.06. Keep the other inputs fixed. Find Cost of conserved energy (CAD/MWh).

2.4 · Use case B with Annual fractional deterioration set to 0.09. Keep the other inputs fixed. Find Cost of conserved energy (CAD/MWh).

2.5 · Use case B with Annual fractional deterioration set to 0.12. Keep the other inputs fixed. Find Cost of conserved energy (CAD/MWh).

## Knowledge check

1. What changes when physical savings deteriorate?

- A. The actual annual MWh avoided
- B. The initial payment date automatically
- C. The mathematical unit conversion
- D. The number of days in a year

2. When does the teaching project break even?

- A. First-year benefit equals maintenance.
- B. The investment fits the budget.
- C. Avoided price equals cost of conserved energy.
- D. The first invoice arrives.

3. What happens to the year-eight commitment if startup slips two years here?

- A. It becomes an annual charge.
- B. Its date stays unchanged.
- C. It vanishes.
- D. Its date moves to year ten.

4. What should a constrained independent project portfolio maximize for a financial objective?

- A. Shortest standalone payback
- B. Individual savings percentages added together
- C. Number of installed projects
- D. Total feasible net present value

5. Given Annual fractional deterioration = 0.095, Annual real discount rate = 0.13, find Successive discounted energy ratio.

- A. 0.800885
- B. 0.4525
- C. 0.9690265
- D. 1.02265

6. Given Year-eight overhaul = 20 kCAD, Annual real discount rate = 0.055, find Present overhaul cost.

- A. 7.524016 kCAD
- B. 13.03198 kCAD
- C. 30.69373 kCAD
- D. 0.6515989 kCAD

7. Given Real avoided energy price = 125 CAD/MWh, Discounted energy conserved = 2886.6823011 MWh, find Present energy benefit.

- A. 328.0321 kCAD
- B. 624.9851 kCAD
- C. 208.3284 kCAD
- D. 360.8353 kCAD

8. Given Initial investment = 225 kCAD, find Upfront capital margin.

- A. 649 kCAD
- B. 875 kCAD
- C. 425 kCAD
- D. 245.3739 kCAD

## Research extension

Rebuild the annual cash flows explicitly and verify the geometric result. Introduce one age-triggered renewal, a delayed capital payment and a second project competing for the same shutdown. Report the range of prices at which the preferred sequence changes.

## References

- [NIST Handbook 135 · Life cycle costing, 2025 edition](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf)
- [US DOE · Building life cycle cost programs](https://www.energy.gov/cmei/femp/building-life-cycle-cost-programs)

# EEC20 · Capstone · Defend a retrofit claim

## Can the plant substantiate a 20% saving?

- Reconcile a site boundary across electricity purchases and LHV gas receipts.
- Predict unchanged-plant demand under an independently observed product mix.
- Distinguish positive savings from evidence that a 20% target has been met.
- Defend a capital package under peak power, quality, uncertainty and timing constraints.

## Start the audit at the dispatch dock

A packaged-food plant measures tonnes shipped. The dryer measures tonnes leaving the belt. The two can diverge when product waits for quality release, returns for rework or has a changed moisture specification. Start with accepted mass and reconstruct the relation between wet feed, evaporation and saleable product. A reduction in heat per wet tonne could be produced by leaving water in the product. If the moisture limit was violated, those hours cannot be offered as evidence of equivalent duty.

Follow the heat back through steam coils, distribution, boiler and makeup water. Follow electricity through the compressor, chilled-water loop, conveyor and air-handling units. Mark the meter location on each path. A condensate return meter tells you about recovery. The gas meter records its eventual consequence together with all the other boiler changes. Adding the two savings estimates to a site claim would count some joules twice.

![EEC20 · Capstone · Defend a retrofit claim](EEC20_equipment.svg)

Annual worked example B. The sum is an energy ledger, not a physical junction. Purchases total 14,208.89 MWh. The hourly project uses separate input files.

## Build the year that cannot be observed

After commissioning, the old plant no longer exists in the reporting period. The baseline represents its estimated response to the actual operating conditions. Specify the variables that would have changed independently of the retrofit. Production orders and outdoor temperature are reasonable candidates. Boiler firing rate is a consequence of the improvement. Using it as an adjustment variable can remove the saving the analyst is trying to measure.

Centre the annual model on the design year. A tonne of intensive product has the ordinary production requirement plus a route premium. If intensive output rises while total tonnage stays fixed, only the premium changes. If it rises through an additional order, count both components. Request the production ledger before deciding which occurred. Examine the combinations in the calibration sample. A familiar annual total can conceal a product mix that has never run on a cold night.

![EEC20 · Capstone · Defend a retrofit claim](EEC20_detail.svg)

These are the two annual teaching cases. The solid dot shows the estimate and the endpoints show a two-sided 95% interval using the fixed adjusted reference.

## Reconcile the independent electrical service

A heat-recovery skid is installed near the receiving dock. A second utility account supplies its pumps. The monthly plant spreadsheet still imports only the original account. The recovered heat appears in the boiler trend, yet the cost of moving it is invisible. Verify meter boundaries with the one-line diagram, a register list and an interval test during a known operating transition.

Define a positive residual as energy purchased but absent from the departmental totals. Keep it visible and compare it with instrument uncertainty. For a change in metering topology, reconstruct both years on the same boundary or document a non-routine adjustment with supporting data. A fitted intercept can hide a constant missing load in the training period. It cannot predict a new external service after commissioning.

![EEC20 · Capstone · Defend a retrofit claim](EEC20_study.svg)

Vary Reporting gas on LHV basis with the remaining inputs fixed at A or B. Markers show the two specified cases.

## Separate uncertainty from an incomplete model

The site may have saved energy even if the improvement falls below the contractual target. Test those statements separately. For a fixed adjusted reference, a lower endpoint above zero supports a positive saving. To demonstrate a 20% improvement under the stated rule, that same endpoint must reach or exceed one fifth of the reference. A positive point estimate alone establishes neither conclusion. The 1.96 multiplier selects the lower end of a two-sided 95% interval, equivalent to a one-sided 97.5% lower bound under the stipulated normal model.

The reported combined uncertainty must include dependencies. The same corrected gas register may affect both the model calibration and the reporting consumption. A persistent scale factor behaves differently from independent pulse noise. Build a covariance table before sampling. If the adjustment denominator is uncertain, model the distribution of the decision margin directly. Repeated sampling cannot establish that an excluded motor was physically outside the audit.

![Why identical invoices support different claims](EEC20_principle.svg)

**Figure 4 · Why identical invoices support different claims.** Margin above target falls by 1,683.2 MWh from A to B. The last column gives B minus A. Differences use unrounded values.

## Preserve the order of the expensive hours

One megawatt-hour of savings at 03:00 can lower the bill without freeing connection capacity at 17:00. A heat pump may reduce purchased site energy and increase maximum electrical import simultaneously. Keep fuel, electric energy and interval power in separate columns. When a project lowers boiler demand, calculate the new heating load before selecting the replacement heat pump. Its source may also be affected by exhaust recovery.

A recovery project that removes 300 kW of useful heat during two peak hours can displace 100 kW of compressor input at a COP of three. Add a 12 kW pump operating at the same time and the net relief falls to 88 kW. A pre-existing 150 kW shortfall leaves 62 kW to be served. If the hot stream becomes available after the peak, the same annual thermal quantity may offer no relief during the event.

![How far above or below the guarantee is the lower bound?](EEC20_decision.svg)

**Figure 5 · How far above or below the guarantee is the lower bound?** Each curve changes one input from case A, marked by the circle. The vertical scales differ. Compare the output ranges to judge the size of each effect. Require the lower endpoint to reach 20% of the fixed adjusted reference.

![Operating map · Evidence beyond the 20% target](EEC20_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Reporting gas on LHV basis and vertically for Reporting electricity. Require the lower endpoint to reach 20% of the fixed adjusted reference. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Turn a project ranking into an operating commitment

Establish feasibility before discounting benefits. A proposal that cannot maintain line temperature, air supply, refrigeration or electrical service needs redesign. For the remaining packages construct annual cash flows including renewal, maintenance, shutdown and deterioration. Compare each with the same compliant operating alternative. Include only incremental charges that will change on the invoice. Applying a full blended rate to avoided consumption may credit fixed charges that remain payable.

Ask what would change the recommendation. If the decisive assumption is load coincidence, collect synchronized measurements before ordering equipment. If it is a short warranty or an uncertain heat sink, include an acceptance test and a remedy in the procurement requirements. Deliver an hourly residual profile to the network engineer with the measurement boundary, units, time convention and known omissions attached. Preserve the rejected alternatives and the first constraint each one failed.

## Scope

The annual coefficients are stipulated for the screening exercise. They apply to unchanged products, base temperature and operating regime. The separate audit file requires students to estimate coefficients from hourly observations. A narrow statistical interval cannot repair a missing service or unsupported change in product quality.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $E_r$ | Reporting electricity | MWh | electric |
| $G_r$ | Reporting gas on LHV basis | GJ | gas |
| $M$ | Reporting output | t | tonnes |
| $D$ | Reporting heating degree days | K d | weather |
| $B$ | Additional intensive product | t | mix |
| $E_x$ | Omitted project electricity | MWh | aux |
| $u$ | Standard uncertainty of net savings | MWh | uncert |
| $E_b$ | Expected electricity | MWh | ebase |
| $G_b$ | Expected gas | GJ | gbase |
| $E_0$ | Adjusted purchased energy | MWh | basis |
| $E_1$ | Reconciled use | MWh | used |
| $S$ | Adjusted energy saved | MWh | saved |
| $s$ | Point saving | % | fraction |
| $S_L$ | Lower endpoint | MWh | lower |
| $m$ | Evidence beyond the 20% target | MWh | margin |
| $C$ | Annual variable bill avoided | kCAD | bill |

Divide gas in GJ by 3.6 to obtain MWh. A margin measured in MWh cannot be compared directly with an annual cost or peak kW.

$$
E_b=6500+0.1\cdot \left(M-40000\right)+0.04\cdot B
$$

Start at 6,500 MWh. Apply 100 kWh per extra tonne and another 40 kWh per intensive tonne substituted at fixed total production.

$$
G_b=42000+0.6\cdot \left(M-40000\right)+4\cdot \left(D-3000\right)+0.12\cdot B
$$

Use 0.6 GJ per tonne, 4 GJ per heating degree day and 0.12 GJ per incremental intensive tonne. Hold balance temperature fixed.

$$
E_0=E_b+\frac{G_b}{3.6}
$$

Convert LHV gas using 3.6 GJ per MWh. This site-energy convention carries no upstream primary energy weighting.

$$
E_1=E_r+E_x+\frac{G_r}{3.6}
$$

The reporting electricity register excludes a project auxiliary in a separate service. Add its independent register exactly once.

$$
S=E_0-E_1
$$

Subtract all reporting inputs from the prediction for unchanged equipment at current production and weather.

$$
s=\frac{100\cdot S}{E_0}
$$

Use the adjusted counterfactual as the denominator.

$$
S_L=S-1.96\cdot u
$$

Assume a normal combined error on net savings and use the lower endpoint of a two-sided 95% interval.

$$
m=S_L-0.2\cdot E_0
$$

Compare with one fifth of the frozen reference. This decision treats the policy denominator as fixed after adjustment.

$$
C=0.1\cdot \left(E_b-E_r-E_x\right)+0.012\cdot \left(G_b-G_r\right)
$$

Value electricity at 100 CAD per MWh and gas at 12 CAD per GJ. Exclude fixed and peak charges in this screen.

## Derivation

### Convert all purchases to a common basis

A MWh represents $10^6(3600)$ joules. Divide gas in GJ by 3.6 and add purchased MWh. Gross utility totals are $E_b+G_b/3.6$. Replacing the boiler efficiency with a higher value changes input consumption, not the definition of a purchased unit.

### Derive the product adjustment

Let ordinary and intensive requirements be $a$ and $a+b$. If intensive tonnes are $B$ and total tonnes are $M$, then $a(M-B)+(a+b)B=aM+bB$. Subtract the same identity for the design year. The intercept absorbs the unchanged portion.

### Set a test that matches the guarantee

For a fixed reference $E_0$ and fraction $q$, require $S-1.96u\ge qE_0$. Rearrangement gives $E_1\le (1-q)E_0-1.96u$. Each additional MWh of omitted consumption consumes one MWh of margin.

## Go deeper

### Propagate uncertainty through the target

For random baseline $X$ and use $Y$, form $D=0.8X-Y$. Its variance is $0.64V_X+V_Y-1.6\,\mathrm{Cov}(X,Y)$. Estimate the covariance from shared calibration and operating inputs. A ratio interval obtained by dividing both endpoints by a fluctuating denominator can misrepresent the decision.

### Preserve clustering in the holdout

Estimate the correlation length using residuals on the validation period. Resample entire operating days or weeks and refit the model on each draw. Carry the sampled parameters into all reporting hours together. Simulate the reporting residuals in blocks as well, including the common meter effects once per replicate. Compare the 2.5th percentile of the resulting predictive margin with the independent-hour approximation. Avoid adding a second allowance for any uncertainty represented in these draws.

### Test a change in operating regime

Fit separate slopes for day production and cleaning. Hold out complete winter weeks and compare bias by mode with the pooled fit. A smaller annual error can hide a severe cold-hour bias. Reject a model for capacity planning if it systematically misses peak demand even when annual billing predictions pass.

## A year at design production

The BC food plant reports 5,200 MWh and 32,000 GJ at its original production and weather. Assess the 20% target with a 200 MWh standard uncertainty.

- Reporting electricity  $E_r=5200\,\text{MWh}$
- Reporting gas on LHV basis  $G_r=32000\,\text{GJ}$
- Reporting output  $M=40000\,\text{t}$
- Reporting heating degree days  $D=3000\,\text{K d}$
- Additional intensive product  $B=0\,\text{t}$
- Omitted project electricity  $E_x=0\,\text{MWh}$
- Standard uncertainty of net savings  $u=200\,\text{MWh}$

### Expected electricity

Start at 6,500 MWh. Apply 100 kWh per extra tonne and another 40 kWh per intensive tonne substituted at fixed total production.

$$
E_b=6500+0.1\cdot \left(M-40000\right)+0.04\cdot B
$$

$$
E_b\approx 6500+0.1\times \left(40000-40000\right)+0.04\times 0
$$

$$
E_b\approx 6500\,\text{MWh}
$$

### Expected gas

Use 0.6 GJ per tonne, 4 GJ per heating degree day and 0.12 GJ per incremental intensive tonne. Hold balance temperature fixed.

$$
G_b=42000+0.6\cdot \left(M-40000\right)+4\cdot \left(D-3000\right)+0.12\cdot B
$$

$$
G_b\approx 42000+0.6\times \left(40000-40000\right)+4\times \left(3000-3000\right)+0.12\times 0
$$

$$
G_b\approx 42000\,\text{GJ}
$$

### Adjusted purchased energy

Convert LHV gas using 3.6 GJ per MWh. This site-energy convention carries no upstream primary energy weighting.

$$
E_0=E_b+\frac{G_b}{3.6}
$$

$$
E_0\approx 6500+\frac{42000}{3.6}
$$

$$
E_0\approx 18166.667\,\text{MWh}
$$

### Reconciled use

The reporting electricity register excludes a project auxiliary in a separate service. Add its independent register exactly once.

$$
E_1=E_r+E_x+\frac{G_r}{3.6}
$$

$$
E_1\approx 5200+0+\frac{32000}{3.6}
$$

$$
E_1\approx 14088.889\,\text{MWh}
$$

### Adjusted energy saved

Subtract all reporting inputs from the prediction for unchanged equipment at current production and weather.

$$
S=E_0-E_1
$$

$$
S\approx 18166.667-14088.889
$$

$$
S\approx 4077.7778\,\text{MWh}
$$

### Point saving

Use the adjusted counterfactual as the denominator.

$$
s=\frac{100\cdot S}{E_0}
$$

$$
s\approx \frac{100\times 4077.7778}{18166.667}
$$

$$
s\approx 22.446483\,\text{\%}
$$

### Lower endpoint

Assume a normal combined error on net savings and use the lower endpoint of a two-sided 95% interval.

$$
S_L=S-1.96\cdot u
$$

$$
S_L\approx 4077.7778-1.96\times 200
$$

$$
S_L\approx 3685.7778\,\text{MWh}
$$

### Evidence beyond the 20% target

Compare with one fifth of the frozen reference. This decision treats the policy denominator as fixed after adjustment.

$$
m=S_L-0.2\cdot E_0
$$

$$
m\approx 3685.7778-0.2\times 18166.667
$$

$$
m\approx 52.444444\,\text{MWh}
$$

### Annual variable bill avoided

Value electricity at 100 CAD per MWh and gas at 12 CAD per GJ. Exclude fixed and peak charges in this screen.

$$
C=0.1\cdot \left(E_b-E_r-E_x\right)+0.012\cdot \left(G_b-G_r\right)
$$

$$
C\approx 0.1\times \left(6500-5200-0\right)+0.012\times \left(42000-32000\right)
$$

$$
C\approx 250\,\text{kCAD}
$$

The adjusted point saving is 4,077.78 MWh, about 22.45%. The lower endpoint clears the fixed target by 52.44 MWh. A modest revision to the uncertainty or omitted auxiliary load could reverse the decision.

## A quieter and warmer year

Hold the two invoices fixed. Output falls by 4,000 tonnes, the weather is milder and 1,000 additional tonnes use the intensive route. An external project service consumes 120 MWh.

- Reporting electricity  $E_r=5200\,\text{MWh}$
- Reporting gas on LHV basis  $G_r=32000\,\text{GJ}$
- Reporting output  $M=36000\,\text{t}$
- Reporting heating degree days  $D=2400\,\text{K d}$
- Additional intensive product  $B=1000\,\text{t}$
- Omitted project electricity  $E_x=120\,\text{MWh}$
- Standard uncertainty of net savings  $u=320\,\text{MWh}$

### Expected electricity

Start at 6,500 MWh. Apply 100 kWh per extra tonne and another 40 kWh per intensive tonne substituted at fixed total production.

$$
E_b=6500+0.1\cdot \left(M-40000\right)+0.04\cdot B
$$

$$
E_b\approx 6500+0.1\times \left(36000-40000\right)+0.04\times 1000
$$

$$
E_b\approx 6140\,\text{MWh}
$$

### Expected gas

Use 0.6 GJ per tonne, 4 GJ per heating degree day and 0.12 GJ per incremental intensive tonne. Hold balance temperature fixed.

$$
G_b=42000+0.6\cdot \left(M-40000\right)+4\cdot \left(D-3000\right)+0.12\cdot B
$$

$$
G_b\approx 42000+0.6\times \left(36000-40000\right)+4\times \left(2400-3000\right)+0.12\times 1000
$$

$$
G_b\approx 37320\,\text{GJ}
$$

### Adjusted purchased energy

Convert LHV gas using 3.6 GJ per MWh. This site-energy convention carries no upstream primary energy weighting.

$$
E_0=E_b+\frac{G_b}{3.6}
$$

$$
E_0\approx 6140+\frac{37320}{3.6}
$$

$$
E_0\approx 16506.667\,\text{MWh}
$$

### Reconciled use

The reporting electricity register excludes a project auxiliary in a separate service. Add its independent register exactly once.

$$
E_1=E_r+E_x+\frac{G_r}{3.6}
$$

$$
E_1\approx 5200+120+\frac{32000}{3.6}
$$

$$
E_1\approx 14208.889\,\text{MWh}
$$

### Adjusted energy saved

Subtract all reporting inputs from the prediction for unchanged equipment at current production and weather.

$$
S=E_0-E_1
$$

$$
S\approx 16506.667-14208.889
$$

$$
S\approx 2297.7778\,\text{MWh}
$$

### Point saving

Use the adjusted counterfactual as the denominator.

$$
s=\frac{100\cdot S}{E_0}
$$

$$
s\approx \frac{100\times 2297.7778}{16506.667}
$$

$$
s\approx 13.920302\,\text{\%}
$$

### Lower endpoint

Assume a normal combined error on net savings and use the lower endpoint of a two-sided 95% interval.

$$
S_L=S-1.96\cdot u
$$

$$
S_L\approx 2297.7778-1.96\times 320
$$

$$
S_L\approx 1670.5778\,\text{MWh}
$$

### Evidence beyond the 20% target

Compare with one fifth of the frozen reference. This decision treats the policy denominator as fixed after adjustment.

$$
m=S_L-0.2\cdot E_0
$$

$$
m\approx 1670.5778-0.2\times 16506.667
$$

$$
m\approx -1630.7556\,\text{MWh}
$$

### Annual variable bill avoided

Value electricity at 100 CAD per MWh and gas at 12 CAD per GJ. Exclude fixed and peak charges in this screen.

$$
C=0.1\cdot \left(E_b-E_r-E_x\right)+0.012\cdot \left(G_b-G_r\right)
$$

$$
C\approx 0.1\times \left(6140-5200-120\right)+0.012\times \left(37320-32000\right)
$$

$$
C\approx 145.84\,\text{kCAD}
$$

The old plant would have required 6,140 MWh and 37,320 GJ. Reconciled use is 14,208.89 MWh. A saving of 2,297.78 MWh is credible at the assumed uncertainty, but the point estimate of 13.92% already misses the target.

## Plant Reality

### A convincing invoice comparison fails the guarantee

Two project reports show exactly the same electricity and gas invoices. One year has fewer orders, a warmer winter and a more intensive mix. A new service supplies auxiliary equipment outside the main electricity account. Management asks which report it can sign.

The baseline must describe the energy the old plant would have bought for the work actually delivered. A lower adjusted reference leaves less room for savings. Omitted project loads raise reporting consumption when brought into the boundary. Both changes push the measured benefit down.

Reconcile the field readings · Case B

### Adjusted purchased energy

Convert LHV gas using 3.6 GJ per MWh. This site-energy convention carries no upstream primary energy weighting.

$$
E_0=E_b+\frac{G_b}{3.6}
$$

$$
E_0\approx 6140+\frac{37320}{3.6}
$$

$$
E_0\approx 16506.667\,\text{MWh}
$$

### Reconciled use

The reporting electricity register excludes a project auxiliary in a separate service. Add its independent register exactly once.

$$
E_1=E_r+E_x+\frac{G_r}{3.6}
$$

$$
E_1\approx 5200+120+\frac{32000}{3.6}
$$

$$
E_1\approx 14208.889\,\text{MWh}
$$

### Adjusted energy saved

Subtract all reporting inputs from the prediction for unchanged equipment at current production and weather.

$$
S=E_0-E_1
$$

$$
S\approx 16506.667-14208.889
$$

$$
S\approx 2297.7778\,\text{MWh}
$$

### Evidence beyond the 20% target

Compare with one fifth of the frozen reference. This decision treats the policy denominator as fixed after adjustment.

$$
m=S_L-0.2\cdot E_0
$$

$$
m\approx 1670.5778-0.2\times 16506.667
$$

$$
m\approx -1630.7556\,\text{MWh}
$$

### What to measure

Reconcile accepted tonnes to shift records and check whether new products fall inside the observed range. Match gas heating-value conventions, record weather source and obtain the auxiliary account independently. Keep dated records of exceptional changes and the authorization for every adjustment.

### Operating decision

The 2,298 MWh point saving represents a material improvement but fails the 20% guarantee. Report the improvement and the contract decision separately. Submit the signed calculation with failed alternatives, missing evidence and the electrical load trace required for a capacity review.

## Lab

Audit a BC food plant, freeze its baseline and test an investment package against independent reporting data.

Require the lower endpoint to reach 20% of the fixed adjusted reference.

Submit a reproducible audit, a claim decision, an investment memo and an hourly load file for EST.

## Check your reasoning

### How much electricity belongs in the boundary?

Two utility accounts report 5,200 and 120 MWh. A 100 MWh pump submeter sits inside the second service.

The accounts sum to 5,320 MWh. The submeter explains 100 of the 120 MWh and leaves 20 MWh for investigation. Adding it again would depress the apparent saving by 100 MWh.

### Which amount can be used for the package?

Two projects independently claim 400 and 300 MWh against the original plant. A combined test measures 620 MWh.

The difference is 620 − 400 − 300 = −80 MWh. With the first installed, the incremental second benefit is only 220 MWh. At 100 CAD/MWh, ignoring the interaction overvalues the package by 8,000 CAD each year.

### Does an existing 150 kW peak gap disappear?

A recovery skid reduces heat duty by 300 kW for two hours. The heat pump COP is 3 and the skid draws 12 kW.

Compressor relief is 100 kW. Net relief is 88 kW. The remaining gap is 62 kW or 124 kWh over two hours. Check the starting inventory and conversion losses before offering a storage solution.

### Can an apparently large annual reduction satisfy the 20% guarantee?

Start from case A. Set Reporting gas on LHV basis = 34000 GJ, Reporting electricity = 5450 MWh. Require the lower endpoint to reach 20% of the fixed adjusted reference.

### Expected electricity

Start at 6,500 MWh. Apply 100 kWh per extra tonne and another 40 kWh per intensive tonne substituted at fixed total production.

$$
E_b=6500+0.1\cdot \left(M-40000\right)+0.04\cdot B
$$

$$
E_b\approx 6500+0.1\times \left(40000-40000\right)+0.04\times 0
$$

$$
E_b\approx 6500\,\text{MWh}
$$

### Expected gas

Use 0.6 GJ per tonne, 4 GJ per heating degree day and 0.12 GJ per incremental intensive tonne. Hold balance temperature fixed.

$$
G_b=42000+0.6\cdot \left(M-40000\right)+4\cdot \left(D-3000\right)+0.12\cdot B
$$

$$
G_b\approx 42000+0.6\times \left(40000-40000\right)+4\times \left(3000-3000\right)+0.12\times 0
$$

$$
G_b\approx 42000\,\text{GJ}
$$

### Adjusted purchased energy

Convert LHV gas using 3.6 GJ per MWh. This site-energy convention carries no upstream primary energy weighting.

$$
E_0=E_b+\frac{G_b}{3.6}
$$

$$
E_0\approx 6500+\frac{42000}{3.6}
$$

$$
E_0\approx 18166.667\,\text{MWh}
$$

### Reconciled use

The reporting electricity register excludes a project auxiliary in a separate service. Add its independent register exactly once.

$$
E_1=E_r+E_x+\frac{G_r}{3.6}
$$

$$
E_1\approx 5450+0+\frac{34000}{3.6}
$$

$$
E_1\approx 14894.444\,\text{MWh}
$$

### Adjusted energy saved

Subtract all reporting inputs from the prediction for unchanged equipment at current production and weather.

$$
S=E_0-E_1
$$

$$
S\approx 18166.667-14894.444
$$

$$
S\approx 3272.2222\,\text{MWh}
$$

### Point saving

Use the adjusted counterfactual as the denominator.

$$
s=\frac{100\cdot S}{E_0}
$$

$$
s\approx \frac{100\times 3272.2222}{18166.667}
$$

$$
s\approx 18.012232\,\text{\%}
$$

### Lower endpoint

Assume a normal combined error on net savings and use the lower endpoint of a two-sided 95% interval.

$$
S_L=S-1.96\cdot u
$$

$$
S_L\approx 3272.2222-1.96\times 200
$$

$$
S_L\approx 2880.2222\,\text{MWh}
$$

### Evidence beyond the 20% target

Compare with one fifth of the frozen reference. This decision treats the policy denominator as fixed after adjustment.

$$
m=S_L-0.2\cdot E_0
$$

$$
m\approx 2880.2222-0.2\times 18166.667
$$

$$
m\approx -753.11111\,\text{MWh}
$$

Evidence beyond the 20% target = -753.111 MWh. Point saving = 18.0122 %. The selected test fails. The point estimate is only 18.01%. Even before the uncertainty allowance it misses 20%. The lower endpoint falls about 753 MWh below the required saving.

### What does the signed result reveal after reconciling both carriers and auxiliaries?

Start from case B. Set Reporting gas on LHV basis = 44000 GJ, Reporting electricity = 6800 MWh. Require the lower endpoint to reach 20% of the fixed adjusted reference.

### Expected electricity

Start at 6,500 MWh. Apply 100 kWh per extra tonne and another 40 kWh per intensive tonne substituted at fixed total production.

$$
E_b=6500+0.1\cdot \left(M-40000\right)+0.04\cdot B
$$

$$
E_b\approx 6500+0.1\times \left(36000-40000\right)+0.04\times 1000
$$

$$
E_b\approx 6140\,\text{MWh}
$$

### Expected gas

Use 0.6 GJ per tonne, 4 GJ per heating degree day and 0.12 GJ per incremental intensive tonne. Hold balance temperature fixed.

$$
G_b=42000+0.6\cdot \left(M-40000\right)+4\cdot \left(D-3000\right)+0.12\cdot B
$$

$$
G_b\approx 42000+0.6\times \left(36000-40000\right)+4\times \left(2400-3000\right)+0.12\times 1000
$$

$$
G_b\approx 37320\,\text{GJ}
$$

### Adjusted purchased energy

Convert LHV gas using 3.6 GJ per MWh. This site-energy convention carries no upstream primary energy weighting.

$$
E_0=E_b+\frac{G_b}{3.6}
$$

$$
E_0\approx 6140+\frac{37320}{3.6}
$$

$$
E_0\approx 16506.667\,\text{MWh}
$$

### Reconciled use

The reporting electricity register excludes a project auxiliary in a separate service. Add its independent register exactly once.

$$
E_1=E_r+E_x+\frac{G_r}{3.6}
$$

$$
E_1\approx 6800+120+\frac{44000}{3.6}
$$

$$
E_1\approx 19142.222\,\text{MWh}
$$

### Adjusted energy saved

Subtract all reporting inputs from the prediction for unchanged equipment at current production and weather.

$$
S=E_0-E_1
$$

$$
S\approx 16506.667-19142.222
$$

$$
S\approx -2635.5556\,\text{MWh}
$$

### Point saving

Use the adjusted counterfactual as the denominator.

$$
s=\frac{100\cdot S}{E_0}
$$

$$
s\approx \frac{100\times (-2635.5556)}{16506.667}
$$

$$
s\approx -15.966613\,\text{\%}
$$

### Lower endpoint

Assume a normal combined error on net savings and use the lower endpoint of a two-sided 95% interval.

$$
S_L=S-1.96\cdot u
$$

$$
S_L\approx (-2635.5556)-1.96\times 320
$$

$$
S_L\approx -3262.7556\,\text{MWh}
$$

### Evidence beyond the 20% target

Compare with one fifth of the frozen reference. This decision treats the policy denominator as fixed after adjustment.

$$
m=S_L-0.2\cdot E_0
$$

$$
m\approx (-3262.7556)-0.2\times 16506.667
$$

$$
m\approx -6564.0889\,\text{MWh}
$$

Evidence beyond the 20% target = -6564.09 MWh. Point saving = -15.9666 %. The selected test fails. Reconciled use exceeds the adjusted reference by about 2,636 MWh. Investigate the increased load and the 120 MWh auxiliary correction before attributing the deterioration to a specific project.

**Pitfall** · Normalize the baseline with the new equipment’s input.

A variable affected by the project can absorb its benefit. Use external service drivers and establish a causal basis for each.

**Pitfall** · Add independent project estimates to the measured site saving.

Use the site result once. Reconcile its difference from the equipment estimates as an interaction or an unresolved residual.

**Pitfall** · Treat the 20% target as a calibration requirement.

Freeze the model and decision rule first. A justified rejection earns full credit.

### Predict the map trial

Keep all case A settings except Reporting gas on LHV basis = 45500 GJ and Reporting electricity = 7000 MWh. How will Evidence beyond the 20% target change? Will the trial meet the selected test?

## Practice 1

1.1 · Use case A with Reporting gas on LHV basis set to 27000 GJ. Keep the other inputs fixed. Find Evidence beyond the 20% target (MWh).

1.2 · Use case A with Reporting gas on LHV basis set to 33000 GJ. Keep the other inputs fixed. Find Evidence beyond the 20% target (MWh).

1.3 · Use case A with Reporting gas on LHV basis set to 38500 GJ. Keep the other inputs fixed. Find Evidence beyond the 20% target (MWh).

1.4 · Use case A with Reporting gas on LHV basis set to 43500 GJ. Keep the other inputs fixed. Find Evidence beyond the 20% target (MWh).

1.5 · Use case A with Reporting gas on LHV basis set to 49000 GJ. Keep the other inputs fixed. Find Evidence beyond the 20% target (MWh).

## Practice 2

2.1 · Use case B with Reporting electricity set to 4500 MWh. Keep the other inputs fixed. Find Point saving (%).

2.2 · Use case B with Reporting electricity set to 5300 MWh. Keep the other inputs fixed. Find Point saving (%).

2.3 · Use case B with Reporting electricity set to 6050 MWh. Keep the other inputs fixed. Find Point saving (%).

2.4 · Use case B with Reporting electricity set to 6750 MWh. Keep the other inputs fixed. Find Point saving (%).

2.5 · Use case B with Reporting electricity set to 7500 MWh. Keep the other inputs fixed. Find Point saving (%).

## Knowledge check

1. Which quantity best represents unchanged dryer service?

- A. Accepted tonnes at fixed moisture
- B. Calendar days
- C. Boiler firing rate
- D. Kilowatt-hours per shift

2. A project moves electricity to another project account. What changes?

- A. Annual gas becomes irrelevant
- B. The new account is a saving
- C. Total electricity always falls
- D. The reconciliation boundary must include that account

3. Which result supports investment but may leave a peak problem?

- A. A small residual variance
- B. Positive NPV with insufficient coincident relief
- C. A high regression intercept
- D. A low gas tariff alone

4. When is a 20% claim supported under this fixed-reference decision rule?

- A. The lower interval endpoint reaches the target
- B. The entire interval is positive
- C. The point estimate reaches the target
- D. The model has a high training fit

5. Given Reporting output = 40000 t, Reporting heating degree days = 3100 K d, Additional intensive product = -1100 t, find Expected gas.

- A. 66268 GJ
- B. 90268 GJ
- C. 42268 GJ
- D. 18268.6 GJ

6. Given Adjusted energy saved = 1618.8888889 MWh, Adjusted purchased energy = 15501.111111 MWh, find Point saving.

- A. 6.029671 %
- B. 10.4437 %
- C. 18.08901 %
- D. 9.494269 %

7. Given Lower endpoint = 1985.1111111 MWh, Adjusted purchased energy = 18538.222222 MWh, find Evidence beyond the 20% target.

- A. 5692.756 MWh
- B. -3706.644 MWh
- C. 1985.111 MWh
- D. -1722.533 MWh

8. Given Expected electricity = 6066 MWh, Reporting electricity = 5750 MWh, Omitted project electricity = 200 MWh, Expected gas = 41848 GJ, Reporting gas on LHV basis = 42000 GJ, find Annual variable bill avoided.

- A. 49.776 kCAD
- B. 13.424 kCAD
- C. 9.776 kCAD
- D. -1.823138 kCAD

## Research extension

Refit the hourly baseline with a mode interaction and compare blocked validation errors. Repeat the investment decision under a 20% drop in heat recovery and identify the first failed service interval. Record how a new meter would reduce the most consequential uncertainty.

## References

- [US Department of Energy · Measurement and verification](https://www.energy.gov/sites/default/files/2024-10/mv_guide_5_0.pdf)
- [NIST engineering statistics handbook · Process modelling](https://www.itl.nist.gov/div898/handbook/pmd/pmd.htm)

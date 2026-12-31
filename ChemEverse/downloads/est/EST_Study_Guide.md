# Energy Storage & Transmission

Graduate • ChemEverse • Chmltech Academy

# ChemEverse • Energy Storage & Transmission

EST01–EST20 • Graduate • 35 guided hours plus the report

Start with Energy System Fundamentals or equivalent energy balances, heat transfer, basic calculus and spreadsheet skills. The examples use synthetic teaching inputs. They do not establish equipment guarantees or field operating limits.

| Module | Lessons | Time | Milestone |
|---|---|---:|---|
| Storage services and electrochemical systems | 01–05 | 8 h | Translate a load profile into a storage duty and challenge the power rating |
| Thermal, mechanical and chemical storage | 06–10 | 9 h | Compare useful delivery, losses and service temperature |
| Electrical and thermal transmission | 11–15 | 9 h | Check voltage, current, pumping and remote delivery |
| Integration, resilience and investment | 16–20 | 9 h | Defend a design against winter, outages and lifetime cost |

## Working through a lesson

1. Extract the ZIP before opening files. Read EST_Study_Guide.md in a Markdown viewer supporting LaTeX. All figures are local vector files. Use EST_Solutions.md after attempting the problems.
2. State the service and predict which limit will bind. Solve A, then B. Copy the Excel workbook and edit the yellow inputs within the listed ranges. Column C holds A and D holds B. Negative values in parentheses use accounting notation. The matching TSV files paste into cell A1 of an empty sheet.
3. Run each Python example with Python 3.10 or later. For notebooks install the dependencies in requirements.txt and launch JupyterLab in this folder. Restart the kernel and run all cells. The two examples, calculation function, check values and sensitivity chart are included. Keep EST20_dispatch.py beside the last notebook.
4. Each sweep CSV changes the first map input. The map CSV varies two inputs with all other values at case A. A passes_test value of 1 means that point clears the stated classroom criterion only. The .mjs files export the same model for use in JavaScript. Inspect labels and units in the guide.
5. Submit the lesson analysis and document one assumption that could reverse your conclusion. Finish with EST20_Design_brief.md. Keep the winter data separate until the design is frozen.

## Assessment

Quizzes contribute 10% and practice 10%, computational labs 30%, technical analysis 20% and the capstone 30%. For each module submit one calculation record comparing both cases and one engineering memo identifying the governing constraint, evidence and uncertainty. Include your model changes, units, assumptions and checks. The capstone has its own 100-point rubric.

Attempt all eight quiz questions and one draw from each practice pool per lesson. Use the other draws for revision. Choose one independent research extension per module for the memo. The notebook provides the starting model. Mark new assumptions and distinguish your code from the supplied calculations.


# EST01 · Power, energy and service duration

## How can equal daily energy require different storage sizes?

- Calculate the storage power and energy needed from measured AC demand and an import ceiling.
- Size converter power and accessible inventory independently.
- Prove how rearranging a fixed set of loads changes the storage size.
- Reject an apparently adequate design using its final inventory.

## Start at the constrained meter

A packaging line starts a chiller while two ovens are drawing power. The meter rises to 1,250 kW behind a 1,100 kW connection. The store has to inject the difference on the plant side of that meter. If its own cooling system starts with discharge, the net injection must still reach 150 kW. Mark the metering point, connection limit and loads already present in the historian record before specifying equipment.

A billing demand averaged over fifteen minutes and a physical limit on a cable need separate tests. An average reading can conceal a short excursion. Establish what the constraint measures, the averaging window and how quickly a controller can respond.

![EST01 · Power, energy and service duration](EST01_equipment.svg)

Two 150 kW excess loads each last two hours. The energy per event is fixed. Only the 100 kW spare capacity below the import ceiling is available to recharge. Limit the usable interval to 80% of nameplate and count losses on each conversion.

## Separate the height from the area

On the net-demand trace, the greatest vertical distance above the ceiling gives the required discharge power. The area above it measures energy served over the horizon. Integrating kilowatts against hours yields kilowatt-hours. A tall, narrow compressor start can control converter size while a modest, sustained refrigeration load controls inventory.

A duration stated on a quotation has an implicit numerator and denominator. A 600 kWh internal inventory divided by 150 kW AC gives four hours only with complete accessibility and perfect discharge conversion. A usable window of 80% and a discharge efficiency of 95% reduce the net service to 456 kWh, or 3.04 h at that rate.

![EST01 · Power, energy and service duration](EST01_detail.svg)

A gap can halve required storage without changing the total energy of the two peaks.

## Watch the low point move

Imagine the internal inventory as a running account. Discharge draws more than the load receives. Charging returns less than the grid supplies. Each time the account reaches its upper bound the controller must stop accepting energy. An empty interval early in the record is valuable only if it follows depletion or if the initial inventory left room.

In the two-batch experiment, the first peak opens exactly one peak’s worth of space. An arbitrarily long gap cannot bank more than that amount when the day began full. As the gap grows, the required swing initially falls linearly, then reaches a lower bound set by one uninterrupted withdrawal.

![EST01 · Power, energy and service duration](EST01_study.svg)

Vary Peak excess over import limit with the remaining inputs fixed at A or B. Markers show the two specified cases. Larger peaks require more nameplate energy and reduce the end-of-day refill margin. With a four-hour gap, the size requirement rises more steeply once one peak uses more than the gap can restore.

## Why ranking loads loses information

Sort consecutive meter readings from high to low. The resulting duration curve preserves total imported energy before storage, peak demand and hours above a limit. Sorting destroys the order in which a battery would encounter opportunities to recharge. No operation on that curve alone distinguishes adjacent production batches from batches separated by a lull.

Keep the original timestamps, the interval lengths and the timezone with each reading. For an irregular series, the height of a sample is a power only when the instrument reports a rate. A meter increment in kWh must be divided by its interval in hours before comparing it with a kW ceiling.

![What a sorted load curve hides](EST01_principle.svg)

**Figure 4 · What a sorted load curve hides.** Both eight-hour windows contain four peak hours and four recharge hours. Sorting them removes the order. Only the separated peaks let the same stored energy serve twice.

## Prove the next day can start

After the second peak the store must recover its full initial inventory if the same operating day is to repeat. Compare prospective charge during the remaining hours with the draw still outstanding. A negative margin grows into a cumulative deficit across multiple days. Additional capacity might postpone failure but cannot provide a continuing energy supply.

A positive daily margin is conditional on the chronological test. A recharge opportunity may coincide with a tariff restriction, an unavailable charger or another load starting early. Submit the maximum power, required energy swing, refill schedule and limiting assumptions together. Recheck them against the least favourable observed production sequence.

![Can tomorrow start full?](EST01_decision.svg)

**Figure 5 · Can tomorrow start full?** A 150 kW peak lasting two hours removes 315.79 kWh internally at 95% efficiency. Restoring that energy at 100 kW AC adds 95 kWh per hour. Reserve a continuous 3.32 h window per withdrawal.

![Operating map · Nominal energy needed](EST01_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Peak excess over import limit and vertically for Length of each peak. The example store has 800 kWh of nameplate capacity. Check both its size and whether the remaining night can restore inventory. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Two identical rectangular peaks start the day with a full store. The AC charger can absorb the stated spare power during all other hours. Both conversions have the same efficiency. Ignore standby loss. Size discharge power for the peak excess separately. A negative refill margin invalidates the repeating schedule regardless of rating.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P_{p}$ | Peak excess over import limit | kW | peak |
| $t_{p}$ | Length of each peak | h | width |
| $t_{g}$ | Recharge gap | h | gap |
| $P_{c}$ | Usable off-peak charging power | kW | spare |
| $\eta$ | One-way efficiency | 1 | eta |
| $w$ | Usable fraction of nameplate | 1 | window |
| $E_{p}$ | AC energy per peak | kWh | pulse |
| $D$ | Inventory per peak | kWh | withdraw |
| $R$ | Gap refill | kWh | restore |
| $U$ | Maximum inventory draw | kWh | swing |
| $E_{N}$ | Nominal energy needed | kWh | rating |
| $h_{r}$ | Full refill time per peak | h | hours |
| $t_{r}$ | Time available after peaks | h | tail |
| $M$ | End-of-day refill margin | kWh | margin |

Multiplying AC kW by hours gives AC kWh. Divide by discharge efficiency and the accessible fraction to obtain nameplate kWh.

$$
E_{p}=P_{p}\cdot t_{p}
$$

Multiply only the excess over the import ceiling by the time spent at that excess.

$$
D=\frac{E_{p}}{\eta}
$$

The storage medium must release more energy than reaches the AC meter when efficiency is below one.

$$
R=\min\left(D,P_{c}\cdot t_{g}\cdot \eta\right)
$$

A store starting full cannot accept more in the gap than the first peak removed.

$$
U=2\cdot D-R
$$

The low point occurs at the end of the second peak. The two identical withdrawals share any intervening refill.

$$
E_{N}=\frac{U}{w}
$$

Reserve and upper cut-off make only the stated fraction of the installed inventory usable.

$$
h_{r}=\frac{D}{P_{c}\cdot \eta}
$$

Divide the internal withdrawal by the rate at which charging replenishes internal energy.

$$
t_{r}=24-2\cdot t_{p}-t_{g}
$$

The two peaks and their gap occupy part of a 24 h day starting with the first peak.

$$
M=t_{r}\cdot P_{c}\cdot \eta-U
$$

A negative internal energy margin prevents repetition. Positive margin is a potential surplus of charging opportunity, not additional stored energy.

## Derivation

### From meter readings to converter size

Let $L_i$ be demand before storage and $G$ the ceiling in kW. With no simultaneous charging, import is $L_i-P_{d,i}$. Requiring import at or below the ceiling gives $P_{d,i}\ge L_i-G$. Nonnegative dispatch makes the smallest injection $\max(0,L_i-G)$. The greatest such value determines the minimum discharge rating at the bus.

### Locate the largest withdrawal

For one peak, $D=P_p t_p/\eta$ in kWh. Relative to full charge the inventory deficits after peak one, after recharge and after peak two are $D$, $D-R$ and $2D-R$. Since $0\le R\le D$, the final deficit is largest. The usable window must therefore satisfy $w E_N\ge 2D-R$.

### Find the kink and the feasibility boundary

Before the gap fills the store, $E_N=(2D-\eta P_c t_g)/w$ and the slope with respect to gap duration is $-\eta P_c/w$. At $t_g=D/(\eta P_c)$ the slope becomes zero. Even on that plateau the store must be restored after peak two. The tail must last at least $(2D-R)/(\eta P_c)$ hours.

## Go deeper

### Construct the minimum swing for a prescribed cyclic schedule

Write the signed internal energy increments as $a_i$ and partial sums as $S_k=\sum_{i=1}^k a_i$ with $S_0=0$. If $S_N=0$ and the schedule respects power limits, shifting every inventory by the same constant preserves feasibility of the rates. Set the starting energy above reserve to $-\min_k S_k$. The required window is $\max_k S_k-\min_k S_k$. This result assumes the charge sequence is already specified with any excess curtailed.

### Measure the penalty for averaging

An interval contains 5 min at 1,400 kW and 10 min at 950 kW. Its mean equals 1,100 kW, so the demand register suggests zero excess. A hard 1,100 kW limit instead requires 300 kW for 5 min, or 25 kWh AC. At 95% discharge efficiency that removes 26.32 kWh before any refill. Use high-resolution readings for the physical constraint.

### Assign a value to process flexibility

Below the refill kink, moving one additional idle hour between peaks saves $0.95(100)/0.80=118.75$ kWh of installed capacity in the reference case. Moving an hour after the kink saves no additional capacity. Compare the avoided incremental installation cost with delayed production and the reduced post-peak recharge time. The marginal value changes abruptly at a physical limit.

## Adjacent batches

A 1,100 kW import ceiling faces two consecutive two-hour periods at 1,250 kW. The remaining twenty hours permit 100 kW charging.

- Peak excess over import limit  $P_{p}=150\,\text{kW}$
- Length of each peak  $t_{p}=2\,\text{h}$
- Recharge gap  $t_{g}=0\,\text{h}$
- Usable off-peak charging power  $P_{c}=100\,\text{kW}$
- One-way efficiency  $\eta=0.95$
- Usable fraction of nameplate  $w=0.8$

### AC energy per peak

Multiply only the excess over the import ceiling by the time spent at that excess.

$$
E_{p}=P_{p}\cdot t_{p}
$$

$$
E_{p}\approx 150\times 2
$$

$$
E_{p}\approx 300\,\text{kWh}
$$

### Inventory per peak

The storage medium must release more energy than reaches the AC meter when efficiency is below one.

$$
D=\frac{E_{p}}{\eta}
$$

$$
D\approx \frac{300}{0.95}
$$

$$
D\approx 315.78947\,\text{kWh}
$$

### Gap refill

A store starting full cannot accept more in the gap than the first peak removed.

$$
R=\min\left(D,P_{c}\cdot t_{g}\cdot \eta\right)
$$

$$
R\approx \min\left(315.78947,100\times 0\times 0.95\right)
$$

$$
R\approx 0\,\text{kWh}
$$

### Maximum inventory draw

The low point occurs at the end of the second peak. The two identical withdrawals share any intervening refill.

$$
U=2\cdot D-R
$$

$$
U\approx 2\times 315.78947-0
$$

$$
U\approx 631.57895\,\text{kWh}
$$

### Nominal energy needed

Reserve and upper cut-off make only the stated fraction of the installed inventory usable.

$$
E_{N}=\frac{U}{w}
$$

$$
E_{N}\approx \frac{631.57895}{0.8}
$$

$$
E_{N}\approx 789.47368\,\text{kWh}
$$

### Full refill time per peak

Divide the internal withdrawal by the rate at which charging replenishes internal energy.

$$
h_{r}=\frac{D}{P_{c}\cdot \eta}
$$

$$
h_{r}\approx \frac{315.78947}{100\times 0.95}
$$

$$
h_{r}\approx 3.3240997\,\text{h}
$$

### Time available after peaks

The two peaks and their gap occupy part of a 24 h day starting with the first peak.

$$
t_{r}=24-2\cdot t_{p}-t_{g}
$$

$$
t_{r}\approx 24-2\times 2-0
$$

$$
t_{r}\approx 20\,\text{h}
$$

### End-of-day refill margin

A negative internal energy margin prevents repetition. Positive margin is a potential surplus of charging opportunity, not additional stored energy.

$$
M=t_{r}\cdot P_{c}\cdot \eta-U
$$

$$
M\approx 20\times 100\times 0.95-631.57895
$$

$$
M\approx 1268.4211\,\text{kWh}
$$

Both peaks require 600 kWh AC in total. The uninterrupted withdrawal is 631.58 kWh, requiring 789.47 kWh nominal. Specify at least 150 kW net discharge as a separate requirement.

## Staggered batches

Move four of the off-peak hours between the identical batches while keeping every hourly demand value in the day.

- Peak excess over import limit  $P_{p}=150\,\text{kW}$
- Length of each peak  $t_{p}=2\,\text{h}$
- Recharge gap  $t_{g}=4\,\text{h}$
- Usable off-peak charging power  $P_{c}=100\,\text{kW}$
- One-way efficiency  $\eta=0.95$
- Usable fraction of nameplate  $w=0.8$

### AC energy per peak

Multiply only the excess over the import ceiling by the time spent at that excess.

$$
E_{p}=P_{p}\cdot t_{p}
$$

$$
E_{p}\approx 150\times 2
$$

$$
E_{p}\approx 300\,\text{kWh}
$$

### Inventory per peak

The storage medium must release more energy than reaches the AC meter when efficiency is below one.

$$
D=\frac{E_{p}}{\eta}
$$

$$
D\approx \frac{300}{0.95}
$$

$$
D\approx 315.78947\,\text{kWh}
$$

### Gap refill

A store starting full cannot accept more in the gap than the first peak removed.

$$
R=\min\left(D,P_{c}\cdot t_{g}\cdot \eta\right)
$$

$$
R\approx \min\left(315.78947,100\times 4\times 0.95\right)
$$

$$
R\approx 315.78947\,\text{kWh}
$$

### Maximum inventory draw

The low point occurs at the end of the second peak. The two identical withdrawals share any intervening refill.

$$
U=2\cdot D-R
$$

$$
U\approx 2\times 315.78947-315.78947
$$

$$
U\approx 315.78947\,\text{kWh}
$$

### Nominal energy needed

Reserve and upper cut-off make only the stated fraction of the installed inventory usable.

$$
E_{N}=\frac{U}{w}
$$

$$
E_{N}\approx \frac{315.78947}{0.8}
$$

$$
E_{N}\approx 394.73684\,\text{kWh}
$$

### Full refill time per peak

Divide the internal withdrawal by the rate at which charging replenishes internal energy.

$$
h_{r}=\frac{D}{P_{c}\cdot \eta}
$$

$$
h_{r}\approx \frac{315.78947}{100\times 0.95}
$$

$$
h_{r}\approx 3.3240997\,\text{h}
$$

### Time available after peaks

The two peaks and their gap occupy part of a 24 h day starting with the first peak.

$$
t_{r}=24-2\cdot t_{p}-t_{g}
$$

$$
t_{r}\approx 24-2\times 2-4
$$

$$
t_{r}\approx 16\,\text{h}
$$

### End-of-day refill margin

A negative internal energy margin prevents repetition. Positive margin is a potential surplus of charging opportunity, not additional stored energy.

$$
M=t_{r}\cdot P_{c}\cdot \eta-U
$$

$$
M\approx 16\times 100\times 0.95-315.78947
$$

$$
M\approx 1204.2105\,\text{kWh}
$$

At 100 kW the store needs 3.324 h for one refill. The four-hour gap resets the inventory, halving the nominal requirement to 394.74 kWh. The converter must still supply 150 kW.

## Lab

Integrate excess demand in chronological order. Rearrange the same loads, then compare a single long peak with two peaks separated by recharge.

The example store has 800 kWh of nameplate capacity. Check both its size and whether the remaining night can restore inventory.

Power requirement, cumulative energy curve and a reason to reject a load-duration curve for sizing.

## Plant Reality

### Why the second batch trips the import limit

A dryer and a sterilizer each push import 150 kW above the limit for two hours. A four-hour gap appears to separate the peaks, yet the second batch trips the demand alarm. An operator points to a low overnight average. The useful question is how much charge crossed the meter before the second start.

### Physical mechanism

A charging opportunity exists only while both the feeder and the converter have spare capacity. A compressor starting during the gap can take that capacity away. Each delivered kilowatt-hour costs more than one kilowatt-hour of inventory, and each purchased kilowatt-hour restores less than one. Apply the two efficiencies on opposite sides of the store.

### How much of the gap can be lost?

#### 1. Withdraw inventory for one batch

$$E_1=P t/\eta_d$$

$$150(2)/0.95$$

$$E_1=315.79\ \mathrm{kWh}$$

#### 2. Find the minimum gap at 100 kW

$$t_{\min}=E_1/(\eta_c P_c)$$

$$315.79/95$$

$$t_{\min}=3.32\ \mathrm{h}$$

#### 3. Test a gap cut to two hours

$$E_{\rm draw}=2E_1-\eta_c P_c t_g$$

$$631.58-190$$

$$E_{\rm draw}=441.58\ \mathrm{kWh}$$

### What to measure

Align the batch log, net import and converter AC power on one clock. Integrate actual charging in the gap. A 400 kWh unit with an 80% usable window permits 320 kWh of swing. It can just cover a single pulse and fails the shortened-gap case by about 122 kWh of inventory.

### Operating decision

Before buying capacity, test a delayed second start against the production schedule. Recheck the overnight reset and the shortest relevant demand interval. A time shift that moves the violation into the next shift has no operating value.

## Check your reasoning

### Does the line exceed a 1,100 kW interval ceiling?

The historian gives 312.5 kWh in fifteen minutes.

Divide 312.5 by 0.25 h to obtain 1,250 kW. Subtract the ceiling to find a 150 kW interval excess. The required delivered energy is 37.5 kWh. Obtain faster measurements before setting an instantaneous power rating.

### Does the gap reset a store with 95% one-way efficiency?

Two batches each require 300 kWh AC. Charging is available at 100 kW for three hours between them.

The first batch removes 315.79 kWh. Charging restores 285 kWh, leaving 30.79 kWh outstanding. Peak two therefore takes the draw to 346.58 kWh. With an 80% accessible window the minimum is approximately 433.224 kWh. Round up to 434 kWh in whole units.

### Will doubling the tank or battery solve the imbalance?

A store must discharge 600 kWh every day and has only six hours of 100 kW charging.

The charger can take 600 kWh AC. Two 95% conversions return at most 541.5 kWh AC. The recurring gap is 58.5 kWh per day. Restore at least 600/0.9025 = 664.82 kWh of daily AC charging opportunity or change the duty.

### Can the shorter peaks still overrun the installed store?

Start from case A. Set Peak excess over import limit = 210 kW, Length of each peak = 1.5 h. The example store has 800 kWh of nameplate capacity. Check both its size and whether the remaining night can restore inventory.

### AC energy per peak

Multiply only the excess over the import ceiling by the time spent at that excess.

$$
E_{p}=P_{p}\cdot t_{p}
$$

$$
E_{p}\approx 210\times 1.5
$$

$$
E_{p}\approx 315\,\text{kWh}
$$

### Inventory per peak

The storage medium must release more energy than reaches the AC meter when efficiency is below one.

$$
D=\frac{E_{p}}{\eta}
$$

$$
D\approx \frac{315}{0.95}
$$

$$
D\approx 331.57895\,\text{kWh}
$$

### Gap refill

A store starting full cannot accept more in the gap than the first peak removed.

$$
R=\min\left(D,P_{c}\cdot t_{g}\cdot \eta\right)
$$

$$
R\approx \min\left(331.57895,100\times 0\times 0.95\right)
$$

$$
R\approx 0\,\text{kWh}
$$

### Maximum inventory draw

The low point occurs at the end of the second peak. The two identical withdrawals share any intervening refill.

$$
U=2\cdot D-R
$$

$$
U\approx 2\times 331.57895-0
$$

$$
U\approx 663.15789\,\text{kWh}
$$

### Nominal energy needed

Reserve and upper cut-off make only the stated fraction of the installed inventory usable.

$$
E_{N}=\frac{U}{w}
$$

$$
E_{N}\approx \frac{663.15789}{0.8}
$$

$$
E_{N}\approx 828.94737\,\text{kWh}
$$

### Time available after peaks

The two peaks and their gap occupy part of a 24 h day starting with the first peak.

$$
t_{r}=24-2\cdot t_{p}-t_{g}
$$

$$
t_{r}\approx 24-2\times 1.5-0
$$

$$
t_{r}\approx 21\,\text{h}
$$

### End-of-day refill margin

A negative internal energy margin prevents repetition. Positive margin is a potential surplus of charging opportunity, not additional stored energy.

$$
M=t_{r}\cdot P_{c}\cdot \eta-U
$$

$$
M\approx 21\times 100\times 0.95-663.15789
$$

$$
M\approx 1331.8421\,\text{kWh}
$$

Nominal energy needed = 828.947 kWh. End-of-day refill margin = 1331.84 kWh. The selected test fails. The 1.5 h peaks are shorter, but each requires 315 kWh. Recharge later cannot reduce the maximum draw during the adjacent pair.

### What does the intervening refill buy at a lower peak rate?

Start from case B. Set Peak excess over import limit = 130 kW, Length of each peak = 2.5 h. The example store has 800 kWh of nameplate capacity. Check both its size and whether the remaining night can restore inventory.

### AC energy per peak

Multiply only the excess over the import ceiling by the time spent at that excess.

$$
E_{p}=P_{p}\cdot t_{p}
$$

$$
E_{p}\approx 130\times 2.5
$$

$$
E_{p}\approx 325\,\text{kWh}
$$

### Inventory per peak

The storage medium must release more energy than reaches the AC meter when efficiency is below one.

$$
D=\frac{E_{p}}{\eta}
$$

$$
D\approx \frac{325}{0.95}
$$

$$
D\approx 342.10526\,\text{kWh}
$$

### Gap refill

A store starting full cannot accept more in the gap than the first peak removed.

$$
R=\min\left(D,P_{c}\cdot t_{g}\cdot \eta\right)
$$

$$
R\approx \min\left(342.10526,100\times 4\times 0.95\right)
$$

$$
R\approx 342.10526\,\text{kWh}
$$

### Maximum inventory draw

The low point occurs at the end of the second peak. The two identical withdrawals share any intervening refill.

$$
U=2\cdot D-R
$$

$$
U\approx 2\times 342.10526-342.10526
$$

$$
U\approx 342.10526\,\text{kWh}
$$

### Nominal energy needed

Reserve and upper cut-off make only the stated fraction of the installed inventory usable.

$$
E_{N}=\frac{U}{w}
$$

$$
E_{N}\approx \frac{342.10526}{0.8}
$$

$$
E_{N}\approx 427.63158\,\text{kWh}
$$

### Time available after peaks

The two peaks and their gap occupy part of a 24 h day starting with the first peak.

$$
t_{r}=24-2\cdot t_{p}-t_{g}
$$

$$
t_{r}\approx 24-2\times 2.5-4
$$

$$
t_{r}\approx 15\,\text{h}
$$

### End-of-day refill margin

A negative internal energy margin prevents repetition. Positive margin is a potential surplus of charging opportunity, not additional stored energy.

$$
M=t_{r}\cdot P_{c}\cdot \eta-U
$$

$$
M\approx 15\times 100\times 0.95-342.10526
$$

$$
M\approx 1082.8947\,\text{kWh}
$$

Nominal energy needed = 427.632 kWh. End-of-day refill margin = 1082.89 kWh. The selected test passes. The lull can replace the entire first withdrawal. Check that the inverter can still provide 130 kW at the meter.

**Pitfall** · Sizing the inverter from average daily power

A station handling 600 kWh in 24 h averages 25 kW. It can still require a 150 kW discharge interface.

**Pitfall** · Crediting every hour below the ceiling

Check charging acceptance and current inventory. At the upper bound an unused hour creates no stored credit.

## Practice 1

1.1 · Use case A with Peak excess over import limit set to 50 kW. Keep the other inputs fixed. Find Nominal energy needed (kWh).

1.2 · Use case A with Peak excess over import limit set to 105 kW. Keep the other inputs fixed. Find Nominal energy needed (kWh).

1.3 · Use case A with Peak excess over import limit set to 155 kW. Keep the other inputs fixed. Find Nominal energy needed (kWh).

1.4 · Use case A with Peak excess over import limit set to 200 kW. Keep the other inputs fixed. Find Nominal energy needed (kWh).

1.5 · Use case A with Peak excess over import limit set to 250 kW. Keep the other inputs fixed. Find Nominal energy needed (kWh).

## Practice 2

2.1 · Use case B with Length of each peak set to 0.5 h. Keep the other inputs fixed. Find Inventory per peak (kWh).

2.2 · Use case B with Length of each peak set to 1 h. Keep the other inputs fixed. Find Inventory per peak (kWh).

2.3 · Use case B with Length of each peak set to 1.5 h. Keep the other inputs fixed. Find Inventory per peak (kWh).

2.4 · Use case B with Length of each peak set to 2.5 h. Keep the other inputs fixed. Find Inventory per peak (kWh).

2.5 · Use case B with Length of each peak set to 3 h. Keep the other inputs fixed. Find Inventory per peak (kWh).

## Knowledge check

1. Which quantity survives sorting a uniform-interval demand trace?

- A. Time between charging windows
- B. Required initial inventory
- C. Time of the second peak
- D. Total energy above a fixed ceiling

2. What does increasing the usable fraction at fixed service change directly?

- A. Nominal capacity needed
- B. The utility ceiling
- C. The charge power available
- D. The AC load spike

3. What limits the value of a longer gap once a full refill occurs?

- A. The remaining single-peak withdrawal
- B. A change in discharge efficiency
- C. Automatic reduction of peak power
- D. Increasing daily consumption

4. A negative terminal refill margin identifies which problem?

- A. Excess available charging time
- B. A guaranteed inverter overload
- C. An unsustainable starting assumption
- D. A measurement of transformer loss

5. Given AC energy per peak = 512.5 kWh, One-way efficiency = 0.8, find Inventory per peak.

- A. 369.865 kWh
- B. 410 kWh
- C. 640.625 kWh
- D. 512.5 kWh

6. Given Maximum inventory draw = 322.6744186 kWh, Usable fraction of nameplate = 0.8, find Nominal energy needed.

- A. 322.6744 kWh
- B. 258.1395 kWh
- C. 232.8702 kWh
- D. 403.343 kWh

7. Given Length of each peak = 2.25 h, Recharge gap = 8 h, find Time available after peaks.

- A. 20.5 h
- B. 11.5 h
- C. 15.11111 h
- D. 27.5 h

8. Given Time available after peaks = 19 h, Usable off-peak charging power = 230 kW, One-way efficiency = 0.91, Maximum inventory draw = 219.78021978 kWh, find End-of-day refill margin.

- A. -219.705 kWh
- B. 3756.92 kWh
- C. 4196.48 kWh
- D. 4582.418 kWh

## Research extension

Compare the same month of meter records at 1, 15 and 60 minute resolution. Preserve total kWh, solve the chronological sizing problem for each record and replay each rating at one minute. Report missed intervals and maximum import error against the original ceiling.

## References

- [PyPSA documentation · Storage energy balances and cyclic states](https://docs.pypsa.org/latest/user-guide/optimization/storage/)
- [System Advisor Model · Behind-the-meter battery dispatch](https://samrepo.nlr.gov/help/battery_storage_btm.html)

# EST02 · State of charge and usable capacity

## Can a store finish the week where it started?

- Write separate AC and internal energy ledgers for a storage cycle.
- Calculate the first power or inventory constraint encountered during discharge.
- Distinguish unused charge opportunity, conversion loss and unserved load.
- Find a charging duration and initial state consistent with periodic operation.

## Give every state a timestamp

The terminal meter measures energy crossing a boundary. A state-of-charge estimate describes the energy remaining inside a store. Combining them in one column without a conversion factor creates an apparent gain or loss. Start an interval with a recorded energy, apply the transfer law and label the resulting state with the end timestamp. The last state becomes the next initial condition.

For this teaching model the original 1,000 kWh capacity is the denominator of the indicated state of charge. The controller protects a lower reserve and stops charging at 900 kWh. With a 100 kWh reserve, the operating window is 800 kWh even though a fully permitted display reads 90%.

![EST02 · State of charge and usable capacity](EST02_equipment.svg)

Standby loss acts on inventory. Keep a physical lower reserve separate from the initial charge. The 200 kW demand is measured after the converter. Losses increase the withdrawal. Shortening the window can leave an inventory debt even if the load was fully supplied.

## Allocate losses to the correct operating mode

A holding loss proportional to current inventory gives exponential decay. A fixed heater, controller or circulation load instead removes nearly constant power while running. If that load is grid-fed it affects site import. If it is supplied internally it affects stored energy. Identify the supply path before fitting a standing-loss coefficient.

The model applies proportional loss during six idle hours, then uses effective efficiencies in the active blocks. A separate active loss term would double count energy if those efficiencies already include it. Verify this by comparing a no-load hold test with a matched charge and discharge test.

![EST02 · State of charge and usable capacity](EST02_detail.svg)

Compare final inventory with the starting state before promising the next cycle.

## Distinguish a rate limit from exhaustion

A 400 kW request meets a 300 kW inverter ceiling immediately even with a full battery. A 200 kW request can pass that first test and still fail near the end of a long event. Divide deliverable energy above the reserve by the permitted constant discharge rate to locate the moment the state reaches the lower bound.

If the event runs longer than that time, the response changes from full allowed power to zero. Its energy averaged over a coarse reporting interval may look like continuous reduced service. Evaluate whether the process requires constant power, total energy or uninterrupted support. A compressor trip cannot generally be compensated by delivering extra energy later.

![EST02 · State of charge and usable capacity](EST02_study.svg)

Vary Discharge request with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. Both markers coincide at zero unmet energy for the specified 200 kW request. As requested power rises, closing inventory debt levels off when the store reaches its reserve. Beyond that point both cases miss the same load.

## Count only the charge that enters

Once discharge ends, the charger sees an opportunity at the AC bus, a converter ceiling and available space. The smallest permitted AC energy controls acceptance. At 90% efficiency, accepting 100 kWh AC raises internal energy by 90 kWh. Ten kWh is lost in conversion. AC energy that the charger never accepts does not enter the loss account.

As the upper state approaches, tapering can reduce charge acceptance further. A constant-power estimate gives a lower bound on the restoration time if the measured charge curve falls below that limit. Break the charge into segments and integrate the measured acceptance curve when a narrow turnaround governs the decision.

![Where does the offered charge go?](EST02_principle.svg)

**Figure 4 · Where does the offered charge go?** Both cases leave 274.76 kWh in the store after discharge. The charger accepts all offered energy here. The internal gain is only 90% of that input. At a higher starting state, the 900 kWh ceiling can curtail charging.

## Turn the last state into evidence

Starting every production shift at the same charge silently adds energy unless a preceding recharge period restores that state. A positive inventory debt measures the missing internal energy. A negative debt indicates excess charging in the greedy schedule. To impose exact repetition, shorten charging and retain unused opportunity in a separate record.

Replay seven consecutive days without overwriting the opening state. Check both the unmet load and the final inventory. An apparently healthy closing inventory can also conceal a refused discharge request. Compare actual delivery against the requested service in each interval. An energy ledger that closes arithmetically is necessary but cannot prove that the plant received the specified service.

![A shift can pass while the cycle fails](EST02_decision.svg)

**Figure 5 · A shift can pass while the cycle fails.** The first discharge supplies 400 kWh in both cases. Compare the last inventory with the 700 kWh opening state. In B, starting the next shift at 700 kWh would create 101.24 kWh of fictitious energy.

![Operating map · Inventory debt](EST02_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Discharge request and vertically for Service interval. Require all scheduled service, no loss of reserve and no decline in closing inventory. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

One repeated sequence comprises six hours idle, one discharge and one refill. Capacity is 1,000 kWh. The upper bound is 900 kWh. Standing loss applies only in standby. Positive debt or missed service rejects a schedule. Negative debt requires shortening charge to enforce exact periodicity. Case A spans 13 hours and B spans 11. Neither block represents an entire day. For a weekly replay, concatenate time-stamped intervals to 168 hours and carry forward actual closing energy. Include intervening idle hours.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P_{d}$ | Discharge request | kW | request |
| $t_{d}$ | Service interval | h | duration |
| $E_{0}$ | Starting inventory | kWh | start |
| $E_{r}$ | Protected inventory | kWh | reserve |
| $\lambda$ | Standby loss coefficient | 1/h | loss |
| $P_{c}$ | Available recharge power | kW | charge |
| $t_{c}$ | Recharge interval | h | time |
| $E_{s}$ | Inventory after standby | kWh | retained |
| $E_{q}$ | Requested AC energy | kWh | offered |
| $E_{a}$ | Dispatchable AC energy | kWh | available |
| $E_{d}$ | AC energy supplied | kWh | served |
| $E_{m}$ | Unserved demand | kWh | miss |
| $E_{l}$ | Inventory after service | kWh | low |
| $E_{c}$ | AC charging accepted | kWh | taken |
| $E_{u}$ | Unused AC opportunity | kWh | unused |
| $E_{f}$ | Final inventory | kWh | finish |
| $D$ | Inventory debt | kWh | debt |
| $t_{*}$ | Time to restore start | h | required |

All terms added to inventory must be on the internal kWh basis. Power outside the converter changes the balance only after multiplying by time and the relevant efficiency factor.

$$
E_{s}=E_{0}\cdot \exp\left((-6)\cdot \lambda\right)
$$

Standby lasts six hours with exponential decay. The active-interval efficiency model includes all losses during transfer.

$$
E_{q}=P_{d}\cdot t_{d}
$$

Assume a level request throughout the interval, measured at the AC load.

$$
E_{a}=\max\left(0,E_{s}-E_{r}\right)\cdot 0.95
$$

Protect the floor before applying the 95% discharge efficiency. If standby takes the store below reserve, flag the breach and dispatch zero. Never credit an automatic refill to the reserve level.

$$
E_{d}=\min\left(\min\left(P_{d},300\right)\cdot t_{d},E_{a}\right)
$$

The inverter can supply at most 300 kW. Supply the clipped request until the floor is reached.

$$
E_{m}=E_{q}-E_{d}
$$

A site may meet the final-state test despite missing load earlier. Keep this shortfall visible.

$$
E_{l}=E_{s}-\frac{E_{d}}{0.95}
$$

Convert delivered AC energy back to energy removed from the store.

$$
E_{c}=\min\left(\min\left(P_{c},180\right)\cdot t_{c},\frac{900-E_{l}}{0.9}\right)
$$

Limit charging to 180 kW and room below a 900 kWh ceiling. Only 90% of AC input reaches the inventory.

$$
E_{u}=P_{c}\cdot t_{c}-E_{c}
$$

Separate unused charging opportunity from conversion losses. The controller takes all available energy up to its limits.

$$
E_{f}=E_{l}+E_{c}\cdot 0.9
$$

Close the interval ledger at the internal energy boundary of the 1,000 kWh store.

$$
D=E_{0}-E_{f}
$$

A positive debt means the initial condition cannot be restored. A surplus allows the charger to be scheduled down.

$$
t_{*}=\frac{E_{0}-E_{l}}{0.9\cdot \min\left(P_{c},180\right)}
$$

Restoration uses the smaller of available charging power and the charger rating.

## Derivation

### Integrate the standby balance

For idle time $u$ in hours and inventory $E$ in kWh, $dE/du=-\lambda E$. Separating variables gives $\ln(E_s/E_0)=-6\lambda$ for a six-hour hold. Thus $E_s=E_0\exp(-6\lambda)$. At the limiting case of zero standing loss the initial inventory is unchanged.

### Impose power and inventory bounds in AC units

Let $p=\min(P_d,300)$ in kW. The candidate delivery is $pt_d$, while usable internal energy is $\max(0,E_s-E_r)$. Multiplication by 0.95 puts that second bound on the same AC basis. Deliver the smaller quantity, deduct $E_d/0.95$ from inventory and report $E_q-E_d$ separately.

### Solve the terminal condition

To return from $E_l$ to $E_0$, the charger must accept $(E_0-E_l)/0.90$ kWh AC. With $p_c=\min(P_c,180)$ the required time is $(E_0-E_l)/(0.90p_c)$. Because $E_0$ lies below or at the ceiling, this target will fit. The available time must be at least this large and discharge must also be fully served.

## Go deeper

### Determine the feasible opening interval

Take $a=\exp(-6\lambda)$ and full internal demand $d=P_d t_d/0.95$. Serving without violation requires $P_d\le300$ and $E_0\ge(E_r+d)/a$. With maximum recharge $b=0.9p_ct_c$, restoration requires $(1-a)E_0\le b-d$. For $a<1$, intersect these bounds with the allowed 400–900 kWh starting range. For $a=1$ test $b\ge d$ directly. A negative upper bound means the proposed cycle cannot repeat at any opening state.

### Separate proportional leakage from constant draw

If an internal auxiliary draws $p_a$ kW continuously during standby, the balance becomes $dE/du=-\lambda E-p_a$. For nonzero leakage the exact solution is $E(u)=(E_0+p_a/\lambda)\exp(-\lambda u)-p_a/\lambda$. As leakage tends to zero, the expression tends to $E_0-p_a u$. Stop at the reserve and report any unsupported auxiliary service. A one-parameter exponential fit would misrepresent this behaviour at low charge.

### Detect an infeasible limit cycle

Without saturation and with a fixed recharge, the repeated state follows $E_{j+1}=a E_j+b-d$. If $a<1$ the mathematical fixed point is $(b-d)/(1-a)$. In the short-turnaround case $b=324$ kWh and $d=421.05$ kWh. The negative fixed point is physically unreachable. The actual cycle will hit its floor and shed load, after which the unsaturated equation no longer applies.

## Surplus refill

A 1 MWh unit starts at 70% charge. After six hours idle it must supply 200 kW for two hours, then has five hours at 120 kW to recharge.

- Discharge request  $P_{d}=200\,\text{kW}$
- Service interval  $t_{d}=2\,\text{h}$
- Starting inventory  $E_{0}=700\,\text{kWh}$
- Protected inventory  $E_{r}=100\,\text{kWh}$
- Standby loss coefficient  $\lambda=0.001\,\text{1/h}$
- Available recharge power  $P_{c}=120\,\text{kW}$
- Recharge interval  $t_{c}=5\,\text{h}$

### Inventory after standby

Standby lasts six hours with exponential decay. The active-interval efficiency model includes all losses during transfer.

$$
E_{s}=E_{0}\cdot \exp\left((-6)\cdot \lambda\right)
$$

$$
E_{s}\approx 700\times \exp\left((-6)\times 0.001\right)
$$

$$
E_{s}\approx 695.81257\,\text{kWh}
$$

### Requested AC energy

Assume a level request throughout the interval, measured at the AC load.

$$
E_{q}=P_{d}\cdot t_{d}
$$

$$
E_{q}\approx 200\times 2
$$

$$
E_{q}\approx 400\,\text{kWh}
$$

### Dispatchable AC energy

Protect the floor before applying the 95% discharge efficiency. If standby takes the store below reserve, flag the breach and dispatch zero. Never credit an automatic refill to the reserve level.

$$
E_{a}=\max\left(0,E_{s}-E_{r}\right)\cdot 0.95
$$

$$
E_{a}\approx \max\left(0,695.81257-100\right)\times 0.95
$$

$$
E_{a}\approx 566.02195\,\text{kWh}
$$

### AC energy supplied

The inverter can supply at most 300 kW. Supply the clipped request until the floor is reached.

$$
E_{d}=\min\left(\min\left(P_{d},300\right)\cdot t_{d},E_{a}\right)
$$

$$
E_{d}\approx \min\left(\min\left(200,300\right)\times 2,566.02195\right)
$$

$$
E_{d}\approx 400\,\text{kWh}
$$

### Unserved demand

A site may meet the final-state test despite missing load earlier. Keep this shortfall visible.

$$
E_{m}=E_{q}-E_{d}
$$

$$
E_{m}\approx 400-400
$$

$$
E_{m}\approx 0\,\text{kWh}
$$

### Inventory after service

Convert delivered AC energy back to energy removed from the store.

$$
E_{l}=E_{s}-\frac{E_{d}}{0.95}
$$

$$
E_{l}\approx 695.81257-\frac{400}{0.95}
$$

$$
E_{l}\approx 274.75994\,\text{kWh}
$$

### AC charging accepted

Limit charging to 180 kW and room below a 900 kWh ceiling. Only 90% of AC input reaches the inventory.

$$
E_{c}=\min\left(\min\left(P_{c},180\right)\cdot t_{c},\frac{900-E_{l}}{0.9}\right)
$$

$$
E_{c}\approx \min\left(\min\left(120,180\right)\times 5,\frac{900-274.75994}{0.9}\right)
$$

$$
E_{c}\approx 600\,\text{kWh}
$$

### Unused AC opportunity

Separate unused charging opportunity from conversion losses. The controller takes all available energy up to its limits.

$$
E_{u}=P_{c}\cdot t_{c}-E_{c}
$$

$$
E_{u}\approx 120\times 5-600
$$

$$
E_{u}\approx 0\,\text{kWh}
$$

### Final inventory

Close the interval ledger at the internal energy boundary of the 1,000 kWh store.

$$
E_{f}=E_{l}+E_{c}\cdot 0.9
$$

$$
E_{f}\approx 274.75994+600\times 0.9
$$

$$
E_{f}\approx 814.75994\,\text{kWh}
$$

### Inventory debt

A positive debt means the initial condition cannot be restored. A surplus allows the charger to be scheduled down.

$$
D=E_{0}-E_{f}
$$

$$
D\approx 700-814.75994
$$

$$
D\approx -114.75994\,\text{kWh}
$$

### Time to restore start

Restoration uses the smaller of available charging power and the charger rating.

$$
t_{*}=\frac{E_{0}-E_{l}}{0.9\cdot \min\left(P_{c},180\right)}
$$

$$
t_{*}\approx \frac{700-274.75994}{0.9\times \min\left(120,180\right)}
$$

$$
t_{*}\approx 3.9374079\,\text{h}
$$

It supplies 400 kWh AC and ends near 814.76 kWh. Restoring exactly 700 kWh requires about 3.94 h of charging. Stop charging then if the block is to repeat from the same state.

## Short turnaround

Use the same inverter, service and starting inventory, but production restarts after three hours of charging.

- Discharge request  $P_{d}=200\,\text{kW}$
- Service interval  $t_{d}=2\,\text{h}$
- Starting inventory  $E_{0}=700\,\text{kWh}$
- Protected inventory  $E_{r}=100\,\text{kWh}$
- Standby loss coefficient  $\lambda=0.001\,\text{1/h}$
- Available recharge power  $P_{c}=120\,\text{kW}$
- Recharge interval  $t_{c}=3\,\text{h}$

### Inventory after standby

Standby lasts six hours with exponential decay. The active-interval efficiency model includes all losses during transfer.

$$
E_{s}=E_{0}\cdot \exp\left((-6)\cdot \lambda\right)
$$

$$
E_{s}\approx 700\times \exp\left((-6)\times 0.001\right)
$$

$$
E_{s}\approx 695.81257\,\text{kWh}
$$

### Requested AC energy

Assume a level request throughout the interval, measured at the AC load.

$$
E_{q}=P_{d}\cdot t_{d}
$$

$$
E_{q}\approx 200\times 2
$$

$$
E_{q}\approx 400\,\text{kWh}
$$

### Dispatchable AC energy

Protect the floor before applying the 95% discharge efficiency. If standby takes the store below reserve, flag the breach and dispatch zero. Never credit an automatic refill to the reserve level.

$$
E_{a}=\max\left(0,E_{s}-E_{r}\right)\cdot 0.95
$$

$$
E_{a}\approx \max\left(0,695.81257-100\right)\times 0.95
$$

$$
E_{a}\approx 566.02195\,\text{kWh}
$$

### AC energy supplied

The inverter can supply at most 300 kW. Supply the clipped request until the floor is reached.

$$
E_{d}=\min\left(\min\left(P_{d},300\right)\cdot t_{d},E_{a}\right)
$$

$$
E_{d}\approx \min\left(\min\left(200,300\right)\times 2,566.02195\right)
$$

$$
E_{d}\approx 400\,\text{kWh}
$$

### Unserved demand

A site may meet the final-state test despite missing load earlier. Keep this shortfall visible.

$$
E_{m}=E_{q}-E_{d}
$$

$$
E_{m}\approx 400-400
$$

$$
E_{m}\approx 0\,\text{kWh}
$$

### Inventory after service

Convert delivered AC energy back to energy removed from the store.

$$
E_{l}=E_{s}-\frac{E_{d}}{0.95}
$$

$$
E_{l}\approx 695.81257-\frac{400}{0.95}
$$

$$
E_{l}\approx 274.75994\,\text{kWh}
$$

### AC charging accepted

Limit charging to 180 kW and room below a 900 kWh ceiling. Only 90% of AC input reaches the inventory.

$$
E_{c}=\min\left(\min\left(P_{c},180\right)\cdot t_{c},\frac{900-E_{l}}{0.9}\right)
$$

$$
E_{c}\approx \min\left(\min\left(120,180\right)\times 3,\frac{900-274.75994}{0.9}\right)
$$

$$
E_{c}\approx 360\,\text{kWh}
$$

### Unused AC opportunity

Separate unused charging opportunity from conversion losses. The controller takes all available energy up to its limits.

$$
E_{u}=P_{c}\cdot t_{c}-E_{c}
$$

$$
E_{u}\approx 120\times 3-360
$$

$$
E_{u}\approx 0\,\text{kWh}
$$

### Final inventory

Close the interval ledger at the internal energy boundary of the 1,000 kWh store.

$$
E_{f}=E_{l}+E_{c}\cdot 0.9
$$

$$
E_{f}\approx 274.75994+360\times 0.9
$$

$$
E_{f}\approx 598.75994\,\text{kWh}
$$

### Inventory debt

A positive debt means the initial condition cannot be restored. A surplus allows the charger to be scheduled down.

$$
D=E_{0}-E_{f}
$$

$$
D\approx 700-598.75994
$$

$$
D\approx 101.24006\,\text{kWh}
$$

### Time to restore start

Restoration uses the smaller of available charging power and the charger rating.

$$
t_{*}=\frac{E_{0}-E_{l}}{0.9\cdot \min\left(P_{c},180\right)}
$$

$$
t_{*}\approx \frac{700-274.75994}{0.9\times \min\left(120,180\right)}
$$

$$
t_{*}\approx 3.9374079\,\text{h}
$$

The store still serves 400 kWh yet ends near 598.76 kWh, a debt of 101.24 kWh. The next block would start with less inventory. Reject this schedule even though no load was missed in the first cycle.

## Lab

Derive the interval inventory balance with separate charge and discharge efficiencies. Apply standing loss, reserve and power limits. Record curtailed and unmet energy.

Require all scheduled service, no loss of reserve and no decline in closing inventory.

An auditable interval ledger, earliest violation and feasible initial-state range.

## Plant Reality

### The hidden debt at shift handover

A battery delivers every requested kilowatt-hour at the afternoon peak. At handover the display reads “available”, but the next shift starts from a lower state of charge. Separate three effects in the historian. Standby consumes inventory, discharge consumes more inventory than the AC meter records, and charging restores only part of the incoming energy.

### Physical mechanism

Use one inventory boundary throughout. Here the 100 kWh reserve belongs inside the reported inventory. It constrains the lowest allowed state. Subtracting it as a physical loss at each shift would invent a drain that never passed through a meter.

### Reconcile a shift starting at 700 kWh

#### 1. Allow six hours of standby at 0.001 per hour

$$E_s=E_0 e^{-kt}$$

$$700e^{-0.006}$$

$$E_s=695.81\ \mathrm{kWh}$$

#### 2. Deliver 400 kWh at the AC bus

$$E_{\rm low}=E_s-E_{\rm AC}/\eta_d$$

$$695.81-400/0.95$$

$$E_{\rm low}=274.76\ \mathrm{kWh}$$

#### 3. Restore inventory for three hours

$$E_f=E_{\rm low}+\eta_c P_c t_c$$

$$274.76+0.90(120)(3)$$

$$E_f=598.76\ \mathrm{kWh}$$

### What to measure

Compare a common start and finish timestamp with the battery management system’s energy estimate. If the discrepancy grows at idle, check whether enclosure cooling lies inside the meter boundary. A step coincident with a recalibration suggests a change in the estimate. Metered outflow should accompany a genuine discharge.

### Operating decision

The first event clears reserve by 174.76 kWh, but the shift leaves a debt of 101.24 kWh. At 108 kW of stored charging power the schedule needs about 56 more minutes, assuming constant acceptance. Verify taper near the upper limit before promising a daily repeat.

## Check your reasoning

### Is there a 25 kWh tracking error?

An operator reports 250 kWh accepted at the bus and a 225 kWh rise in inventory.

Divide the rise by the accepted energy to obtain 90%. The loss expected at that efficiency is 250 × 0.10 = 25 kWh. No residual remains on this boundary. Confirm that auxiliary loads were included consistently before adjusting the meter.

### When does the operator first lose service?

An idle test ends at 500 kWh. The protected floor is 100 kWh and the event needs 250 kW for two hours.

Available internal energy is 400 kWh, delivering 380 kWh AC. The 300 kW inverter can meet the rate. At 250 kW the floor arrives at 1.52 h. The remaining 0.48 h represents 120 kWh of missed service.

### Where does the unused opportunity go?

A meter shows a 200 kW opportunity for one hour. The store begins charging at 850 kWh.

The 900 kWh ceiling leaves room for 50 kWh. Accept 50/0.9 = 55.56 kWh AC. The 180 kW charger fills in 0.309 h. Of the 200 kWh opportunity, 144.44 kWh is unused and only 5.56 kWh is conversion loss.

### Can a closing surplus coexist with a missed dispatch?

Start from case A. Set Discharge request = 340 kW, Service interval = 1.5 h. Require all scheduled service, no loss of reserve and no decline in closing inventory.

### Inventory after standby

Standby lasts six hours with exponential decay. The active-interval efficiency model includes all losses during transfer.

$$
E_{s}=E_{0}\cdot \exp\left((-6)\cdot \lambda\right)
$$

$$
E_{s}\approx 700\times \exp\left((-6)\times 0.001\right)
$$

$$
E_{s}\approx 695.81257\,\text{kWh}
$$

### Requested AC energy

Assume a level request throughout the interval, measured at the AC load.

$$
E_{q}=P_{d}\cdot t_{d}
$$

$$
E_{q}\approx 340\times 1.5
$$

$$
E_{q}\approx 510\,\text{kWh}
$$

### Dispatchable AC energy

Protect the floor before applying the 95% discharge efficiency. If standby takes the store below reserve, flag the breach and dispatch zero. Never credit an automatic refill to the reserve level.

$$
E_{a}=\max\left(0,E_{s}-E_{r}\right)\cdot 0.95
$$

$$
E_{a}\approx \max\left(0,695.81257-100\right)\times 0.95
$$

$$
E_{a}\approx 566.02195\,\text{kWh}
$$

### AC energy supplied

The inverter can supply at most 300 kW. Supply the clipped request until the floor is reached.

$$
E_{d}=\min\left(\min\left(P_{d},300\right)\cdot t_{d},E_{a}\right)
$$

$$
E_{d}\approx \min\left(\min\left(340,300\right)\times 1.5,566.02195\right)
$$

$$
E_{d}\approx 450\,\text{kWh}
$$

### Unserved demand

A site may meet the final-state test despite missing load earlier. Keep this shortfall visible.

$$
E_{m}=E_{q}-E_{d}
$$

$$
E_{m}\approx 510-450
$$

$$
E_{m}\approx 60\,\text{kWh}
$$

### Inventory after service

Convert delivered AC energy back to energy removed from the store.

$$
E_{l}=E_{s}-\frac{E_{d}}{0.95}
$$

$$
E_{l}\approx 695.81257-\frac{450}{0.95}
$$

$$
E_{l}\approx 222.12836\,\text{kWh}
$$

### AC charging accepted

Limit charging to 180 kW and room below a 900 kWh ceiling. Only 90% of AC input reaches the inventory.

$$
E_{c}=\min\left(\min\left(P_{c},180\right)\cdot t_{c},\frac{900-E_{l}}{0.9}\right)
$$

$$
E_{c}\approx \min\left(\min\left(120,180\right)\times 5,\frac{900-222.12836}{0.9}\right)
$$

$$
E_{c}\approx 600\,\text{kWh}
$$

### Final inventory

Close the interval ledger at the internal energy boundary of the 1,000 kWh store.

$$
E_{f}=E_{l}+E_{c}\cdot 0.9
$$

$$
E_{f}\approx 222.12836+600\times 0.9
$$

$$
E_{f}\approx 762.12836\,\text{kWh}
$$

### Inventory debt

A positive debt means the initial condition cannot be restored. A surplus allows the charger to be scheduled down.

$$
D=E_{0}-E_{f}
$$

$$
D\approx 700-762.12836
$$

$$
D\approx -62.128364\,\text{kWh}
$$

Unserved demand = 60 kWh. Inventory debt = -62.1284 kWh. The selected test fails. The 300 kW cap leaves 40 kW unsupplied for 1.5 hours. Spare charging time cannot repair that loss of service.

### Can the charger replace what the load actually used?

Start from case B. Set Discharge request = 150 kW, Service interval = 2.5 h. Require all scheduled service, no loss of reserve and no decline in closing inventory.

### Inventory after standby

Standby lasts six hours with exponential decay. The active-interval efficiency model includes all losses during transfer.

$$
E_{s}=E_{0}\cdot \exp\left((-6)\cdot \lambda\right)
$$

$$
E_{s}\approx 700\times \exp\left((-6)\times 0.001\right)
$$

$$
E_{s}\approx 695.81257\,\text{kWh}
$$

### Requested AC energy

Assume a level request throughout the interval, measured at the AC load.

$$
E_{q}=P_{d}\cdot t_{d}
$$

$$
E_{q}\approx 150\times 2.5
$$

$$
E_{q}\approx 375\,\text{kWh}
$$

### Dispatchable AC energy

Protect the floor before applying the 95% discharge efficiency. If standby takes the store below reserve, flag the breach and dispatch zero. Never credit an automatic refill to the reserve level.

$$
E_{a}=\max\left(0,E_{s}-E_{r}\right)\cdot 0.95
$$

$$
E_{a}\approx \max\left(0,695.81257-100\right)\times 0.95
$$

$$
E_{a}\approx 566.02195\,\text{kWh}
$$

### AC energy supplied

The inverter can supply at most 300 kW. Supply the clipped request until the floor is reached.

$$
E_{d}=\min\left(\min\left(P_{d},300\right)\cdot t_{d},E_{a}\right)
$$

$$
E_{d}\approx \min\left(\min\left(150,300\right)\times 2.5,566.02195\right)
$$

$$
E_{d}\approx 375\,\text{kWh}
$$

### Unserved demand

A site may meet the final-state test despite missing load earlier. Keep this shortfall visible.

$$
E_{m}=E_{q}-E_{d}
$$

$$
E_{m}\approx 375-375
$$

$$
E_{m}\approx 0\,\text{kWh}
$$

### Inventory after service

Convert delivered AC energy back to energy removed from the store.

$$
E_{l}=E_{s}-\frac{E_{d}}{0.95}
$$

$$
E_{l}\approx 695.81257-\frac{375}{0.95}
$$

$$
E_{l}\approx 301.07573\,\text{kWh}
$$

### AC charging accepted

Limit charging to 180 kW and room below a 900 kWh ceiling. Only 90% of AC input reaches the inventory.

$$
E_{c}=\min\left(\min\left(P_{c},180\right)\cdot t_{c},\frac{900-E_{l}}{0.9}\right)
$$

$$
E_{c}\approx \min\left(\min\left(120,180\right)\times 3,\frac{900-301.07573}{0.9}\right)
$$

$$
E_{c}\approx 360\,\text{kWh}
$$

### Final inventory

Close the interval ledger at the internal energy boundary of the 1,000 kWh store.

$$
E_{f}=E_{l}+E_{c}\cdot 0.9
$$

$$
E_{f}\approx 301.07573+360\times 0.9
$$

$$
E_{f}\approx 625.07573\,\text{kWh}
$$

### Inventory debt

A positive debt means the initial condition cannot be restored. A surplus allows the charger to be scheduled down.

$$
D=E_{0}-E_{f}
$$

$$
D\approx 700-625.07573
$$

$$
D\approx 74.924267\,\text{kWh}
$$

Unserved demand = 0 kWh. Inventory debt = 74.9243 kWh. The selected test fails. The load receives its full request, but the next cycle would begin with less energy. Extend charging or reduce the next commitment.

**Pitfall** · Adding the nameplate rating to the accessible operating window

Nameplate is a reference capacity. Subtract the protected floor from the permitted upper inventory to obtain the usable window.

**Pitfall** · Resetting state of charge at midnight

Carry the ending state forward. Any externally restored energy requires a named source, a feasible charging period and an entry in the AC ledger.

## Practice 1

1.1 · Use case A with Discharge request set to 150 kW. Keep the other inputs fixed. Find Inventory debt (kWh).

1.2 · Use case A with Discharge request set to 180 kW. Keep the other inputs fixed. Find Inventory debt (kWh).

1.3 · Use case A with Discharge request set to 220 kW. Keep the other inputs fixed. Find Inventory debt (kWh).

1.4 · Use case A with Discharge request set to 260 kW. Keep the other inputs fixed. Find Inventory debt (kWh).

1.5 · Use case A with Discharge request set to 400 kW. Keep the other inputs fixed. Find Inventory debt (kWh).

## Practice 2

2.1 · Use case B with Service interval set to 1 h. Keep the other inputs fixed. Find Requested AC energy (kWh).

2.2 · Use case B with Service interval set to 1.75 h. Keep the other inputs fixed. Find Requested AC energy (kWh).

2.3 · Use case B with Service interval set to 2.75 h. Keep the other inputs fixed. Find Requested AC energy (kWh).

2.4 · Use case B with Service interval set to 3.25 h. Keep the other inputs fixed. Find Requested AC energy (kWh).

2.5 · Use case B with Service interval set to 4 h. Keep the other inputs fixed. Find Requested AC energy (kWh).

## Knowledge check

1. What is the correct conversion for a measured AC discharge?

- A. Divide by discharge efficiency to find internal withdrawal
- B. Multiply by discharge efficiency to find withdrawal
- C. Divide by charging efficiency to find reserve
- D. Add the standing-loss coefficient to AC delivery

2. When can stored energy be sufficient but delivery fail immediately?

- A. A demand exceeds the inverter rating
- B. There is room below the charging ceiling
- C. Standby losses have been measured
- D. A reserve is smaller than the initial inventory

3. What does negative inventory debt mean in the model?

- A. The store has exceeded its nameplate
- B. Every discharge request was served
- C. The lower reserve is invalid
- D. Less charging would restore the original state exactly

4. What should appear in the conversion-loss account during a capped charge?

- A. All available AC energy minus the inventory increase
- B. Accepted AC energy minus the inventory increase
- C. Only the inventory increase
- D. Unaccepted energy plus the protected reserve

5. Given Discharge request = 350 kW, Service interval = 3.5 h, find Requested AC energy.

- A. 350 kWh
- B. 707.2541 kWh
- C. 1225 kWh
- D. 100 kWh

6. Given Available recharge power = 40 kW, Recharge interval = 1.5 h, Inventory after service = 404.26923676 kWh, find AC charging accepted.

- A. 40 kWh
- B. 60 kWh
- C. 34.64102 kWh
- D. 26.66667 kWh

7. Given Inventory after service = 110 kWh, AC charging accepted = 506.25 kWh, find Final inventory.

- A. -345.625 kWh
- B. 672.5 kWh
- C. 456.625 kWh
- D. 565.625 kWh

8. Given Starting inventory = 425 kWh, Inventory after service = 170 kWh, Available recharge power = 245 kW, find Time to restore start.

- A. 3.67284 h
- B. 2.617284 h
- C. 1.574074 h
- D. -1.04321 h

## Research extension

Use EST20_postretrofit.csv and its postretrofit_kW column with a 1,100 kW import limit to build a seven-day controller that prioritizes service above the import ceiling and records charging headroom. Freeze initial charge and reserve, then replay without daily resets. Compare the direct interval sum against final inventory to within 0.01 kWh and locate the first service violation.

## References

- [PyPSA documentation · Time-indexed storage constraints](https://docs.pypsa.org/latest/user-guide/optimization/storage/)
- [System Advisor Model · Battery energy and state results](https://samrepo.nlr.gov/help/battery_results.html)

# EST03 · Battery packs and power conversion

## How much real power can a 500 kVA inverter deliver?

- Build a pack discharge envelope from cell resistance, cut-off voltage and current rating.
- Distinguish the power available at the DC link from the power accepted by the converter.
- Calculate real-power headroom while delivering reactive support.
- Identify which equipment modification would recover a specified AC duty.

## Follow power from the active material to the meter

The cell’s open-circuit potential reflects its chemical state under equilibrium conditions. Under discharge, ionic and electronic resistance and polarization reduce the measured terminal voltage. A brief current pulse and a long sustained step can therefore produce different apparent resistances. Here a single effective resistance represents a specified observation time and state of charge.

Start the equipment drawing at the cell. Trace series modules into a string, parallel strings to the DC link, then the inverter and its AC auxiliaries. Each boundary has a separate instrument and power balance. A cell-terminal rating cannot be transferred directly to the plant meter.

![EST03 · Battery packs and power conversion](EST03_equipment.svg)

An internal resistance drop reduces the loaded cell voltage. Check the low-voltage limit. Series cells add voltage. Parallel strings add current. Resistive heating occurs in every cell. Reactive duty uses part of the converter rating. Subtract auxiliaries after conversion.

## Find the first cell to reach cut-off

Series cells carry the same current. The lowest allowable current may be set by a single cell with low open voltage or high resistance. A string average can appear acceptable even when that cell reaches its lower limit. A rack controller using individual measurements can therefore curtail output before the bus voltage reaches its nominal lower bound.

Identical parallel paths divide DC current equally only when their voltage characteristics and connection resistances match. With twelve strings carrying 60 A each, the bus supplies 720 A. Losing a string removes a current path. Keeping the same bus current would demand more from each survivor and can move the remaining cells outside their individual limits.

![EST03 · Battery packs and power conversion](EST03_detail.svg)

A negative converter margin or a cell-voltage limit can restrict useful AC power.

## Account for heat once

The simplified cell supplies open-circuit voltage times current as ideal electrical power. Part is dissipated internally as current squared times resistance. Terminal voltage times current already subtracts that component. Deducting resistive heat again from terminal power penalizes the same loss twice.

The endpoint loss is still important to thermal design. In the high-resistance case, limiting current falls from 60 to 50 A, yet calculated endpoint dissipation rises from 20.74 to 86.40 kW. The permitted output can decrease while cooling demand increases. A sustained-rate test must account for temperature feedback and the auxiliary power serving it.

![EST03 · Battery packs and power conversion](EST03_study.svg)

Vary Open-circuit cell voltage with the remaining inputs fixed at A or B. Markers show the two specified cases. As cell voltage rises, converter headroom falls. The warm rack stays at the 479.9 kW net AC ceiling. The higher-resistance rack climbs to the same ceiling near 3.70 V.

## Reserve current for reactive power

At fixed AC voltage, converter current limits define an apparent-power envelope. A voltage-support instruction consumes a share of that envelope as reactive power. Under sinusoidal balanced conditions real and reactive components are perpendicular. Subtract their squares to find remaining real capability. Directly subtracting kvar from kVA gives the wrong geometry.

The AC meter sees gross real injection less auxiliary demand. Reactive operation also involves real conversion losses, represented approximately by a constant efficiency here. Measured capability can vary with terminal voltage, temperature and the converter control mode. Obtain the applicable capability curve before promising simultaneous services.

![Reactive power occupies converter capacity](EST03_principle.svg)

**Figure 4 · Reactive power occupies converter capacity.** The 500 kVA converter can supply 500 kW at unity power factor. A 100 kvar request leaves 489.90 kW before the 10 kW auxiliary load. The limbs represent real and reactive power on the same scale.

## Choose the remedy that can reach the bottleneck

First ask how much AC power the bank could support through an unconstrained converter. Then ask what real power the installed converter can pass at the required reactive output. If the first value exceeds the second, the inverter curtails battery current. The displayed DC endpoint is then an availability calculation rather than a measured operating point.

If the bank is limiting, increasing converter rating alone will leave net output unchanged. Compare adding parallel paths, reducing auxiliary draw and changing the operating state. Check whether the resulting peak is sustainable as the cell potential falls during discharge. For a duration guarantee, repeat this calculation along the inventory trajectory.

![Find the smaller power ceiling](EST03_decision.svg)

**Figure 5 · Find the smaller power ceiling.** Compare the battery’s potential AC output with the converter limit at 100 kvar. Subtract the 10 kW plant auxiliary only after selecting the lower ceiling. Increasing converter rating helps A, while B needs attention at the cells.

![Operating map · Converter headroom at DC limit](EST03_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Open-circuit cell voltage and vertically for Effective cell resistance. Test a 450 kW AC commitment after auxiliaries. Inverter clipping and cell voltage sag can each reduce delivery. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

An instantaneous DC endpoint at fixed cell state, 240 series cells, nominal AC voltage and a 500 kVA converter. Assumed DC acceptance covers all modeled voltages. No transient polarization or unequal current sharing. Resistance is an illustrative proxy, not a temperature calibration. Use a tested voltage and thermal model for duration.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $V_{0}$ | Open-circuit cell voltage | V | emf |
| $r$ | Effective cell resistance | mΩ | resist |
| $N_{p}$ | Parallel strings | 1 | strings |
| $I_{r}$ | Current ceiling per string | A | amps |
| $Q$ | Reactive obligation | kvar | reactive |
| $P_{a}$ | Auxiliary draw | kW | aux |
| $I_{v}$ | Cut-off current | A | saglimit |
| $I$ | Limiting string current | A | current |
| $V$ | Loaded cell voltage | V | cell |
| $V_{b}$ | DC bus at cell limit | V | bus |
| $P_{b}$ | Available terminal power | kW | dc |
| $P_{r}$ | Cell loss at DC limit | kW | heat |
| $P_{s}$ | Inverter active ceiling | kW | circle |
| $P_{c}$ | Potential converted power | kW | converted |
| $P_{n}$ | Net AC ceiling | kW | net |
| $M$ | Converter headroom at DC limit | kW | spread |

A milliohm is 0.001 ohm. Amperes times ohms give volts and volts times amperes give watts. Divide electrical watts by 1,000 for kW.

$$
I_{v}=\frac{1000\cdot \left(V_{0}-3\right)}{r}
$$

Keep loaded voltage at or above 3.00 V per cell. Convert milliohms to ohms.

$$
I=\min\left(I_{r},I_{v}\right)
$$

A series string carries a common current. Identical strings are assumed to share load equally.

$$
V=V_{0}-\frac{I\cdot r}{1000}
$$

Subtract the effective ohmic drop at the limiting DC current.

$$
V_{b}=240\cdot V
$$

There are 240 series cells in each string. This is the DC envelope endpoint before curtailment by the inverter.

$$
P_{b}=\frac{V_{b}\cdot N_{p}\cdot I}{1000}
$$

Sum string currents and divide watts by 1,000. Do not deduct internal losses a second time.

$$
P_{r}=\frac{240\cdot N_{p}\cdot {I}^{2}\cdot r}{1000000}
$$

The factor one million converts milliohms to ohms and watts to kilowatts. This is an endpoint, not actual curtailed heat.

$$
P_{s}=\sqrt{{500}^{2}-{Q}^{2}}
$$

Use a 500 kVA apparent rating at nominal voltage with priority given to the specified reactive output.

$$
P_{c}=0.97\cdot P_{b}
$$

Assume 97% DC to AC efficiency. This limit is independent of the inverter capability circle.

$$
P_{n}=\min\left(P_{c},P_{s}\right)-P_{a}
$$

Take the smaller gross AC ceiling, then deduct the real auxiliary load connected on the AC side.

$$
M=P_{s}-P_{c}
$$

A positive difference identifies a battery-side constraint. Negative values require current reduction to remain inside the inverter limit.

## Derivation

### Invert the cell-voltage constraint

Using resistance $r$ in milliohms, the terminal model is $V=V_0-Ir/1000$. Enforce $V\ge3.00$ V to find $I\le1000(V_0-3.00)/r$. The permitted string current is the smaller of this value and the specified current ceiling. A cell with lower potential reduces the margin at the same resistance.

### Scale series and parallel paths

With $N_s=240$ cells per string, the bus voltage is $N_sV$. The bus current is $N_p I$. Their product gives terminal watts. Substituting the voltage model gives $N_sN_p(V_0 I-rI^2/1000)$ W. The second term is internal dissipation. Division by 1,000 converts either contribution to kW.

### Intersect two limits on a common AC basis

The apparent-power limit satisfies $P^2+Q^2\le S^2$, where $S=500$ kVA. The DC bank independently bounds gross real output at $0.97P_b$. Thus $P_n=\min(0.97P_b,\sqrt{S^2-Q^2})-P_a$. At zero reactive power the full apparent rating is available as real output only if the DC path can supply it.

## Go deeper

### Recover the curtailed current

For a required terminal power $p$ per cell in watts, use $R=r/1000$ in ohms. The equation $RI^2-V_0I+p=0$ has a low-current root $I=2p/(V_0+\sqrt{V_0^2-4Rp})$. In case A, divide 489.90 kW by 0.97 and by 2,880 cells to get about 175.37 W per cell. The root is about 50.1 A. This operating current is lower than the 60 A DC envelope endpoint.

### Check the monotonicity assumption

The slope of terminal cell power with current is $V_0-2RI$. Its unconstrained maximum occurs at $V=V_0/2$. Across the slider range that voltage is below 3.00 V. Therefore allowable power increases throughout the admissible interval, and evaluating the current endpoint is justified. For a different cut-off below half the open voltage, test the interior maximum too.

### Separate ohmic sag from polarization

Add a series polarization voltage $v_p$ with dynamics $dv_p/dt=(IR_p-v_p)/(R_pC_p)$. Under a constant step from rest, $v_p=IR_p[1-\exp(-t/(R_pC_p))]$. A 10 s test with a 30 s time constant captures about 28% of the eventual polarization. A resistance fitted to that short test can overstate sustained power. Validate on an independent, longer step at the intended state.

## Warm rack

Evaluate twelve identical strings and a 100 kvar obligation. The warm-state effective cell resistance is 2 mΩ.

- Open-circuit cell voltage  $V_{0}=3.6\,\text{V}$
- Effective cell resistance  $r=2\,\text{mΩ}$
- Parallel strings  $N_{p}=12$
- Current ceiling per string  $I_{r}=60\,\text{A}$
- Reactive obligation  $Q=100\,\text{kvar}$
- Auxiliary draw  $P_{a}=10\,\text{kW}$

### Cut-off current

Keep loaded voltage at or above 3.00 V per cell. Convert milliohms to ohms.

$$
I_{v}=\frac{1000\cdot \left(V_{0}-3\right)}{r}
$$

$$
I_{v}\approx \frac{1000\times \left(3.6-3\right)}{2}
$$

$$
I_{v}\approx 300\,\text{A}
$$

### Limiting string current

A series string carries a common current. Identical strings are assumed to share load equally.

$$
I=\min\left(I_{r},I_{v}\right)
$$

$$
I\approx \min\left(60,300\right)
$$

$$
I\approx 60\,\text{A}
$$

### Loaded cell voltage

Subtract the effective ohmic drop at the limiting DC current.

$$
V=V_{0}-\frac{I\cdot r}{1000}
$$

$$
V\approx 3.6-\frac{60\times 2}{1000}
$$

$$
V\approx 3.48\,\text{V}
$$

### DC bus at cell limit

There are 240 series cells in each string. This is the DC envelope endpoint before curtailment by the inverter.

$$
V_{b}=240\cdot V
$$

$$
V_{b}\approx 240\times 3.48
$$

$$
V_{b}\approx 835.2\,\text{V}
$$

### Available terminal power

Sum string currents and divide watts by 1,000. Do not deduct internal losses a second time.

$$
P_{b}=\frac{V_{b}\cdot N_{p}\cdot I}{1000}
$$

$$
P_{b}\approx \frac{835.2\times 12\times 60}{1000}
$$

$$
P_{b}\approx 601.344\,\text{kW}
$$

### Cell loss at DC limit

The factor one million converts milliohms to ohms and watts to kilowatts. This is an endpoint, not actual curtailed heat.

$$
P_{r}=\frac{240\cdot N_{p}\cdot {I}^{2}\cdot r}{1000000}
$$

$$
P_{r}\approx \frac{240\times 12\times {60}^{2}\times 2}{1000000}
$$

$$
P_{r}\approx 20.736\,\text{kW}
$$

### Inverter active ceiling

Use a 500 kVA apparent rating at nominal voltage with priority given to the specified reactive output.

$$
P_{s}=\sqrt{{500}^{2}-{Q}^{2}}
$$

$$
P_{s}\approx \sqrt{{500}^{2}-{100}^{2}}
$$

$$
P_{s}\approx 489.89795\,\text{kW}
$$

### Potential converted power

Assume 97% DC to AC efficiency. This limit is independent of the inverter capability circle.

$$
P_{c}=0.97\cdot P_{b}
$$

$$
P_{c}\approx 0.97\times 601.344
$$

$$
P_{c}\approx 583.30368\,\text{kW}
$$

### Net AC ceiling

Take the smaller gross AC ceiling, then deduct the real auxiliary load connected on the AC side.

$$
P_{n}=\min\left(P_{c},P_{s}\right)-P_{a}
$$

$$
P_{n}\approx \min\left(583.30368,489.89795\right)-10
$$

$$
P_{n}\approx 479.89795\,\text{kW}
$$

### Converter headroom at DC limit

A positive difference identifies a battery-side constraint. Negative values require current reduction to remain inside the inverter limit.

$$
M=P_{s}-P_{c}
$$

$$
M\approx 489.89795-583.30368
$$

$$
M\approx -93.405731\,\text{kW}
$$

At 60 A the bank could supply 601.344 kW DC. The converter permits 489.90 kW real before auxiliaries, leaving 479.90 kW net. Reduce DC current in operation.

## High resistance

A cold-state test increases resistance to 12 mΩ with the same assumed open-circuit voltage, current rating and inverter.

- Open-circuit cell voltage  $V_{0}=3.6\,\text{V}$
- Effective cell resistance  $r=12\,\text{mΩ}$
- Parallel strings  $N_{p}=12$
- Current ceiling per string  $I_{r}=60\,\text{A}$
- Reactive obligation  $Q=100\,\text{kvar}$
- Auxiliary draw  $P_{a}=10\,\text{kW}$

### Cut-off current

Keep loaded voltage at or above 3.00 V per cell. Convert milliohms to ohms.

$$
I_{v}=\frac{1000\cdot \left(V_{0}-3\right)}{r}
$$

$$
I_{v}\approx \frac{1000\times \left(3.6-3\right)}{12}
$$

$$
I_{v}\approx 50\,\text{A}
$$

### Limiting string current

A series string carries a common current. Identical strings are assumed to share load equally.

$$
I=\min\left(I_{r},I_{v}\right)
$$

$$
I\approx \min\left(60,50\right)
$$

$$
I\approx 50\,\text{A}
$$

### Loaded cell voltage

Subtract the effective ohmic drop at the limiting DC current.

$$
V=V_{0}-\frac{I\cdot r}{1000}
$$

$$
V\approx 3.6-\frac{50\times 12}{1000}
$$

$$
V\approx 3\,\text{V}
$$

### DC bus at cell limit

There are 240 series cells in each string. This is the DC envelope endpoint before curtailment by the inverter.

$$
V_{b}=240\cdot V
$$

$$
V_{b}\approx 240\times 3
$$

$$
V_{b}\approx 720\,\text{V}
$$

### Available terminal power

Sum string currents and divide watts by 1,000. Do not deduct internal losses a second time.

$$
P_{b}=\frac{V_{b}\cdot N_{p}\cdot I}{1000}
$$

$$
P_{b}\approx \frac{720\times 12\times 50}{1000}
$$

$$
P_{b}\approx 432\,\text{kW}
$$

### Cell loss at DC limit

The factor one million converts milliohms to ohms and watts to kilowatts. This is an endpoint, not actual curtailed heat.

$$
P_{r}=\frac{240\cdot N_{p}\cdot {I}^{2}\cdot r}{1000000}
$$

$$
P_{r}\approx \frac{240\times 12\times {50}^{2}\times 12}{1000000}
$$

$$
P_{r}\approx 86.4\,\text{kW}
$$

### Inverter active ceiling

Use a 500 kVA apparent rating at nominal voltage with priority given to the specified reactive output.

$$
P_{s}=\sqrt{{500}^{2}-{Q}^{2}}
$$

$$
P_{s}\approx \sqrt{{500}^{2}-{100}^{2}}
$$

$$
P_{s}\approx 489.89795\,\text{kW}
$$

### Potential converted power

Assume 97% DC to AC efficiency. This limit is independent of the inverter capability circle.

$$
P_{c}=0.97\cdot P_{b}
$$

$$
P_{c}\approx 0.97\times 432
$$

$$
P_{c}\approx 419.04\,\text{kW}
$$

### Net AC ceiling

Take the smaller gross AC ceiling, then deduct the real auxiliary load connected on the AC side.

$$
P_{n}=\min\left(P_{c},P_{s}\right)-P_{a}
$$

$$
P_{n}\approx \min\left(419.04,489.89795\right)-10
$$

$$
P_{n}\approx 409.04\,\text{kW}
$$

### Converter headroom at DC limit

A positive difference identifies a battery-side constraint. Negative values require current reduction to remain inside the inverter limit.

$$
M=P_{s}-P_{c}
$$

$$
M\approx 489.89795-419.04
$$

$$
M\approx 70.857949\,\text{kW}
$$

Cut-off binds at 50 A before the rated 60 A. At 3.00 V the bank provides 432 kW DC, giving only 409.04 kW net. The same inverter now has spare capacity. An inverter upgrade alone cannot recover the lost output.

## Lab

Use a cell equivalent circuit, series and parallel counts, voltage sag and current limits. Add converter losses, reactive-power duty and auxiliary demand at the AC meter.

Test a 450 kW AC commitment after auxiliaries. Inverter clipping and cell voltage sag can each reduce delivery.

A net AC power envelope and the constraint that clips discharge first.

## Plant Reality

### The weakest series group sets the export limit

The energy display is healthy but export flattens as a large motor starts. The converter records a DC undervoltage warning. A pack average can hide the first cell group to hit its voltage floor because hundreds of series voltages add while a single group can limit the entire string.

### Physical mechanism

The immediate voltage step under load reflects effective resistance on the measurement timescale. Slower polarization adds further drop. Compare groups at the same temperature, state of charge and elapsed time after the current step. A cold string can resemble an aged string in a single snapshot.

### Trace the limit from cell group to AC meter

#### 1. Apply the 3.0 V floor with 12 milliohms per group

$$I_{\max}=(V_{\rm oc}-V_{\min})/R$$

$$(3.6-3.0)/0.012$$

$$I_{\max}=50\ \mathrm{A}$$

#### 2. Combine 240 groups in series and 12 equal strings

$$P_{\rm dc}=N_s V_{\min} N_p I_{\max}$$

$$240(3)(12)(50)$$

$$P_{\rm dc}=432\,000\ \mathrm{W}$$

#### 3. Deduct conversion losses and station demand

$$P_{\rm net}=\eta P_{\rm dc}-P_{\rm aux}$$

$$0.97(432)-10$$

$$P_{\rm net}=409.04\ \mathrm{kW}$$

### What to measure

This is the uniform high-resistance case. A single abnormal group can set the same current ceiling while the other groups maintain higher voltages. For that case, use the string voltage and each parallel current recorded by the battery management system. A battery string stays energized when the converter is off. Shock, arc flash and thermal runaway are possible, and each can kill. Only qualified electrical workers who follow the manufacturer’s procedure may open a pack or measure inside it. Multiplying every group by the minimum voltage would understate DC power.

### Operating decision

Compare minimum group voltage, string currents, reactive dispatch and inverter limit flags at the same instant. If DC voltage stays clear of its floor while apparent power reaches its rating, investigate the AC limit. Keep the protective floor in service and revise the guaranteed export to reflect the limiting condition.

## Check your reasoning

### Can its string supply 60 A down to a 3 V cut-off?

One weak series cell has 3.40 V open circuit and 10 mΩ effective resistance.

A 60 A step would cause 0.60 V sag, leaving 2.80 V. The permitted sag is only 0.40 V. Divide by 0.010 Ω to get 40 A. The weak cell constrains that string even if the mean voltage passes.

### Can it supply a 400 kW net process load?

A 500 kVA converter owes 300 kvar and the auxiliaries draw 12 kW.

The real capability is the square root of 250,000 minus 90,000, giving 400 kW gross. Deduct 12 kW to get 388 kW net. The shortfall is 12 kW even with an unlimited battery.

### Will adding another inverter meet a 450 kW net target with 10 kW auxiliaries?

A bank can supply 432 kW DC while the converter has ample current capacity.

Required DC power equals 460/0.97 = 474.23 kW. Present capacity falls short by 42.23 kW DC. More AC conversion alone leaves the fault upstream. Improve the battery path or change the target.

### Which side of the converter limits net output?

Start from case A. Set Open-circuit cell voltage = 3.52 V, Effective cell resistance = 8 mΩ. Test a 450 kW AC commitment after auxiliaries. Inverter clipping and cell voltage sag can each reduce delivery.

### Cut-off current

Keep loaded voltage at or above 3.00 V per cell. Convert milliohms to ohms.

$$
I_{v}=\frac{1000\cdot \left(V_{0}-3\right)}{r}
$$

$$
I_{v}\approx \frac{1000\times \left(3.52-3\right)}{8}
$$

$$
I_{v}\approx 65\,\text{A}
$$

### Limiting string current

A series string carries a common current. Identical strings are assumed to share load equally.

$$
I=\min\left(I_{r},I_{v}\right)
$$

$$
I\approx \min\left(60,65\right)
$$

$$
I\approx 60\,\text{A}
$$

### Loaded cell voltage

Subtract the effective ohmic drop at the limiting DC current.

$$
V=V_{0}-\frac{I\cdot r}{1000}
$$

$$
V\approx 3.52-\frac{60\times 8}{1000}
$$

$$
V\approx 3.04\,\text{V}
$$

### DC bus at cell limit

There are 240 series cells in each string. This is the DC envelope endpoint before curtailment by the inverter.

$$
V_{b}=240\cdot V
$$

$$
V_{b}\approx 240\times 3.04
$$

$$
V_{b}\approx 729.6\,\text{V}
$$

### Available terminal power

Sum string currents and divide watts by 1,000. Do not deduct internal losses a second time.

$$
P_{b}=\frac{V_{b}\cdot N_{p}\cdot I}{1000}
$$

$$
P_{b}\approx \frac{729.6\times 12\times 60}{1000}
$$

$$
P_{b}\approx 525.312\,\text{kW}
$$

### Inverter active ceiling

Use a 500 kVA apparent rating at nominal voltage with priority given to the specified reactive output.

$$
P_{s}=\sqrt{{500}^{2}-{Q}^{2}}
$$

$$
P_{s}\approx \sqrt{{500}^{2}-{100}^{2}}
$$

$$
P_{s}\approx 489.89795\,\text{kW}
$$

### Potential converted power

Assume 97% DC to AC efficiency. This limit is independent of the inverter capability circle.

$$
P_{c}=0.97\cdot P_{b}
$$

$$
P_{c}\approx 0.97\times 525.312
$$

$$
P_{c}\approx 509.55264\,\text{kW}
$$

### Net AC ceiling

Take the smaller gross AC ceiling, then deduct the real auxiliary load connected on the AC side.

$$
P_{n}=\min\left(P_{c},P_{s}\right)-P_{a}
$$

$$
P_{n}\approx \min\left(509.55264,489.89795\right)-10
$$

$$
P_{n}\approx 479.89795\,\text{kW}
$$

### Converter headroom at DC limit

A positive difference identifies a battery-side constraint. Negative values require current reduction to remain inside the inverter limit.

$$
M=P_{s}-P_{c}
$$

$$
M\approx 489.89795-509.55264
$$

$$
M\approx -19.654691\,\text{kW}
$$

Limiting string current = 60 A. Converter headroom at DC limit = -19.6547 kW. Net AC ceiling = 479.898 kW. The selected test passes. The inverter clips the available converted power. Additional cell current would raise heat without increasing delivered AC power.

### Can a higher open-circuit voltage compensate for resistance?

Start from case B. Set Open-circuit cell voltage = 3.7 V, Effective cell resistance = 14 mΩ. Test a 450 kW AC commitment after auxiliaries. Inverter clipping and cell voltage sag can each reduce delivery.

### Cut-off current

Keep loaded voltage at or above 3.00 V per cell. Convert milliohms to ohms.

$$
I_{v}=\frac{1000\cdot \left(V_{0}-3\right)}{r}
$$

$$
I_{v}\approx \frac{1000\times \left(3.7-3\right)}{14}
$$

$$
I_{v}\approx 50\,\text{A}
$$

### Limiting string current

A series string carries a common current. Identical strings are assumed to share load equally.

$$
I=\min\left(I_{r},I_{v}\right)
$$

$$
I\approx \min\left(60,50\right)
$$

$$
I\approx 50\,\text{A}
$$

### Loaded cell voltage

Subtract the effective ohmic drop at the limiting DC current.

$$
V=V_{0}-\frac{I\cdot r}{1000}
$$

$$
V\approx 3.7-\frac{50\times 14}{1000}
$$

$$
V\approx 3\,\text{V}
$$

### DC bus at cell limit

There are 240 series cells in each string. This is the DC envelope endpoint before curtailment by the inverter.

$$
V_{b}=240\cdot V
$$

$$
V_{b}\approx 240\times 3
$$

$$
V_{b}\approx 720\,\text{V}
$$

### Available terminal power

Sum string currents and divide watts by 1,000. Do not deduct internal losses a second time.

$$
P_{b}=\frac{V_{b}\cdot N_{p}\cdot I}{1000}
$$

$$
P_{b}\approx \frac{720\times 12\times 50}{1000}
$$

$$
P_{b}\approx 432\,\text{kW}
$$

### Inverter active ceiling

Use a 500 kVA apparent rating at nominal voltage with priority given to the specified reactive output.

$$
P_{s}=\sqrt{{500}^{2}-{Q}^{2}}
$$

$$
P_{s}\approx \sqrt{{500}^{2}-{100}^{2}}
$$

$$
P_{s}\approx 489.89795\,\text{kW}
$$

### Potential converted power

Assume 97% DC to AC efficiency. This limit is independent of the inverter capability circle.

$$
P_{c}=0.97\cdot P_{b}
$$

$$
P_{c}\approx 0.97\times 432
$$

$$
P_{c}\approx 419.04\,\text{kW}
$$

### Net AC ceiling

Take the smaller gross AC ceiling, then deduct the real auxiliary load connected on the AC side.

$$
P_{n}=\min\left(P_{c},P_{s}\right)-P_{a}
$$

$$
P_{n}\approx \min\left(419.04,489.89795\right)-10
$$

$$
P_{n}\approx 409.04\,\text{kW}
$$

### Converter headroom at DC limit

A positive difference identifies a battery-side constraint. Negative values require current reduction to remain inside the inverter limit.

$$
M=P_{s}-P_{c}
$$

$$
M\approx 489.89795-419.04
$$

$$
M\approx 70.857949\,\text{kW}
$$

Limiting string current = 50 A. Converter headroom at DC limit = 70.8579 kW. Net AC ceiling = 409.04 kW. The selected test fails. The resistance drop still pushes each cell down to its voltage floor at 50 A. Extra converter headroom cannot remedy this.

**Pitfall** · Treating parallel count as a voltage multiplier

Parallel strings add current capability. Series cells add voltage. Check both terminal voltage and branch current.

**Pitfall** · Using full-load endpoint heat after curtailment

Find the actual operating current from the accepted DC power. Heat varies quadratically with current.

## Practice 1

1.1 · Use case A with Open-circuit cell voltage set to 3.4 V. Keep the other inputs fixed. Find Converter headroom at DC limit (kW).

1.2 · Use case A with Open-circuit cell voltage set to 3.5 V. Keep the other inputs fixed. Find Converter headroom at DC limit (kW).

1.3 · Use case A with Open-circuit cell voltage set to 3.62 V. Keep the other inputs fixed. Find Converter headroom at DC limit (kW).

1.4 · Use case A with Open-circuit cell voltage set to 3.7 V. Keep the other inputs fixed. Find Converter headroom at DC limit (kW).

1.5 · Use case A with Open-circuit cell voltage set to 3.8 V. Keep the other inputs fixed. Find Converter headroom at DC limit (kW).

## Practice 2

2.1 · Use case B with Effective cell resistance set to 1 mΩ. Keep the other inputs fixed. Find Available terminal power (kW).

2.2 · Use case B with Effective cell resistance set to 5 mΩ. Keep the other inputs fixed. Find Available terminal power (kW).

2.3 · Use case B with Effective cell resistance set to 8.5 mΩ. Keep the other inputs fixed. Find Available terminal power (kW).

2.4 · Use case B with Effective cell resistance set to 12.5 mΩ. Keep the other inputs fixed. Find Available terminal power (kW).

2.5 · Use case B with Effective cell resistance set to 16 mΩ. Keep the other inputs fixed. Find Available terminal power (kW).

## Knowledge check

1. What sets current in a string of unequal series cells?

- A. The sum of all cell current ceilings
- B. The most restrictive active cell limit
- C. The highest open-circuit voltage
- D. The arithmetic mean of cell ratings

2. Which quantity is already included in loaded terminal power?

- A. Inverter switching loss
- B. AC cooling demand
- C. Transformer core loss
- D. Effective internal voltage loss

3. At fixed apparent rating, what happens as reactive demand rises in magnitude?

- A. Real capacity remains at the apparent rating
- B. Net real injection necessarily rises
- C. Available real capacity falls
- D. DC cell resistance falls

4. Which observation supports investigating the DC side first?

- A. Converted battery capability lies below the AC ceiling
- B. Battery capability exceeds inverter acceptance
- C. The AC converter is at its apparent rating with surplus DC power
- D. The inverter is clipping at nominal voltage

5. Given Current ceiling per string = 30 A, Cut-off current = 42.857142857 A, find Limiting string current.

- A. 17.32051 A
- B. 30 A
- C. 51.96152 A
- D. 1 A

6. Given Reactive obligation = 280 kvar, find Inverter active ceiling.

- A. 414.2463 kW
- B. 499.999 kW
- C. 239.1652 kW
- D. 573.062 kW

7. Given Available terminal power = 1033.41 kW, find Potential converted power.

- A. 911.2797 kW
- B. 578.7404 kW
- C. 1002.408 kW
- D. 1736.221 kW

8. Given Inverter active ceiling = 300 kW, Potential converted power = 799.98545455 kW, find Converter headroom at DC limit.

- A. 299 kW
- B. 1099.985 kW
- C. -798.9855 kW
- D. -499.9855 kW

## Research extension

Fit a one-resistance and a one-polarization-branch model to the same current-step record. Validate at a different duration and state of charge. Compare predicted cut-off times, peak voltage errors and whether the inferred bottleneck changes after adding real auxiliary demand.

## References

- [MathWorks · Lithium cell model with one polarization branch](https://www.mathworks.com/help/simscape/ug/lithium-battery-cell-one-rc-branch-equivalent-circuit.html)
- [System Advisor Model · Front-of-meter battery design and operation](https://samrepo.nlr.gov/help/battery_storage_fom.html)

# EST04 · Degradation and replacement

## Which service limit fails first as the battery ages?

- Translate an irregular discharge record into equivalent full cycles on a declared basis.
- Separate elapsed-time fade from throughput-driven capacity loss.
- Solve for energy and power crossing ages and identify which service fails first.
- Compare two fade laws and quantify usable throughput before intervention.

## Specify the event before defining end of life

A utility contract may require 400 kW at the start of an event and 600 kWh across its duration. A capacity test at a gentle rate measures how much charge the battery can release under that test. It does not establish whether the same battery can support the initial current without hitting a voltage limit. A power test that lasts a few seconds cannot establish total delivery either.

Define end of service as the first inability to satisfy a named requirement under comparable reference conditions. This is an engineering decision point. A commercial warranty may use another definition, and a battery that loses eligibility for one service may still have value at lower power.

![EST04 · Degradation and replacement](EST04_equipment.svg)

Track elapsed time at the reference conditions even when the store sits idle. Count equivalent full cycles. Two half-depth events can add one equivalent full cycle. Measure both available energy and sustainable power against the same critical event.

## Count what actually crossed the terminals

Here an equivalent full cycle means cumulative DC discharge equal to the original 1 MWh DC capacity. Five 200 kWh DC withdrawals therefore count as one equivalent full cycle. Charging and discharging are not both added to that numerator. Record whether another dataset counts half the absolute two-way throughput or divides by current available capacity.

The equivalent-cycle counter compresses a duty history into one scalar. It preserves energy delivered across a specified boundary but erases depth, rest time, charge rate, peak temperature and time spent near full charge. Two dispatch schedules with identical counts can produce different degradation. Treat the counter as a model input and keep the original history.

![EST04 · Degradation and replacement](EST04_detail.svg)

At year eight, the harder duty misses 400 kW while still clearing the 600 kWh test.

## Separate calendar exposure from cycling

A battery can lose active inventory while idle through parasitic reactions. In a simplified transport-limited growth model, a thicker layer slows further growth. If growth rate varies inversely with thickness, integrating the balance gives a square-root time dependence. This motivates a candidate calendar law, although an empirical fit alone cannot establish the reaction mechanism.

Additional cycling can cause other losses. The lesson treats the incremental fractional loss per thousand equivalent cycles as constant and additive. Fit calendar behaviour on stored samples and cycling effects on paired samples with similar elapsed time and temperature. Otherwise a throughput coefficient can inadvertently include calendar exposure already charged elsewhere.

![EST04 · Degradation and replacement](EST04_study.svg)

Vary Equivalent full cycles per year with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. More annual cycles reduce available power at year eight. Credited throughput first rises and then levels off at 1,187.5 MWh as the power limit cuts service short.

## Track resistance as a separate state

Increasing resistance lowers terminal voltage at a fixed discharge current. With open-circuit voltage and cut-off held constant, permissible current at cut-off falls approximately as the reciprocal of resistance. When cut-off voltage is the same, cut-off power follows that same scaling. A smaller delivered current may also change the temperature history and the fitted rate of degradation.

A pack operated far below its voltage limit may initially be restricted by the inverter or a thermal limit. The teaching model starts with a cut-off-limited battery. A complete design should intersect that evolving limit with converter and thermal envelopes, then replay the actual event as voltage and available inventory change.

![Why power fades before capacity is exhausted](EST04_principle.svg)

**Figure 4 · Why power fades before capacity is exhausted.** The same voltage headroom must drive current through a growing internal resistance. Under the lesson’s fixed cutoff model, dividing the original 500 kW by the resistance ratio gives the new ceiling.

## Plan intervention before failure

Calculate the ages at which remaining energy and available power meet their respective requirements. The smaller positive age is the first crossover. At exact equality the unit just meets its duty without spare capacity. If performance is reviewed only at annual intervals, the first failing observation can occur later than the true crossing.

Schedule procurement and downtime with the uncertainty of the crossing in mind. An augmented bank may share current unevenly because new and old strings have different resistances and open voltages. Recalculate converter limits, controls and accessible energy. Quoting additional nameplate capacity alone leaves the original failure mechanism unresolved.

![Plan the first intervention](EST04_decision.svg)

**Figure 5 · Plan the first intervention.** Read each horizontal bar as time to a limiting equality. The eight-year study stops at the black tick. The heavier cycle schedule hits the power limit at year 5, while its available energy still exceeds 600 kWh.

![Operating map · AC power at age](EST04_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Equivalent full cycles per year and vertically for Assessment age. Both the specified event energy and its power must remain available at the selected age. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Illustrative independent power and energy screens at a common reference state. The fit is a scenario over years 0–15. Later crossings are algebraic extrapolations only. The linear alternative is invalid at zero or negative retention. Throughput assumes a feasible duty and enough separate recharge periods. Actual event simulation may shorten the credited service.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $n$ | Equivalent full cycles per year | 1/year | cycles |
| $t$ | Assessment age | year | age |
| $a$ | Calendar coefficient | 1/√year | cal |
| $b$ | Cycle loss per 1,000 EFC | 1 | rate |
| $g$ | Resistance rise per 1,000 EFC | 1 | growth |
| $E_{d}$ | Required energy per event | kWh | demand |
| $P_{d}$ | Required peak power | kW | power |
| $s$ | Annual cycling penalty | 1/year | slope |
| $f$ | Retained fraction | 1 | fade |
| $E_{u}$ | AC energy at age | kWh | energy |
| $E_{l}$ | Linear calendar estimate | kWh | alternative |
| $r$ | Annual resistance rise | 1/year | rise |
| $P_{a}$ | AC power at age | kW | ceiling |
| $d$ | Permitted energy loss | 1 | budget |
| $t_{E}$ | Energy crossover age | year | etime |
| $t_{P}$ | Power crossover age | year | ptime |
| $t_{s}$ | Service credited | year | life |
| $E_{L}$ | Credited AC throughput | MWh | throughput |

The calendar coefficient carries inverse square-root years. Multiplying the cycling slope by years gives a second dimensionless loss fraction.

$$
s=\frac{b\cdot n}{1000}
$$

Equivalent full cycles use original discharged DC capacity. The fit reports fractional loss per thousand cycles.

$$
f=1-a\cdot \sqrt{t}-s\cdot t
$$

Add a square-root calendar loss and linear throughput loss. Coefficients are synthetic and do not represent a warranty.

$$
E_{u}=760\cdot f
$$

A 1,000 kWh original store with 80% operating window and 95% discharge conversion delivers 760 kWh when new.

$$
E_{l}=760\cdot \left(1-\frac{a\cdot t}{\sqrt{10}}-s\cdot t\right)
$$

The second calendar law is anchored to the same loss at ten years. Compare interior predictions rather than recalibrating.

$$
r=\frac{g\cdot n}{1000}
$$

The fractional resistance rise refers to beginning-of-life resistance at a fixed reference state.

$$
P_{a}=\frac{500}{1+r\cdot t}
$$

With constant open voltage and fixed cut-off, permissible current scales inversely with resistance. Initial cut-off power is 500 kW AC.

$$
d=1-\frac{E_{d}}{760}
$$

Find the maximum fractional decline that still serves one isolated event.

$$
t_{E}=\left(\frac{2\cdot d}{\sqrt{{a}^{2}+4\cdot s\cdot d}+a}\right)^{2}
$$

Solve the retention equality for the positive square root of time, then square it. The rationalized root avoids cancellation.

$$
t_{P}=\frac{\frac{500}{P_{d}}-1}{r}
$$

Invert the cut-off-limited power model. Beyond this age the event fails even if ample energy remains.

$$
t_{s}=\min\left(t,\min\left(t_{E},t_{P}\right)\right)
$$

Credit continuous service only until the assessment horizon or the first crossover, whichever comes first.

$$
E_{L}=n\cdot t_{s}\cdot 0.95
$$

One equivalent full cycle discharges 1 MWh DC over one or more events. Apply 95% conversion once.

## Derivation

### Recover the empirical time law

For a layer thickness $x$ and positive growth constant $K$, assume $dx/dt=K/x$. Integration gives $x^2-x_0^2=2Kt$. If the initial scale is negligible and fractional loss tracks thickness, calendar loss is proportional to $\sqrt{t}$. Adding a constant throughput rate $s=bn/1000$ gives retention $f=1-a\sqrt{t}-st$.

### Solve for the energy crossing

At the crossing, $760f=E_d$. Define $d=1-E_d/760$ and substitute $u=\sqrt{t}$ to obtain $su^2+au-d=0$. The positive root is $(\sqrt{a^2+4sd}-a)/(2s)$. Multiply numerator and denominator by the conjugate to obtain $u=2d/(\sqrt{a^2+4sd}+a)$. The crossover age is $u^2$.

### Locate power failure and credit throughput

With resistance ratio $R/R_0=1+rt$, the power equality is $500/(1+rt_P)=P_d$. Thus $t_P=(500/P_d-1)/r$. Credited years equal the minimum of assessment age and both crossings. At constant annual cycle count, multiply this time by cycles per year, by 1 MWh DC per cycle and by 0.95 to obtain MWh AC.

## Go deeper

### Expose a model choice hidden by one calibration point

Both calendar laws give the same loss at year ten. At year one the square-root model removes 3% while the matched linear law removes about 0.949%. Multiplying the 2.051 percentage-point difference by 760 kWh gives about 15.59 kWh difference in accessible energy before changing cycle count. An observation at the calibration age cannot distinguish the paths.

### Calculate an augmentation target from the failed service

In the high-throughput case, resistance at eight years is 1.4 times initial, so modeled power is 357.14 kW. The gap to 400 kW is 42.86 kW. Under an idealized independent parallel interface, new equipment must contribute at least that much net power at the event state. For a 1.5 h rectangle that contribution also requires 64.29 kWh AC. Neither requirement verifies current sharing or future fade.

### Test whether a fitted slope is identifiable

For samples at ages $t_i$ and cumulative equivalent cycles $N_i$, the two regressors are $\sqrt{t_i}$ and $N_i/1000$. If the test plan keeps their ratio constant, changing one coefficient can be offset exactly by the other. Add a storage-only cohort and at least two cycling intensities. Validate predicted crossing ages on a duty pattern withheld from fitting, and retain residual trends with temperature.

## Light cycling

Assess a 1 MWh store after eight years of 100 equivalent full cycles per year. Screen for 400 kW peak and 600 kWh per event.

- Equivalent full cycles per year  $n=100\,\text{1/year}$
- Assessment age  $t=8\,\text{year}$
- Calendar coefficient  $a=0.03\,\text{1/√year}$
- Cycle loss per 1,000 EFC  $b=0.04$
- Resistance rise per 1,000 EFC  $g=0.2$
- Required energy per event  $E_{d}=600\,\text{kWh}$
- Required peak power  $P_{d}=400\,\text{kW}$

### Annual cycling penalty

Equivalent full cycles use original discharged DC capacity. The fit reports fractional loss per thousand cycles.

$$
s=\frac{b\cdot n}{1000}
$$

$$
s\approx \frac{0.04\times 100}{1000}
$$

$$
s\approx 0.004\,\text{1/year}
$$

### Retained fraction

Add a square-root calendar loss and linear throughput loss. Coefficients are synthetic and do not represent a warranty.

$$
f=1-a\cdot \sqrt{t}-s\cdot t
$$

$$
f\approx 1-0.03\times \sqrt{8}-0.004\times 8
$$

$$
f\approx 0.88314719
$$

### AC energy at age

A 1,000 kWh original store with 80% operating window and 95% discharge conversion delivers 760 kWh when new.

$$
E_{u}=760\cdot f
$$

$$
E_{u}\approx 760\times 0.88314719
$$

$$
E_{u}\approx 671.19186\,\text{kWh}
$$

### Linear calendar estimate

The second calendar law is anchored to the same loss at ten years. Compare interior predictions rather than recalibrating.

$$
E_{l}=760\cdot \left(1-\frac{a\cdot t}{\sqrt{10}}-s\cdot t\right)
$$

$$
E_{l}\approx 760\times \left(1-\frac{0.03\times 8}{\sqrt{10}}-0.004\times 8\right)
$$

$$
E_{l}\approx 678.00006\,\text{kWh}
$$

### Annual resistance rise

The fractional resistance rise refers to beginning-of-life resistance at a fixed reference state.

$$
r=\frac{g\cdot n}{1000}
$$

$$
r\approx \frac{0.2\times 100}{1000}
$$

$$
r\approx 0.02\,\text{1/year}
$$

### AC power at age

With constant open voltage and fixed cut-off, permissible current scales inversely with resistance. Initial cut-off power is 500 kW AC.

$$
P_{a}=\frac{500}{1+r\cdot t}
$$

$$
P_{a}\approx \frac{500}{1+0.02\times 8}
$$

$$
P_{a}\approx 431.03448\,\text{kW}
$$

### Permitted energy loss

Find the maximum fractional decline that still serves one isolated event.

$$
d=1-\frac{E_{d}}{760}
$$

$$
d\approx 1-\frac{600}{760}
$$

$$
d\approx 0.21052632
$$

### Energy crossover age

Solve the retention equality for the positive square root of time, then square it. The rationalized root avoids cancellation.

$$
t_{E}=\left(\frac{2\cdot d}{\sqrt{{a}^{2}+4\cdot s\cdot d}+a}\right)^{2}
$$

$$
t_{E}\approx \left(\frac{2\times 0.21052632}{\sqrt{{0.03}^{2}+4\times 0.004\times 0.21052632}+0.03}\right)^{2}
$$

$$
t_{E}\approx 19.506747\,\text{year}
$$

### Power crossover age

Invert the cut-off-limited power model. Beyond this age the event fails even if ample energy remains.

$$
t_{P}=\frac{\frac{500}{P_{d}}-1}{r}
$$

$$
t_{P}\approx \frac{\frac{500}{400}-1}{0.02}
$$

$$
t_{P}\approx 12.5\,\text{year}
$$

### Service credited

Credit continuous service only until the assessment horizon or the first crossover, whichever comes first.

$$
t_{s}=\min\left(t,\min\left(t_{E},t_{P}\right)\right)
$$

$$
t_{s}\approx \min\left(8,\min\left(19.506747,12.5\right)\right)
$$

$$
t_{s}\approx 8\,\text{year}
$$

### Credited AC throughput

One equivalent full cycle discharges 1 MWh DC over one or more events. Apply 95% conversion once.

$$
E_{L}=n\cdot t_{s}\cdot 0.95
$$

$$
E_{L}\approx 100\times 8\times 0.95
$$

$$
E_{L}\approx 760\,\text{MWh}
$$

The model predicts 671.19 kWh and 431.03 kW, clearing both tests. Credit 760 MWh AC through year eight. A power crossing at 12.5 years precedes the extrapolated energy crossing.

## More services

Stack extra services to reach 250 equivalent full cycles per year. Keep the original critical event and assessment age.

- Equivalent full cycles per year  $n=250\,\text{1/year}$
- Assessment age  $t=8\,\text{year}$
- Calendar coefficient  $a=0.03\,\text{1/√year}$
- Cycle loss per 1,000 EFC  $b=0.04$
- Resistance rise per 1,000 EFC  $g=0.2$
- Required energy per event  $E_{d}=600\,\text{kWh}$
- Required peak power  $P_{d}=400\,\text{kW}$

### Annual cycling penalty

Equivalent full cycles use original discharged DC capacity. The fit reports fractional loss per thousand cycles.

$$
s=\frac{b\cdot n}{1000}
$$

$$
s\approx \frac{0.04\times 250}{1000}
$$

$$
s\approx 0.01\,\text{1/year}
$$

### Retained fraction

Add a square-root calendar loss and linear throughput loss. Coefficients are synthetic and do not represent a warranty.

$$
f=1-a\cdot \sqrt{t}-s\cdot t
$$

$$
f\approx 1-0.03\times \sqrt{8}-0.01\times 8
$$

$$
f\approx 0.83514719
$$

### AC energy at age

A 1,000 kWh original store with 80% operating window and 95% discharge conversion delivers 760 kWh when new.

$$
E_{u}=760\cdot f
$$

$$
E_{u}\approx 760\times 0.83514719
$$

$$
E_{u}\approx 634.71186\,\text{kWh}
$$

### Linear calendar estimate

The second calendar law is anchored to the same loss at ten years. Compare interior predictions rather than recalibrating.

$$
E_{l}=760\cdot \left(1-\frac{a\cdot t}{\sqrt{10}}-s\cdot t\right)
$$

$$
E_{l}\approx 760\times \left(1-\frac{0.03\times 8}{\sqrt{10}}-0.01\times 8\right)
$$

$$
E_{l}\approx 641.52006\,\text{kWh}
$$

### Annual resistance rise

The fractional resistance rise refers to beginning-of-life resistance at a fixed reference state.

$$
r=\frac{g\cdot n}{1000}
$$

$$
r\approx \frac{0.2\times 250}{1000}
$$

$$
r\approx 0.05\,\text{1/year}
$$

### AC power at age

With constant open voltage and fixed cut-off, permissible current scales inversely with resistance. Initial cut-off power is 500 kW AC.

$$
P_{a}=\frac{500}{1+r\cdot t}
$$

$$
P_{a}\approx \frac{500}{1+0.05\times 8}
$$

$$
P_{a}\approx 357.14286\,\text{kW}
$$

### Permitted energy loss

Find the maximum fractional decline that still serves one isolated event.

$$
d=1-\frac{E_{d}}{760}
$$

$$
d\approx 1-\frac{600}{760}
$$

$$
d\approx 0.21052632
$$

### Energy crossover age

Solve the retention equality for the positive square root of time, then square it. The rationalized root avoids cancellation.

$$
t_{E}=\left(\frac{2\cdot d}{\sqrt{{a}^{2}+4\cdot s\cdot d}+a}\right)^{2}
$$

$$
t_{E}\approx \left(\frac{2\times 0.21052632}{\sqrt{{0.03}^{2}+4\times 0.01\times 0.21052632}+0.03}\right)^{2}
$$

$$
t_{E}\approx 11.070792\,\text{year}
$$

### Power crossover age

Invert the cut-off-limited power model. Beyond this age the event fails even if ample energy remains.

$$
t_{P}=\frac{\frac{500}{P_{d}}-1}{r}
$$

$$
t_{P}\approx \frac{\frac{500}{400}-1}{0.05}
$$

$$
t_{P}\approx 5\,\text{year}
$$

### Service credited

Credit continuous service only until the assessment horizon or the first crossover, whichever comes first.

$$
t_{s}=\min\left(t,\min\left(t_{E},t_{P}\right)\right)
$$

$$
t_{s}\approx \min\left(8,\min\left(11.070792,5\right)\right)
$$

$$
t_{s}\approx 5\,\text{year}
$$

### Credited AC throughput

One equivalent full cycle discharges 1 MWh DC over one or more events. Apply 95% conversion once.

$$
E_{L}=n\cdot t_{s}\cdot 0.95
$$

$$
E_{L}\approx 250\times 5\times 0.95
$$

$$
E_{L}\approx 1187.5\,\text{MWh}
$$

At year eight 634.71 kWh remains available, yet the 357.14 kW ceiling fails the peak. The fixed duty reaches the power limit at five years. Credit 1,187.5 MWh through that point, then plan augmentation or a different duty.

## Lab

Separate calendar ageing, cycling exposure and resistance growth. Replay the same service under two empirical fade models and state the limits of each fit.

Both the specified event energy and its power must remain available at the selected age.

First year of service failure, replacement window and lifetime energy delivered.

## Plant Reality

### A capacity test can pass after peak service has failed

A site contract requires both 600 kWh of AC delivery and a 400 kW peak. At the eighth annual review a slow discharge test still returns more than 600 kWh. During peak shaving the inverter clips. The two observations are compatible because resistance growth limits current before energy capacity is exhausted.

### Physical mechanism

At fixed voltage headroom, allowable current varies inversely with resistance. Heat generation also increases at fixed current. The screening model represents the first effect with an inverse power curve. It omits temperature feedback, so the estimate cannot substitute for a sustained duty test.

### Separate the two retirement clocks

#### 1. Convert 250 equivalent full cycles per year into resistance growth

$$r=gn/1000$$

$$0.20(250)/1000$$

$$r=0.05\ \mathrm{yr^{-1}}$$

#### 2. Calculate year-eight power

$$P(t)=P_0/(1+rt)$$

$$500/(1+0.05(8))$$

$$P(t)=357.14\ \mathrm{kW}$$

#### 3. Locate the last age meeting 400 kW

$$t_*=(P_0/P_{\rm req}-1)/r$$

$$(500/400-1)/0.05$$

$$t_*=5\ \mathrm{yr}$$

### What to measure

The energy model still gives 634.71 kWh at year eight. Match historic pulse tests by temperature, starting charge and pulse length. Compare the instantaneous voltage drop with the later thermal derating flag. A growing voltage drop with unchanged thermal conditions supports a resistance explanation.

### Operating decision

Plan intervention before the first duty violation. If a process change lowers the peak to 350 kW, repeat both checks for the longer delivery schedule. The previous five-year crossover belongs to a specific service and cycling rate. A different duty changes the ageing forecast too.

## Check your reasoning

### How many equivalent cycles belong in this model?

The historian records 570 MWh AC discharge from a 1 MWh original DC bank.

At 95% constant conversion, the bank released 570/0.95 = 600 MWh DC. Divide by 1 MWh original DC capacity to obtain 600 equivalent cycles. Using AC delivery directly would undercount throughput by 5%.

### Is a fixed 80% retention trigger exactly the energy boundary?

A service requires 600 kWh AC from a bank initially delivering 760 kWh per complete usable swing.

Solve 600/760 = 0.78947. At 80% retention the available 608 kWh leaves 8 kWh of energy margin. Test power separately before accepting even this slightly conservative energy trigger.

### Which annual inspection first shows a power failure if the model holds exactly?

A high-utilization bank reaches the calculated 400 kW threshold at five years.

The growth rate is 0.05 per year. At year five, 500/1.25 = 400 kW, exactly at the threshold. At year six, 500/1.30 = 384.62 kW. Service becomes deficient immediately after year five. Waiting for the year-six inspection would leave a period of noncompliance.

### Will the battery still meet both duty requirements?

Start from case A. Set Equivalent full cycles per year = 220 1/year, Assessment age = 6 year. Both the specified event energy and its power must remain available at the selected age.

### Annual cycling penalty

Equivalent full cycles use original discharged DC capacity. The fit reports fractional loss per thousand cycles.

$$
s=\frac{b\cdot n}{1000}
$$

$$
s\approx \frac{0.04\times 220}{1000}
$$

$$
s\approx 0.0088\,\text{1/year}
$$

### Retained fraction

Add a square-root calendar loss and linear throughput loss. Coefficients are synthetic and do not represent a warranty.

$$
f=1-a\cdot \sqrt{t}-s\cdot t
$$

$$
f\approx 1-0.03\times \sqrt{6}-0.0088\times 6
$$

$$
f\approx 0.87371531
$$

### AC energy at age

A 1,000 kWh original store with 80% operating window and 95% discharge conversion delivers 760 kWh when new.

$$
E_{u}=760\cdot f
$$

$$
E_{u}\approx 760\times 0.87371531
$$

$$
E_{u}\approx 664.02363\,\text{kWh}
$$

### Annual resistance rise

The fractional resistance rise refers to beginning-of-life resistance at a fixed reference state.

$$
r=\frac{g\cdot n}{1000}
$$

$$
r\approx \frac{0.2\times 220}{1000}
$$

$$
r\approx 0.044\,\text{1/year}
$$

### AC power at age

With constant open voltage and fixed cut-off, permissible current scales inversely with resistance. Initial cut-off power is 500 kW AC.

$$
P_{a}=\frac{500}{1+r\cdot t}
$$

$$
P_{a}\approx \frac{500}{1+0.044\times 6}
$$

$$
P_{a}\approx 395.56962\,\text{kW}
$$

AC energy at age = 664.024 kWh. AC power at age = 395.57 kW. The selected test fails. Power falls below 400 kW before the available energy falls below 600 kWh. The event therefore fails at its peak.

### Does the age limit come from energy or from power?

Start from case B. Set Equivalent full cycles per year = 160 1/year, Assessment age = 10 year. Both the specified event energy and its power must remain available at the selected age.

### Annual cycling penalty

Equivalent full cycles use original discharged DC capacity. The fit reports fractional loss per thousand cycles.

$$
s=\frac{b\cdot n}{1000}
$$

$$
s\approx \frac{0.04\times 160}{1000}
$$

$$
s\approx 0.0064\,\text{1/year}
$$

### Retained fraction

Add a square-root calendar loss and linear throughput loss. Coefficients are synthetic and do not represent a warranty.

$$
f=1-a\cdot \sqrt{t}-s\cdot t
$$

$$
f\approx 1-0.03\times \sqrt{10}-0.0064\times 10
$$

$$
f\approx 0.84113167
$$

### AC energy at age

A 1,000 kWh original store with 80% operating window and 95% discharge conversion delivers 760 kWh when new.

$$
E_{u}=760\cdot f
$$

$$
E_{u}\approx 760\times 0.84113167
$$

$$
E_{u}\approx 639.26007\,\text{kWh}
$$

### Annual resistance rise

The fractional resistance rise refers to beginning-of-life resistance at a fixed reference state.

$$
r=\frac{g\cdot n}{1000}
$$

$$
r\approx \frac{0.2\times 160}{1000}
$$

$$
r\approx 0.032\,\text{1/year}
$$

### AC power at age

With constant open voltage and fixed cut-off, permissible current scales inversely with resistance. Initial cut-off power is 500 kW AC.

$$
P_{a}=\frac{500}{1+r\cdot t}
$$

$$
P_{a}\approx \frac{500}{1+0.032\times 10}
$$

$$
P_{a}\approx 378.78788\,\text{kW}
$$

AC energy at age = 639.26 kWh. AC power at age = 378.788 kW. The selected test fails. Resistance growth limits peak output. A capacity test alone would miss this failure.

**Pitfall** · Counting charge and discharge as two equivalent cycles

Use the declared discharge-only counter or the corresponding calibrated two-way convention. Changing conventions changes the slope interpretation.

**Pitfall** · Extrapolating the crossing law indefinitely

Report out-of-range crossings as sensitivity results. Changes of mechanism or a late-life knee can invalidate the smooth fit.

## Practice 1

1.1 · Use case A with Equivalent full cycles per year set to 50 1/year. Keep the other inputs fixed. Find AC power at age (kW).

1.2 · Use case A with Equivalent full cycles per year set to 140 1/year. Keep the other inputs fixed. Find AC power at age (kW).

1.3 · Use case A with Equivalent full cycles per year set to 220 1/year. Keep the other inputs fixed. Find AC power at age (kW).

1.4 · Use case A with Equivalent full cycles per year set to 320 1/year. Keep the other inputs fixed. Find AC power at age (kW).

1.5 · Use case A with Equivalent full cycles per year set to 400 1/year. Keep the other inputs fixed. Find AC power at age (kW).

## Practice 2

2.1 · Use case B with Assessment age set to 1 year. Keep the other inputs fixed. Find AC energy at age (kWh).

2.2 · Use case B with Assessment age set to 4.5 year. Keep the other inputs fixed. Find AC energy at age (kWh).

2.3 · Use case B with Assessment age set to 8.5 year. Keep the other inputs fixed. Find AC energy at age (kWh).

2.4 · Use case B with Assessment age set to 11.5 year. Keep the other inputs fixed. Find AC energy at age (kWh).

2.5 · Use case B with Assessment age set to 15 year. Keep the other inputs fixed. Find AC energy at age (kWh).

## Knowledge check

1. What does a storage-only cohort help isolate?

- A. Elapsed-time loss under specified conditions
- B. The marginal grid emissions factor
- C. The inverter nameplate limit
- D. The voltage cut-off at high current

2. Why can a bank pass an energy test but fail the specified service?

- A. Its equivalent-cycle count must be zero
- B. Higher resistance guarantees more current
- C. Increased resistance can restrict peak current
- D. Calendar loss raises open voltage indefinitely

3. What is true at the first modeled equality crossing?

- A. Both limits must bind at once
- B. The limiting metric has zero spare margin
- C. The whole inventory has vanished
- D. The commercial warranty necessarily expires

4. Which data best distinguish the two calendar laws anchored at ten years?

- A. Repeated observations only at year ten
- B. A single electricity tariff
- C. Independent observations at earlier and later ages
- D. One additional nameplate statement

5. Given Retained fraction = 0.80585978295, find AC energy at age.

- A. 353.6002 kWh
- B. 612.4534 kWh
- C. 760 kWh
- D. 943.0921 kWh

6. Given Annual resistance rise = 0.0288 1/year, Assessment age = 10.5 year, find AC power at age.

- A. 651.2 kW
- B. 498.6323 kW
- C. 716.7431 kW
- D. 383.9066 kW

7. Given Required peak power = 310 kW, Annual resistance rise = 0.0928 1/year, find Power crossover age.

- A. 3.813145 year
- B. 28.15628 year
- C. 0.6129032 year
- D. 6.604561 year

8. Given Equivalent full cycles per year = 390 1/year, Service credited = 2.5 year, find Credited AC throughput.

- A. 926.25 MWh
- B. 370.5 MWh
- C. 1026.316 MWh
- D. 148.2 MWh

## Research extension

Fit the two calendar laws to a public ageing dataset or a clearly identified synthetic experiment. Hold one cycling cohort out of calibration. Compare the first power and energy crossing intervals under both laws and report which additional test would most reduce the decision uncertainty.

## References

- [System Advisor Model · Battery life and replacement models](https://samrepo.nlr.gov/help/battery_life.html)
- [National Laboratory of the Rockies · Battery lifespan research](https://www.nlr.gov/transportation/battery-lifespan)

# EST05 · Flow batteries and hybrid storage

## Should the next dollar buy more stack area or more electrolyte?

- Calculate available electrolyte charge from matched half-circuit inventories.
- Derive stack power from active area, current density and cell voltage.
- Size a secondary store for an isolated peak including conversion and reserve.
- Decide whether a service gap calls for more liquid, active area or a separate buffer.

## Follow both liquids and one electrical circuit

A redox flow battery circulates two electrolyte streams through opposite sides of a cell. A separator permits ionic transport while the external circuit carries electrons. Each stream returns to its own tank. During discharge, oxidation in one half-cell provides electrons consumed by reduction in the other. A shortage of accessible reagent on either side restricts the whole reaction.

One electron counted at the negative electrode is the same charge transferred through the external circuit to the positive electrode. Adding both reagent inventories as independent sources of charge would count the paired reaction twice. Compare accessible electron equivalents on each side and use the smaller amount.

![EST05 · Flow batteries and hybrid storage](EST05_equipment.svg)

Only one side’s transferable charge counts. Increasing both volumes extends inventory. The active area limits stack current at a specified current density. Pumps consume gross output. A second device must deliver the difference between the short peak and net stack output.

## Distinguish volume from accessible chemistry

A tank volume multiplied by active-species concentration gives a chemical inventory. Only the portion swept between permitted states contributes to the proposed cycle. Retaining a margin near each extreme can reduce transport limitations at the cost of less accessible energy. Dead legs and poorly mixed regions can make the effective liquid volume smaller than the geometric volume.

In the symmetric case, both tanks begin balanced. Crossover, unequal capacity fade and differing oxidation states can make those inventories diverge. Additional liquid on the already abundant side then adds no paired charge. Sample both circuits and reconcile chemical state with current integrated over time.

Flow-battery electrolytes are commonly strong acids. They burn skin and eyes. Overcharge or side reactions can release hydrogen, which can explode, or other toxic or flammable gas. Only trained staff may take samples. They follow the safety data sheet and the site procedure, with protective equipment, ventilation and spill containment in place.

![EST05 · Flow batteries and hybrid storage](EST05_detail.svg)

Doubling electrolyte volume does not reduce the independent pulse-power shortfall.

## Translate a cell design to a stack

Current density is current per active cell area. Cells in series carry a common current and contribute additive voltages. Multiplying mean cell voltage by current density and the sum of active areas, counted once per cell, gives stack power. The number of series cells is already embedded in the total area.

The charge inventory uses a different bookkeeping convention. Each series cell consumes part of the total chemical inventory while contributing to stack voltage. Multiplying the total electron equivalents by mean cell voltage gives the same energy as multiplying the charge available to the series circuit by stack voltage. Using total inventory with full stack voltage would exaggerate energy.

![EST05 · Flow batteries and hybrid storage](EST05_study.svg)

Vary Liquid per half-circuit with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. More liquid increases duration in direct proportion to tank volume. The second device still has to supply 66 kW at the peak.

## Charge the pumps to the correct service

Circulation maintains reactant supply and carries heat away. Pump demand depends on flow, viscosity, channel geometry and pressure drop. Increasing flow can reduce concentration polarization but consume more electrical power. A higher measured stack voltage can therefore coexist with lower useful power at the plant meter.

This model holds pump power constant during operation. To deliver 100 kW net with 8 kW of AC pumps the converter must supply 108 kW, requiring 112.5 kW DC at 96% efficiency. At lower output the same pump becomes a larger fraction of useful power. At full output the pumps reduce net power without changing the gross stack discharge time.

![Follow the power to the plant meter](EST05_principle.svg)

**Figure 4 · Follow the power to the plant meter.** The converter delivers 96% of stack power. At 200 kW DC, 8 kW is lost in conversion and the circulation pumps take 8 kW in total. To export 100 kW, the stack must supply (100 + 8) ÷ 0.96 = 112.50 kW DC.

## Separate duration from pulse duty

A sustained deficit calls for enough accessible chemical energy. A short high-power pulse may instead demand more active area or a separate device that can deliver high power promptly. The first step is to allocate the pulse across the devices, including the balance-of-plant demand. Then integrate the portion assigned to the buffer over the event duration.

A 66 kW gap lasting five minutes needs 5.5 kWh delivered. A small device selected only by that energy may be unable to supply 66 kW. Test both ratings and the recharge interval. If the pulse follows a long discharge, repeat the test at the actual electrolyte state and buffer inventory rather than the full-charge conditions used here.

![Separate the stack from the pulse device](EST05_decision.svg)

**Figure 5 · Separate the stack from the pulse device.** Doubling electrolyte volume doubles run time at the same power. It leaves the 66 kW pulse deficit unchanged. Five minutes at 66 kW requires 5.50 kWh delivered, or 7.24 kWh nameplate with an 80% window and 95% conversion.

![Operating map · Duration at stack limit](EST05_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Liquid per half-circuit and vertically for Total active cell area. Require three hours at stack rating and at most 70 kW from a separately sized pulse device. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Symmetric one-electron electrolyte inventories, fixed 1.25 V mean under load and fixed auxiliary demand. Neglect polarization, crossover and standby. Duration, steady delivery and the isolated pulse are separate tests from full charge. Check voltage, flow distribution and transport limits before scaling.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $V$ | Liquid per half-circuit | m³ | volume |
| $A$ | Total active cell area | m² | area |
| $c$ | Active species concentration | mol/L | conc |
| $w$ | Accessible redox fraction | 1 | swing |
| $j$ | Allowable current density | A/m² | density |
| $P_{a}$ | Pump power at the bus | kW | pump |
| $P_{p}$ | Peak load | kW | pulse |
| $N$ | Accessible electron amount | mol | moles |
| $E_{d}$ | Stack-side energy | kWh | capacity |
| $P_{s}$ | Stack power limit | kW | gross |
| $P_{n}$ | Maximum net AC output | kW | net |
| $t_{f}$ | Duration at stack limit | h | full |
| $t_{b}$ | Duration at 100 kW net | h | steady |
| $P_{h}$ | Secondary peak power | kW | assist |
| $E_{h}$ | Secondary AC pulse energy | kWh | burst |
| $E_{hN}$ | Secondary nominal energy floor | kWh | size |
| $A_{+}$ | Extra active area for peak | m² | areaadd |

One mole of electrons carries approximately 96,485 C. Converting coulombs to ampere-hours requires dividing by 3,600 before using the voltage.

$$
N=1000\cdot V\cdot c\cdot w
$$

One electron transfers per active ion. Multiply cubic metres by 1,000 L/m³. Count the limiting half-circuit once.

$$
E_{d}=\frac{N\cdot 96485\cdot 1.25}{3600000}
$$

Use a rounded Faraday constant of 96,485 C/mol and a mean discharge potential of 1.25 V per cell. One kWh equals 3.6 million joules.

$$
P_{s}=\frac{j\cdot A\cdot 1.25}{1000}
$$

Total area sums all active cell faces counted once per cell. At fixed voltage and allowable current density the area sets gross watts.

$$
P_{n}=P_{s}\cdot 0.96-P_{a}
$$

Apply 96% conversion and subtract AC circulation power while discharging.

$$
t_{f}=\frac{E_{d}}{P_{s}}
$$

Discharge at the gross DC limit. Net power stays lower because circulation and conversion consume part of the output.

$$
t_{b}=\frac{E_{d}\cdot 0.96}{100+P_{a}}
$$

A 100 kW service requires 100 kW plus pump draw at converter output. The chosen envelope always supports this service.

$$
P_{h}=\max\left(0,P_{p}-P_{n}\right)
$$

The five-minute event starts with both devices full. The flow system serves all it can before calling on a second store.

$$
E_{h}=\frac{P_{h}\cdot 5}{60}
$$

Multiply residual power by five minutes converted to hours. This is net energy at the load.

$$
E_{hN}=\frac{E_{h}}{0.8\cdot 0.95}
$$

For a separate buffer assume 80% accessible inventory and 95% discharge efficiency. Also check the power rating.

$$
A_{+}=\max\left(0,\frac{\left(P_{p}+P_{a}\right)\cdot 1000}{0.96\cdot j\cdot 1.25}-A\right)
$$

Invert the power equation for required active area, holding circulation constant. This is an alternative to the buffer.

## Derivation

### Count the paired electron transfer

For volume $V$ in cubic metres, concentration $c$ in mol/L, usable swing $w$ and one electron per ion, the available amount is $N=1000Vcw$ mol of electrons. With Faraday constant $F$ in C/mol and mean cell voltage $v$, the electrical work is $NFv$ joules. Divide by $3.6\times10^6$ to obtain kWh.

### Eliminate the series count

Let each of $m$ series cells have area $a$. Then $I=ja$, $V_{stack}=mv$ and $P_{stack}=mvja=vjA$ W for total area $A=ma$. Across a balanced discharge, available series-string charge is $NF/m$. Multiplying by $mv$ recovers $NFv$. Energy is invariant to a bookkeeping change in series grouping.

### Size the two independent constraints

For steady net demand $P_L$ in kW and discharge duration $t$ in hours, require $E_d\ge(P_L+P_a)t/0.96$. Independently require $A\ge1000(P_L+P_a)/(0.96jv)$. A buffer supplying a residual $P_h$ for five minutes must deliver $P_h/12$ kWh AC. Divide by the buffer’s accessible fraction and discharge efficiency to obtain its nominal energy floor.

## Go deeper

### Estimate the minimum liquid circulation

For aggregate active area $A$ at current density $j$, one-electron consumption is $jA/F$ mol/s. In case A, $160000/96485=1.658$ mol/s. Limiting the concentration change in one pass to 0.15 mol/L requires at least 11.06 L/s distributed across the active cells on each side under ideal uniform flow. Maldistribution requires local checks even when total flow passes.

### Close the hydraulic penalty

Two circuits each carrying 0.012 m³/s across 180 kPa with overall electrical-to-hydraulic efficiency 0.60 draw $2(0.012)(180)/0.60=7.2$ kW. Here kPa times m³/s gives kW. If pressure loss scales with flow squared, increasing both flows by 20% raises pump demand by a factor of 1.728 to 12.44 kW. Compare the extra stack power against this 5.24 kW penalty.

### Find the service crossover against a fixed battery

For a conventional reference offering 500 kWh net and 250 kW continuous, its duration at 100 kW is five hours. At the reference concentration and swing, the flow system provides about 40.202 kWh DC per cubic metre on each matched side. Matching five hours requires $5(108)/(0.96\times40.202)=13.99$ m³ per side. That volume matches duration while the original 200 m² stack still misses 250 kW.

## Eight hours of duty requested

Start with two 10 m³ tanks and 200 m² of active area. Compare the continuous 100 kW service with an independent 250 kW pulse.

- Liquid per half-circuit  $V=10\,\text{m³}$
- Total active cell area  $A=200\,\text{m²}$
- Active species concentration  $c=1.5\,\text{mol/L}$
- Accessible redox fraction  $w=0.8$
- Allowable current density  $j=800\,\text{A/m²}$
- Pump power at the bus  $P_{a}=8\,\text{kW}$
- Peak load  $P_{p}=250\,\text{kW}$

### Accessible electron amount

One electron transfers per active ion. Multiply cubic metres by 1,000 L/m³. Count the limiting half-circuit once.

$$
N=1000\cdot V\cdot c\cdot w
$$

$$
N\approx 1000\times 10\times 1.5\times 0.8
$$

$$
N\approx 12000\,\text{mol}
$$

### Stack-side energy

Use a rounded Faraday constant of 96,485 C/mol and a mean discharge potential of 1.25 V per cell. One kWh equals 3.6 million joules.

$$
E_{d}=\frac{N\cdot 96485\cdot 1.25}{3600000}
$$

$$
E_{d}\approx \frac{12000\times 96485\times 1.25}{3600000}
$$

$$
E_{d}\approx 402.02083\,\text{kWh}
$$

### Stack power limit

Total area sums all active cell faces counted once per cell. At fixed voltage and allowable current density the area sets gross watts.

$$
P_{s}=\frac{j\cdot A\cdot 1.25}{1000}
$$

$$
P_{s}\approx \frac{800\times 200\times 1.25}{1000}
$$

$$
P_{s}\approx 200\,\text{kW}
$$

### Maximum net AC output

Apply 96% conversion and subtract AC circulation power while discharging.

$$
P_{n}=P_{s}\cdot 0.96-P_{a}
$$

$$
P_{n}\approx 200\times 0.96-8
$$

$$
P_{n}\approx 184\,\text{kW}
$$

### Duration at stack limit

Discharge at the gross DC limit. Net power stays lower because circulation and conversion consume part of the output.

$$
t_{f}=\frac{E_{d}}{P_{s}}
$$

$$
t_{f}\approx \frac{402.02083}{200}
$$

$$
t_{f}\approx 2.0101042\,\text{h}
$$

### Duration at 100 kW net

A 100 kW service requires 100 kW plus pump draw at converter output. The chosen envelope always supports this service.

$$
t_{b}=\frac{E_{d}\cdot 0.96}{100+P_{a}}
$$

$$
t_{b}\approx \frac{402.02083\times 0.96}{100+8}
$$

$$
t_{b}\approx 3.5735185\,\text{h}
$$

### Secondary peak power

The five-minute event starts with both devices full. The flow system serves all it can before calling on a second store.

$$
P_{h}=\max\left(0,P_{p}-P_{n}\right)
$$

$$
P_{h}\approx \max\left(0,250-184\right)
$$

$$
P_{h}\approx 66\,\text{kW}
$$

### Secondary AC pulse energy

Multiply residual power by five minutes converted to hours. This is net energy at the load.

$$
E_{h}=\frac{P_{h}\cdot 5}{60}
$$

$$
E_{h}\approx \frac{66\times 5}{60}
$$

$$
E_{h}\approx 5.5\,\text{kWh}
$$

### Secondary nominal energy floor

For a separate buffer assume 80% accessible inventory and 95% discharge efficiency. Also check the power rating.

$$
E_{hN}=\frac{E_{h}}{0.8\cdot 0.95}
$$

$$
E_{hN}\approx \frac{5.5}{0.8\times 0.95}
$$

$$
E_{hN}\approx 7.2368421\,\text{kWh}
$$

### Extra active area for peak

Invert the power equation for required active area, holding circulation constant. This is an alternative to the buffer.

$$
A_{+}=\max\left(0,\frac{\left(P_{p}+P_{a}\right)\cdot 1000}{0.96\cdot j\cdot 1.25}-A\right)
$$

$$
A_{+}\approx \max\left(0,\frac{\left(250+8\right)\times 1000}{0.96\times 800\times 1.25}-200\right)
$$

$$
A_{+}\approx 68.75\,\text{m²}
$$

The system supplies 100 kW for only 3.57 h or 184 kW for 2.01 h. The five-minute peak needs a separate 66 kW contribution delivering 5.50 kWh AC.

## Double both tanks

Double each electrolyte volume at unchanged concentration, stack area and assumed circulation power.

- Liquid per half-circuit  $V=20\,\text{m³}$
- Total active cell area  $A=200\,\text{m²}$
- Active species concentration  $c=1.5\,\text{mol/L}$
- Accessible redox fraction  $w=0.8$
- Allowable current density  $j=800\,\text{A/m²}$
- Pump power at the bus  $P_{a}=8\,\text{kW}$
- Peak load  $P_{p}=250\,\text{kW}$

### Accessible electron amount

One electron transfers per active ion. Multiply cubic metres by 1,000 L/m³. Count the limiting half-circuit once.

$$
N=1000\cdot V\cdot c\cdot w
$$

$$
N\approx 1000\times 20\times 1.5\times 0.8
$$

$$
N\approx 24000\,\text{mol}
$$

### Stack-side energy

Use a rounded Faraday constant of 96,485 C/mol and a mean discharge potential of 1.25 V per cell. One kWh equals 3.6 million joules.

$$
E_{d}=\frac{N\cdot 96485\cdot 1.25}{3600000}
$$

$$
E_{d}\approx \frac{24000\times 96485\times 1.25}{3600000}
$$

$$
E_{d}\approx 804.04167\,\text{kWh}
$$

### Stack power limit

Total area sums all active cell faces counted once per cell. At fixed voltage and allowable current density the area sets gross watts.

$$
P_{s}=\frac{j\cdot A\cdot 1.25}{1000}
$$

$$
P_{s}\approx \frac{800\times 200\times 1.25}{1000}
$$

$$
P_{s}\approx 200\,\text{kW}
$$

### Maximum net AC output

Apply 96% conversion and subtract AC circulation power while discharging.

$$
P_{n}=P_{s}\cdot 0.96-P_{a}
$$

$$
P_{n}\approx 200\times 0.96-8
$$

$$
P_{n}\approx 184\,\text{kW}
$$

### Duration at stack limit

Discharge at the gross DC limit. Net power stays lower because circulation and conversion consume part of the output.

$$
t_{f}=\frac{E_{d}}{P_{s}}
$$

$$
t_{f}\approx \frac{804.04167}{200}
$$

$$
t_{f}\approx 4.0202083\,\text{h}
$$

### Duration at 100 kW net

A 100 kW service requires 100 kW plus pump draw at converter output. The chosen envelope always supports this service.

$$
t_{b}=\frac{E_{d}\cdot 0.96}{100+P_{a}}
$$

$$
t_{b}\approx \frac{804.04167\times 0.96}{100+8}
$$

$$
t_{b}\approx 7.147037\,\text{h}
$$

### Secondary peak power

The five-minute event starts with both devices full. The flow system serves all it can before calling on a second store.

$$
P_{h}=\max\left(0,P_{p}-P_{n}\right)
$$

$$
P_{h}\approx \max\left(0,250-184\right)
$$

$$
P_{h}\approx 66\,\text{kW}
$$

### Secondary AC pulse energy

Multiply residual power by five minutes converted to hours. This is net energy at the load.

$$
E_{h}=\frac{P_{h}\cdot 5}{60}
$$

$$
E_{h}\approx \frac{66\times 5}{60}
$$

$$
E_{h}\approx 5.5\,\text{kWh}
$$

### Secondary nominal energy floor

For a separate buffer assume 80% accessible inventory and 95% discharge efficiency. Also check the power rating.

$$
E_{hN}=\frac{E_{h}}{0.8\cdot 0.95}
$$

$$
E_{hN}\approx \frac{5.5}{0.8\times 0.95}
$$

$$
E_{hN}\approx 7.2368421\,\text{kWh}
$$

### Extra active area for peak

Invert the power equation for required active area, holding circulation constant. This is an alternative to the buffer.

$$
A_{+}=\max\left(0,\frac{\left(P_{p}+P_{a}\right)\cdot 1000}{0.96\cdot j\cdot 1.25}-A\right)
$$

$$
A_{+}\approx \max\left(0,\frac{\left(250+8\right)\times 1000}{0.96\times 800\times 1.25}-200\right)
$$

$$
A_{+}\approx 68.75\,\text{m²}
$$

Steady duration rises to 7.15 h and still misses eight hours. Peak support remains 66 kW. Even more liquid cannot remove that power gap. About 68.75 m² of added area would close it under the fixed-pump assumption.

## Lab

Relate concentration and conversion to stored charge. Derive stack power from voltage and current. Simulate pump loads and assign a short pulse to a second device.

Require three hours at stack rating and at most 70 kW from a separately sized pulse device.

A net power–duration map and the crossover against a conventional battery.

## Plant Reality

### Why doubling electrolyte leaves a five-minute shortfall

A flow battery has enough liquid for hours of operation. A process line asks for 250 kW for five minutes and import rises immediately. The stack is already at its current-density limit. More electrolyte increases the amount of charge that can pass before depletion. The active area determines how much current can pass at once.

### Physical mechanism

Pump demand further separates gross stack power from useful output. Increasing circulation can reduce concentration polarization, yet the pump then draws more of the output. The relevant test is the change in net AC export at matched electrolyte state and temperature.

### Size the missing pulse at the plant bus

#### 1. Convert 200 kW from the stack and deduct both pumps together

$$P_{\rm net}=\eta P_{\rm stack}-P_{\rm pump}$$

$$0.96(200)-8$$

$$P_{\rm net}=184\ \mathrm{kW}$$

#### 2. Find the fast device’s minimum AC power

$$P_b=P_{\rm peak}-P_{\rm net}$$

$$250-184$$

$$P_b=66\ \mathrm{kW}$$

#### 3. Integrate over five minutes

$$E_b=P_b t$$

$$66(5/60)$$

$$E_b=5.50\ \mathrm{kWh}$$

### What to measure

Trend stack current, DC voltage, pump electricity, flow and pressure drop. At matched current, a falling voltage accompanied by rising differential pressure suggests a circulation restriction worth investigating. Stable DC output with falling AC delivery points downstream to conversion losses or auxiliaries.

### Operating decision

The buffer must meet both 66 kW and 5.50 kWh at its AC terminals. Allow for its own reserve and conversion losses when specifying nameplate energy. Check the shortest interval between pulses. A small buffer that cannot recharge in that interval will fail even while the main tanks remain nearly full.

## Check your reasoning

### How much DC energy can the pair deliver at a mean 1.25 V?

The accessible electron inventories of two tanks are 12,000 and 10,000 mol.

The smaller amount is 10,000 mol. Multiply by 96,485 C/mol and 1.25 J/C. Dividing by 3.6 million yields 335.02 kWh. Investigate the imbalance before expanding the larger tank.

### Are two 20 m³ tanks sufficient at the reference chemistry?

An eight-hour contract requires 100 kW net, and pumps draw 8 kW.

The gross requirement is 8 × 108/0.96 = 900 kWh DC. Two matched 20 m³ tanks provide 804.04 kWh. The difference is 95.96 kWh. Divide 900 by 40.202 to obtain about 22.39 m³ per side before allowing for dead volume.

### Does it cover a five-minute 250 kW pulse?

A buffer rated 20 kWh nominal and 50 kW net backs the reference stack.

The residual power is 250 − 184 = 66 kW, and energy is 5.5 kWh AC. The buffer offers 20 × 0.8 × 0.95 = 15.2 kWh AC but only 50 kW. A 16 kW shortfall remains throughout the pulse.

### Is the pulse device large enough even with a larger inventory?

Start from case A. Set Liquid per half-circuit = 16 m³, Total active cell area = 180 m². Require three hours at stack rating and at most 70 kW from a separately sized pulse device.

### Accessible electron amount

One electron transfers per active ion. Multiply cubic metres by 1,000 L/m³. Count the limiting half-circuit once.

$$
N=1000\cdot V\cdot c\cdot w
$$

$$
N\approx 1000\times 16\times 1.5\times 0.8
$$

$$
N\approx 19200\,\text{mol}
$$

### Stack-side energy

Use a rounded Faraday constant of 96,485 C/mol and a mean discharge potential of 1.25 V per cell. One kWh equals 3.6 million joules.

$$
E_{d}=\frac{N\cdot 96485\cdot 1.25}{3600000}
$$

$$
E_{d}\approx \frac{19200\times 96485\times 1.25}{3600000}
$$

$$
E_{d}\approx 643.23333\,\text{kWh}
$$

### Stack power limit

Total area sums all active cell faces counted once per cell. At fixed voltage and allowable current density the area sets gross watts.

$$
P_{s}=\frac{j\cdot A\cdot 1.25}{1000}
$$

$$
P_{s}\approx \frac{800\times 180\times 1.25}{1000}
$$

$$
P_{s}\approx 180\,\text{kW}
$$

### Maximum net AC output

Apply 96% conversion and subtract AC circulation power while discharging.

$$
P_{n}=P_{s}\cdot 0.96-P_{a}
$$

$$
P_{n}\approx 180\times 0.96-8
$$

$$
P_{n}\approx 164.8\,\text{kW}
$$

### Duration at stack limit

Discharge at the gross DC limit. Net power stays lower because circulation and conversion consume part of the output.

$$
t_{f}=\frac{E_{d}}{P_{s}}
$$

$$
t_{f}\approx \frac{643.23333}{180}
$$

$$
t_{f}\approx 3.5735185\,\text{h}
$$

### Secondary peak power

The five-minute event starts with both devices full. The flow system serves all it can before calling on a second store.

$$
P_{h}=\max\left(0,P_{p}-P_{n}\right)
$$

$$
P_{h}\approx \max\left(0,250-164.8\right)
$$

$$
P_{h}\approx 85.2\,\text{kW}
$$

Duration at stack limit = 3.57352 h. Secondary peak power = 85.2 kW. The selected test fails. The extra liquid solves duration but not the 85.2 kW pulse requirement. The 70 kW device leaves 15.2 kW uncovered.

### Will more area still leave three hours of discharge?

Start from case B. Set Liquid per half-circuit = 18 m³, Total active cell area = 220 m². Require three hours at stack rating and at most 70 kW from a separately sized pulse device.

### Accessible electron amount

One electron transfers per active ion. Multiply cubic metres by 1,000 L/m³. Count the limiting half-circuit once.

$$
N=1000\cdot V\cdot c\cdot w
$$

$$
N\approx 1000\times 18\times 1.5\times 0.8
$$

$$
N\approx 21600\,\text{mol}
$$

### Stack-side energy

Use a rounded Faraday constant of 96,485 C/mol and a mean discharge potential of 1.25 V per cell. One kWh equals 3.6 million joules.

$$
E_{d}=\frac{N\cdot 96485\cdot 1.25}{3600000}
$$

$$
E_{d}\approx \frac{21600\times 96485\times 1.25}{3600000}
$$

$$
E_{d}\approx 723.6375\,\text{kWh}
$$

### Stack power limit

Total area sums all active cell faces counted once per cell. At fixed voltage and allowable current density the area sets gross watts.

$$
P_{s}=\frac{j\cdot A\cdot 1.25}{1000}
$$

$$
P_{s}\approx \frac{800\times 220\times 1.25}{1000}
$$

$$
P_{s}\approx 220\,\text{kW}
$$

### Maximum net AC output

Apply 96% conversion and subtract AC circulation power while discharging.

$$
P_{n}=P_{s}\cdot 0.96-P_{a}
$$

$$
P_{n}\approx 220\times 0.96-8
$$

$$
P_{n}\approx 203.2\,\text{kW}
$$

### Duration at stack limit

Discharge at the gross DC limit. Net power stays lower because circulation and conversion consume part of the output.

$$
t_{f}=\frac{E_{d}}{P_{s}}
$$

$$
t_{f}\approx \frac{723.6375}{220}
$$

$$
t_{f}\approx 3.2892614\,\text{h}
$$

### Secondary peak power

The five-minute event starts with both devices full. The flow system serves all it can before calling on a second store.

$$
P_{h}=\max\left(0,P_{p}-P_{n}\right)
$$

$$
P_{h}\approx \max\left(0,250-203.2\right)
$$

$$
P_{h}\approx 46.8\,\text{kW}
$$

Duration at stack limit = 3.28926 h. Secondary peak power = 46.8 kW. The selected test passes. The larger stack draws inventory faster, but the tank still clears three hours and the short pulse fits the auxiliary rating.

**Pitfall** · Adding both electrolyte inventories

Pair electron equivalents across the separator. The limiting side determines the shared external charge.

**Pitfall** · Counting stack area twice

When total active area already sums all cells, multiply by the mean cell voltage. A second multiplication by series count duplicates the voltage contribution.

## Practice 1

1.1 · Use case A with Liquid per half-circuit set to 4 m³. Keep the other inputs fixed. Find Duration at stack limit (h).

1.2 · Use case A with Liquid per half-circuit set to 11 m³. Keep the other inputs fixed. Find Duration at stack limit (h).

1.3 · Use case A with Liquid per half-circuit set to 17 m³. Keep the other inputs fixed. Find Duration at stack limit (h).

1.4 · Use case A with Liquid per half-circuit set to 24 m³. Keep the other inputs fixed. Find Duration at stack limit (h).

1.5 · Use case A with Liquid per half-circuit set to 30 m³. Keep the other inputs fixed. Find Duration at stack limit (h).

## Practice 2

2.1 · Use case B with Total active cell area set to 150 m². Keep the other inputs fixed. Find Maximum net AC output (kW).

2.2 · Use case B with Total active cell area set to 185 m². Keep the other inputs fixed. Find Maximum net AC output (kW).

2.3 · Use case B with Total active cell area set to 225 m². Keep the other inputs fixed. Find Maximum net AC output (kW).

2.4 · Use case B with Total active cell area set to 265 m². Keep the other inputs fixed. Find Maximum net AC output (kW).

2.5 · Use case B with Total active cell area set to 300 m². Keep the other inputs fixed. Find Maximum net AC output (kW).

## Knowledge check

1. What directly increases accessible energy at unchanged stack size in this model?

- A. Additional inactive channel area
- B. A larger pump motor nameplate
- C. A higher inverter apparent rating alone
- D. More balanced active electrolyte inventory

2. Which measurement best exposes a circulation penalty?

- A. Tank shell circumference
- B. Simultaneous stack output and net AC delivery with converter losses known
- C. Nameplate electrolyte volume
- D. Ambient pressure alone

3. What constrains a high-power pulse when chemical inventory is ample?

- A. The sum of both tank volumes alone
- B. The previous annual operating hours
- C. The stack and converter power path
- D. The storage building area

4. Why does fixed pumping penalize low output proportionally more?

- A. The same auxiliary draw consumes a greater fraction of gross output
- B. The available chemical inventory necessarily doubles
- C. Cell voltage becomes independent of chemistry
- D. Pump efficiency always reaches unity at low load

5. Given Accessible electron amount = 12920 mol, find Stack-side energy.

- A. 749.7051 kWh
- B. 432.8424 kWh
- C. 277.0192 kWh
- D. 249.9017 kWh

6. Given Stack-side energy = 327.14445312 kWh, Pump power at the bus = 8 kW, find Duration at 100 kW net.

- A. 1.678906 h
- B. 3.155328 h
- C. 3.413681 h
- D. 2.907951 h

7. Given Secondary peak power = 12.12 kW, find Secondary AC pulse energy.

- A. 1.01 kWh
- B. 0.0404 kWh
- C. 0.5831238 kWh
- D. 0.08333333 kWh

8. Given Stack-side energy = 820.1225 kWh, Stack power limit = 369.75 kW, find Duration at stack limit.

- A. 2.016405 h
- B. 1.280589 h
- C. 2.218046 h
- D. 3.841768 h

## Research extension

Build a matched-duration comparison against a conventional battery using measured pump curves and a polarization curve. Sweep pulse frequency and recharge interval. Plot the smallest stack area and per-side liquid volume that meet the same net duty, with any secondary device counted explicitly.

## References

- [US Department of Energy · Flow batteries technology strategy assessment](https://www.energy.gov/documents/flow-batteries-technology-strategy-assessment-508)
- [Pacific Northwest National Laboratory · Storage cost and performance characterization](https://www.energy.gov/sites/prod/files/2019/07/f65/Storage%20Cost%20and%20Performance%20Characterization%20Report_Final.pdf)

# EST06 · Sensible heat and stratified tanks

## When is a hot tank functionally empty?

- Reconcile hot-layer volume and temperature with the tank’s mean enthalpy.
- Predict the first temperature failure for mixed and displacement draws.
- Distinguish total stored heat from heat delivered above a service threshold.
- Plan probe heights and a layer-refinement test to locate a thermocline and detect numerical mixing.

## Define empty from the process side

A wash line draws hot water from the upper nozzle of a tank and returns cooler water to the bottom. Product quality requires a minimum supply temperature. When the upper nozzle falls below that limit the tank is functionally empty for this service even though it may still contain substantial heat above the return temperature.

Assign the cutoff at a physical point. A process-side requirement of 65 °C across an exchanger with a 5 K minimum hot-end approach requires at least 70 °C water at the exchanger inlet. A tank outlet thermometer reading 68 °C might pass a direct-use test and fail that indirect service. Include any distribution temperature loss in the boundary.

![EST06 · Sensible heat and stratified tanks](EST06_equipment.svg)

Hot supply leaves at the top. Cool return water enters at the base, moving the interface upward. Heat must reach the user above a minimum supply temperature. Monitor the top outlet. Rapid internal mixing spreads the returning cold water across the whole stored volume.

## Locate the thermocline

Over the ordinary hot-water range used here, hotter water is less dense than cooler water. A warm layer above a cooler layer is gravitationally stable. The finite transition between them is the thermocline. Inlet momentum, wall cooling and diffusion can broaden it. A bottom return jet can entrain hotter liquid even when the bulk density structure remains stable.

In a vertical vessel with uniform cross-section, a sharp interface at 40% of vessel height leaves 60% of the volume hot. With no mixing, drawing out the top while replacing an equal volume at the bottom moves the interface upward. A top probe indicates delivery quality but can give little warning of how much time remains before breakthrough.

![EST06 · Sensible heat and stratified tanks](EST06_detail.svg)

Equal mean temperature can conceal unequal duration under displacement flow.

## Use an enthalpy reference that matches the return

Take the return temperature as the zero of useful sensible inventory. Equal water density and heat capacity make the initial excess energy proportional to hot fraction times temperature lift. A 60% layer 50 K above return carries the same heat as the whole vessel 30 K above return. Mixing the first vessel into the second conserves energy in an adiabatic tank.

Even at equal energy, quality differs. Only the hotter layer can support a duty above the mixed temperature. A heat pump or auxiliary trim heater could upgrade lower-temperature heat, but the required work or fuel must enter the comparison. Do not silently count upgraded service as direct tank output.

![EST06 · Sensible heat and stratified tanks](EST06_study.svg)

Vary Hot-layer temperature with the remaining inputs fixed at A or B. Markers show the two specified cases. Hotter water raises the mixed supply temperature in both tanks. With a 60% hot layer, useful mixed heat stays at zero until the hot layer reaches about 84 °C.

## Account for standby before drawdown

The model assumes each layer loses heat to a surrounding medium at the return temperature with a common decay coefficient. Equal decay of temperature excess preserves the equal-energy comparison. A cold layer initially at return remains there. This special boundary avoids introducing a third layer temperature in the screening model.

In a real plant, ambient may be cooler than the return. Surfaces adjacent to the hot layer can have different area per unit volume from surfaces adjacent to the lower layer. Estimate layer losses from a no-flow cooling record. If the mass-weighted energy falls correctly but the outlet history fails, investigate sensor position and internal mixing separately.

![Equal stored heat can hide a hotter outlet](EST06_principle.svg)

**Figure 4 · Equal stored heat can hide a hotter outlet.** After five idle hours, each 50 m³ tank contains 1,656.7 kWh above the 40 °C return. The average temperature is 68.54 °C in both. A top probe distinguishes a concentrated hot layer from a uniform inventory.

## Compare two drawdown limits

In ideal displacement the top stream remains at the hot temperature until the interface reaches the outlet. In perfect mixing every small draw is replaced and instantly shared throughout the vessel. The outgoing temperature then decays continuously. Stop crediting heat at the threshold in either case. A finite-layer model can resolve a gradual fall without assuming the tank is uniform.

At fixed flow, a hotter outlet also delivers greater thermal power. A shorter period of hotter service may contain the same energy as a longer period near the threshold. Compare duration together with kW and temperature. If a blending valve reduces tank flow to hold a fixed process temperature, recompute the displacement time using the withdrawal from the tank.

The minimum supply temperature protects the product, not people. Water at 65 °C scalds skin within seconds, and the 87.56 °C outlet is more dangerous still. Wherever people can touch the water, a tempering valve with a high-temperature limit is needed. A qualified person must select and test it.

![Time above the 65 °C outlet limit](EST06_decision.svg)

**Figure 5 · Time above the 65 °C outlet limit.** Follow case A at 10 m³/h. Displacement delivers the 30 m³ upper layer first. Perfect mixing immediately dilutes the outlet and reaches 65 °C after 0.662 h. The dashed line marks the user’s cutoff.

![Operating map · Mixed initial supply](EST06_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Hot-layer temperature and vertically for Initial hot fraction. The fully mixed tank must start above or at the minimum supply temperature. Passing does not establish duration. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Two limiting draw modes start from the same stored enthalpy. The cool layer and surroundings equal return temperature. Standby decays each layer equally. Draw is adiabatic, at fixed flow, with no blending or exchanger approach. For negative hot-layer margin the modeled displacement stream is off specification throughout.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $T_{h}$ | Hot-layer temperature | °C | hot |
| $f$ | Initial hot fraction | 1 | fraction |
| $V$ | Water volume | m³ | volume |
| $T_{r}$ | Return temperature | °C | returnt |
| $T_{m}$ | Minimum supply | °C | minimum |
| $\lambda$ | Standby decay coefficient | 1/h | rate |
| $t_{s}$ | Standby duration | h | time |
| $F$ | Volumetric draw | m³/h | flow |
| $C$ | Volume heat capacity | kWh/(m³ K) | constant |
| $L$ | Hot-layer lift after idle | K | lift |
| $T_{b}$ | Mixed initial supply | °C | mean |
| $E$ | Heat above return | kWh | total |
| $M$ | Hot-layer supply margin | K | margin |
| $t_{p}$ | Displacement interval | h | period |
| $P_{p}$ | Hot-layer thermal rate | kW | power |
| $E_{m}$ | Qualified mixed heat | kWh | usable |
| $t_{m}$ | Qualified mixed duration | h | duration |
| $V_{p}$ | Volume for three-hour displacement | m³ | target |

Water mass times specific heat and kelvins gives kJ. Dividing by 3,600 gives kWh. A volume divided by volumetric flow gives hours.

$$
C=\frac{1000\cdot 4.18}{3600}
$$

Use 1,000 kg/m³ and 4.18 kJ/(kg K) for water. Divide kJ by 3,600 to obtain kWh.

$$
L=\left(T_{h}-T_{r}\right)\cdot \exp\left((-\lambda)\cdot t_{s}\right)
$$

Assume a surrounding medium at the return temperature. The standby law acts on excess temperature in each layer.

$$
T_{b}=T_{r}+f\cdot L
$$

Perfect mixing conserves total enthalpy, diluting the hot inventory with water at return temperature.

$$
E=C\cdot V\cdot f\cdot L
$$

Both draw models start with exactly this same heat content relative to the return.

$$
M=T_{r}+L-T_{m}
$$

A negative value disqualifies even the undiluted outlet. Do not credit any displacement service then.

$$
t_{p}=\frac{f\cdot V}{F}
$$

This is the time until the ideal sharp interface reaches the outlet, whether or not the water meets specification.

$$
P_{p}=C\cdot F\cdot L
$$

The top stream carries this heat rate above return while the ideal interface remains below the outlet.

$$
E_{m}=C\cdot V\cdot \max\left(0,T_{b}-T_{m}\right)
$$

Stop an otherwise adiabatic mixed draw at the supply threshold. A tank already below the threshold yields no qualified service.

$$
t_{m}=\frac{V}{F}\cdot \max\left(0,\ln\left(\frac{T_{b}-T_{r}}{T_{m}-T_{r}}\right)\right)
$$

Solve the mixed-tank exponential response for time to the threshold. Below the threshold, credit zero.

$$
V_{p}=\frac{3\cdot F}{f}
$$

This hydraulic requirement covers a three-hour draw only if the hot-layer margin is nonnegative. More volume cannot correct a temperature deficit.

## Derivation

### Relate standby loss to the layer state

For layer heat capacity $C_i$ in kWh/K and loss conductance $U_i A_i$ in kW/K, $C_i dT_i/dt=-U_i A_i(T_i-T_r)$. Divide through by capacity and integrate for a constant return reference. The lift becomes $(T_h-T_r)\exp(-\lambda t_s)$, where $\lambda=U_i A_i/C_i$ in inverse hours. The mixed lift is the hot fraction times this retained lift.

### Solve the mixed tank balance

During adiabatic draw, fluid entering at $T_r$ replaces a stream leaving at $T$. The excess enthalpy balance reduces to $V dT/dt=-F(T-T_r)$. Integration gives $T-T_r=(T_b-T_r)\exp(-Ft/V)$. Set $T=T_m$ and solve for the crossing. The delivered heat before crossing is $CV(T_b-T_m)$ when the start exceeds the threshold, and zero otherwise.

### Check the displacement limit independently

The sharp hot volume falls as $V_h(t)=fV-Ft$. At breakthrough $t_p=fV/F$. The thermal rate before breakthrough is $P_p=CFL$. Their product is $CVfL$, exactly the starting excess heat. This becomes qualified output only when $T_r+L\ge T_m$. If the temperature fails, adding volume alone cannot qualify the stream.

## Go deeper

### Build a finite-layer energy balance

Number equal-volume layers from bottom to top. For $N$ layers of volume $V/N$, the upstream draw model gives $dT_i/dt=(NF/V)(T_{i-1}-T_i)$ with $T_0=T_r$. Summing over all layers cancels every internal transfer, leaving only inlet and outlet enthalpy. Add equal and opposite interlayer conduction terms if needed. Sum layer energy before and after each step to detect sign errors.

### Separate numerical mixing from physical mixing

An explicit upstream update weights the incoming layer by $\alpha=NF\Delta t/V$. To keep nonnegative interpolation weights require $\alpha\le1$. At 50 m³, 10 m³/h and 20 layers, the step must be no more than 0.25 h. With 40 layers it falls to 0.125 h. Compare outlet crossing times at fixed Courant number. A diffusing front that narrows under refinement points to numerical mixing.

### Bound remaining service with a sensor ladder

For a uniform 10 m vessel, a cool measurement at 7 m and a hot measurement at 8 m bracket an ideal sharp interface. The hot fraction lies between 0.20 and 0.30. At 50 m³ and 10 m³/h the interval of remaining service is 1.0–1.5 h, provided the hot water passes the supply test. Probe uncertainty near the cutoff widens this range.

## Preserved thermocline

A 50 m³ tank contains a 90 °C top layer over 40 °C return water. The top layer occupies 60% of the volume. Hold for five hours, then draw 10 m³/h.

- Hot-layer temperature  $T_{h}=90\,\text{°C}$
- Initial hot fraction  $f=0.6$
- Water volume  $V=50\,\text{m³}$
- Return temperature  $T_{r}=40\,\text{°C}$
- Minimum supply  $T_{m}=65\,\text{°C}$
- Standby decay coefficient  $\lambda=0.01\,\text{1/h}$
- Standby duration  $t_{s}=5\,\text{h}$
- Volumetric draw  $F=10\,\text{m³/h}$

### Volume heat capacity

Use 1,000 kg/m³ and 4.18 kJ/(kg K) for water. Divide kJ by 3,600 to obtain kWh.

$$
C=\frac{1000\cdot 4.18}{3600}
$$

$$
C\approx \frac{1000\times 4.18}{3600}
$$

$$
C\approx 1.1611111\,\text{kWh/(m³ K)}
$$

### Hot-layer lift after idle

Assume a surrounding medium at the return temperature. The standby law acts on excess temperature in each layer.

$$
L=\left(T_{h}-T_{r}\right)\cdot \exp\left((-\lambda)\cdot t_{s}\right)
$$

$$
L\approx \left(90-40\right)\times \exp\left((-0.01)\times 5\right)
$$

$$
L\approx 47.561471\,\text{K}
$$

### Mixed initial supply

Perfect mixing conserves total enthalpy, diluting the hot inventory with water at return temperature.

$$
T_{b}=T_{r}+f\cdot L
$$

$$
T_{b}\approx 40+0.6\times 47.561471
$$

$$
T_{b}\approx 68.536883\,\text{°C}
$$

### Heat above return

Both draw models start with exactly this same heat content relative to the return.

$$
E=C\cdot V\cdot f\cdot L
$$

$$
E\approx 1.1611111\times 50\times 0.6\times 47.561471
$$

$$
E\approx 1656.7246\,\text{kWh}
$$

### Hot-layer supply margin

A negative value disqualifies even the undiluted outlet. Do not credit any displacement service then.

$$
M=T_{r}+L-T_{m}
$$

$$
M\approx 40+47.561471-65
$$

$$
M\approx 22.561471\,\text{K}
$$

### Displacement interval

This is the time until the ideal sharp interface reaches the outlet, whether or not the water meets specification.

$$
t_{p}=\frac{f\cdot V}{F}
$$

$$
t_{p}\approx \frac{0.6\times 50}{10}
$$

$$
t_{p}\approx 3\,\text{h}
$$

### Hot-layer thermal rate

The top stream carries this heat rate above return while the ideal interface remains below the outlet.

$$
P_{p}=C\cdot F\cdot L
$$

$$
P_{p}\approx 1.1611111\times 10\times 47.561471
$$

$$
P_{p}\approx 552.24153\,\text{kW}
$$

### Qualified mixed heat

Stop an otherwise adiabatic mixed draw at the supply threshold. A tank already below the threshold yields no qualified service.

$$
E_{m}=C\cdot V\cdot \max\left(0,T_{b}-T_{m}\right)
$$

$$
E_{m}\approx 1.1611111\times 50\times \max\left(0,68.536883-65\right)
$$

$$
E_{m}\approx 205.33569\,\text{kWh}
$$

### Qualified mixed duration

Solve the mixed-tank exponential response for time to the threshold. Below the threshold, credit zero.

$$
t_{m}=\frac{V}{F}\cdot \max\left(0,\ln\left(\frac{T_{b}-T_{r}}{T_{m}-T_{r}}\right)\right)
$$

$$
t_{m}\approx \frac{50}{10}\times \max\left(0,\ln\left(\frac{68.536883-40}{65-40}\right)\right)
$$

$$
t_{m}\approx 0.66160778\,\text{h}
$$

### Volume for three-hour displacement

This hydraulic requirement covers a three-hour draw only if the hot-layer margin is nonnegative. More volume cannot correct a temperature deficit.

$$
V_{p}=\frac{3\cdot F}{f}
$$

$$
V_{p}\approx \frac{3\times 10}{0.6}
$$

$$
V_{p}\approx 50\,\text{m³}
$$

The ideal outlet starts at 87.56 °C and lasts three hours before breakthrough. The perfectly mixed limit starts at 68.54 °C and crosses 65 °C after only 0.662 h. Protect the density interface.

## Same enthalpy, lower grade

Fill all 50 m³ uniformly to 70 °C instead. Keep standby, return, threshold and draw conditions unchanged. Compare ideal displacement separately from continuous mixing.

- Hot-layer temperature  $T_{h}=70\,\text{°C}$
- Initial hot fraction  $f=1$
- Water volume  $V=50\,\text{m³}$
- Return temperature  $T_{r}=40\,\text{°C}$
- Minimum supply  $T_{m}=65\,\text{°C}$
- Standby decay coefficient  $\lambda=0.01\,\text{1/h}$
- Standby duration  $t_{s}=5\,\text{h}$
- Volumetric draw  $F=10\,\text{m³/h}$

### Volume heat capacity

Use 1,000 kg/m³ and 4.18 kJ/(kg K) for water. Divide kJ by 3,600 to obtain kWh.

$$
C=\frac{1000\cdot 4.18}{3600}
$$

$$
C\approx \frac{1000\times 4.18}{3600}
$$

$$
C\approx 1.1611111\,\text{kWh/(m³ K)}
$$

### Hot-layer lift after idle

Assume a surrounding medium at the return temperature. The standby law acts on excess temperature in each layer.

$$
L=\left(T_{h}-T_{r}\right)\cdot \exp\left((-\lambda)\cdot t_{s}\right)
$$

$$
L\approx \left(70-40\right)\times \exp\left((-0.01)\times 5\right)
$$

$$
L\approx 28.536883\,\text{K}
$$

### Mixed initial supply

Perfect mixing conserves total enthalpy, diluting the hot inventory with water at return temperature.

$$
T_{b}=T_{r}+f\cdot L
$$

$$
T_{b}\approx 40+1\times 28.536883
$$

$$
T_{b}\approx 68.536883\,\text{°C}
$$

### Heat above return

Both draw models start with exactly this same heat content relative to the return.

$$
E=C\cdot V\cdot f\cdot L
$$

$$
E\approx 1.1611111\times 50\times 1\times 28.536883
$$

$$
E\approx 1656.7246\,\text{kWh}
$$

### Hot-layer supply margin

A negative value disqualifies even the undiluted outlet. Do not credit any displacement service then.

$$
M=T_{r}+L-T_{m}
$$

$$
M\approx 40+28.536883-65
$$

$$
M\approx 3.5368827\,\text{K}
$$

### Displacement interval

This is the time until the ideal sharp interface reaches the outlet, whether or not the water meets specification.

$$
t_{p}=\frac{f\cdot V}{F}
$$

$$
t_{p}\approx \frac{1\times 50}{10}
$$

$$
t_{p}\approx 5\,\text{h}
$$

### Hot-layer thermal rate

The top stream carries this heat rate above return while the ideal interface remains below the outlet.

$$
P_{p}=C\cdot F\cdot L
$$

$$
P_{p}\approx 1.1611111\times 10\times 28.536883
$$

$$
P_{p}\approx 331.34492\,\text{kW}
$$

### Qualified mixed heat

Stop an otherwise adiabatic mixed draw at the supply threshold. A tank already below the threshold yields no qualified service.

$$
E_{m}=C\cdot V\cdot \max\left(0,T_{b}-T_{m}\right)
$$

$$
E_{m}\approx 1.1611111\times 50\times \max\left(0,68.536883-65\right)
$$

$$
E_{m}\approx 205.33569\,\text{kWh}
$$

### Qualified mixed duration

Solve the mixed-tank exponential response for time to the threshold. Below the threshold, credit zero.

$$
t_{m}=\frac{V}{F}\cdot \max\left(0,\ln\left(\frac{T_{b}-T_{r}}{T_{m}-T_{r}}\right)\right)
$$

$$
t_{m}\approx \frac{50}{10}\times \max\left(0,\ln\left(\frac{68.536883-40}{65-40}\right)\right)
$$

$$
t_{m}\approx 0.66160778\,\text{h}
$$

### Volume for three-hour displacement

This hydraulic requirement covers a three-hour draw only if the hot-layer margin is nonnegative. More volume cannot correct a temperature deficit.

$$
V_{p}=\frac{3\cdot F}{f}
$$

$$
V_{p}\approx \frac{3\times 10}{1}
$$

$$
V_{p}\approx 30\,\text{m³}
$$

The same 1,656.72 kWh remains above return after standby. Ideal displacement now delivers 68.54 °C for five hours at lower power. The mixed limit is identical to case A. Raising the threshold to 75 °C would reject even this displacement stream.

## Lab

Compare displacement flow with complete mixing after an idle hold. Vary the hot fraction, temperature, flow and heat losses. Extend the model to more layers in your analysis.

The fully mixed tank must start above or at the minimum supply temperature. Passing does not establish duration.

Usable heat above the process threshold, tank volume and sensitivity to layer count.

## Plant Reality

### The tank is hot, but the wash line runs cold

A wash line needs water at or above 65 °C. Both tanks hold 50 m³ and show a volume-weighted mean of 68.54 °C after standby. One plant receives hot water for three hours. The other loses temperature in less than an hour. Both energy balances can be correct.

### Physical mechanism

With displacement flow, cold return stays below the hot layer. The outlet samples that layer until the interface arrives. In a well-mixed vessel each litre of return cools the remaining contents immediately. The outlet approaches the return temperature exponentially. Heat that remains below the supply threshold cannot satisfy this wash duty without a booster.

### Compare the limiting flow patterns

#### 1. Recover the hot-layer temperature from the mean and hot fraction

$$T_h=T_r+(\bar T-T_r)/f$$

$$40+28.537/0.60$$

$$T_h=87.56\,^\circ\mathrm C$$

#### 2. Time the interface at 10 cubic metres per hour

$$t_s=fV/\dot V$$

$$0.60(50)/10$$

$$t_p=3.00\ \mathrm h$$

#### 3. Time the mixed outlet down to 65 °C

$$t_m=\frac V{\dot V}\ln\frac{\bar T-T_r}{T_{\min}-T_r}$$

$$5\ln(28.537/25)$$

$$t_m=0.662\ \mathrm h$$

### What to measure

Record top, middle, bottom and outlet temperatures against cumulative draw volume. A sharp change travelling upward supports displacement. Nearly parallel traces suggest mixing. A cold outlet with a hot upper sensor instead suggests a bypass, blending valve or an outlet below the hot layer.

### Operating decision

Inspect return diffuser performance and recirculation history before adding tank volume. Use the first sustained outlet crossing at the required flow as the service endpoint. Repeat at the highest return flow because a jet can entrain the interface and shorten the useful draw.

## Check your reasoning

### How much heat remains when the supply first fails in a 50 m³ tank?

A tank is perfectly mixed at 68.54 °C after standby. The line requires 65 °C and returns at 40 °C.

The remaining lift is 65 − 40 = 25 K. Multiply by 50 m³ and 1.16111 kWh/(m³ K) to obtain 1,451.39 kWh. That heat can serve a lower-temperature user but cannot keep this direct draw above 65 °C.

### Is 50 m³ sufficient with a sharp interface?

The 60% hot layer is drawn at 12 m³/h. The process needs three uninterrupted hours.

Accessible hot volume is 30 m³. Divide by 12 to get 2.5 h. To provide 36 m³ of hot water at a 60% fraction requires 60 m³ total volume. Verify the temperature margin before increasing vessel size.

### Does doubling inventory solve the operating problem?

The available tank outlet is 68.54 °C. An indirect user requires 65 °C with a 5 K hot-end approach.

The required hot-side inlet is at least 70 °C. The outlet is 1.46 K too cold. Doubling volume at the same state leaves the temperature unchanged. Consider a higher charge temperature, trim heat or an exchanger study.

### Can a mixed tank and a displaced hot layer serve the same load?

Start from case A. Set Hot-layer temperature = 85 °C, Initial hot fraction = 0.5. The fully mixed tank must start above or at the minimum supply temperature. Passing does not establish duration.

### Volume heat capacity

Use 1,000 kg/m³ and 4.18 kJ/(kg K) for water. Divide kJ by 3,600 to obtain kWh.

$$
C=\frac{1000\cdot 4.18}{3600}
$$

$$
C\approx \frac{1000\times 4.18}{3600}
$$

$$
C\approx 1.1611111\,\text{kWh/(m³ K)}
$$

### Hot-layer lift after idle

Assume a surrounding medium at the return temperature. The standby law acts on excess temperature in each layer.

$$
L=\left(T_{h}-T_{r}\right)\cdot \exp\left((-\lambda)\cdot t_{s}\right)
$$

$$
L\approx \left(85-40\right)\times \exp\left((-0.01)\times 5\right)
$$

$$
L\approx 42.805324\,\text{K}
$$

### Mixed initial supply

Perfect mixing conserves total enthalpy, diluting the hot inventory with water at return temperature.

$$
T_{b}=T_{r}+f\cdot L
$$

$$
T_{b}\approx 40+0.5\times 42.805324
$$

$$
T_{b}\approx 61.402662\,\text{°C}
$$

### Displacement interval

This is the time until the ideal sharp interface reaches the outlet, whether or not the water meets specification.

$$
t_{p}=\frac{f\cdot V}{F}
$$

$$
t_{p}\approx \frac{0.5\times 50}{10}
$$

$$
t_{p}\approx 2.5\,\text{h}
$$

### Qualified mixed heat

Stop an otherwise adiabatic mixed draw at the supply threshold. A tank already below the threshold yields no qualified service.

$$
E_{m}=C\cdot V\cdot \max\left(0,T_{b}-T_{m}\right)
$$

$$
E_{m}\approx 1.1611111\times 50\times \max\left(0,61.402662-65\right)
$$

$$
E_{m}\approx 0\,\text{kWh}
$$

### Qualified mixed duration

Solve the mixed-tank exponential response for time to the threshold. Below the threshold, credit zero.

$$
t_{m}=\frac{V}{F}\cdot \max\left(0,\ln\left(\frac{T_{b}-T_{r}}{T_{m}-T_{r}}\right)\right)
$$

$$
t_{m}\approx \frac{50}{10}\times \max\left(0,\ln\left(\frac{61.402662-40}{65-40}\right)\right)
$$

$$
t_{m}\approx 0\,\text{h}
$$

Mixed initial supply = 61.4027 °C. Displacement interval = 2.5 h. Qualified mixed duration = 0 h. Qualified mixed heat = 0 kWh. The selected test fails. The top layer can still discharge at the qualified temperature. Complete mixing brings the whole tank below the threshold.

### How long can a mixed store serve the user before the temperature cutoff?

Start from case B. Set Hot-layer temperature = 78 °C, Initial hot fraction = 0.8. The fully mixed tank must start above or at the minimum supply temperature. Passing does not establish duration.

### Volume heat capacity

Use 1,000 kg/m³ and 4.18 kJ/(kg K) for water. Divide kJ by 3,600 to obtain kWh.

$$
C=\frac{1000\cdot 4.18}{3600}
$$

$$
C\approx \frac{1000\times 4.18}{3600}
$$

$$
C\approx 1.1611111\,\text{kWh/(m³ K)}
$$

### Hot-layer lift after idle

Assume a surrounding medium at the return temperature. The standby law acts on excess temperature in each layer.

$$
L=\left(T_{h}-T_{r}\right)\cdot \exp\left((-\lambda)\cdot t_{s}\right)
$$

$$
L\approx \left(78-40\right)\times \exp\left((-0.01)\times 5\right)
$$

$$
L\approx 36.146718\,\text{K}
$$

### Mixed initial supply

Perfect mixing conserves total enthalpy, diluting the hot inventory with water at return temperature.

$$
T_{b}=T_{r}+f\cdot L
$$

$$
T_{b}\approx 40+0.8\times 36.146718
$$

$$
T_{b}\approx 68.917375\,\text{°C}
$$

### Displacement interval

This is the time until the ideal sharp interface reaches the outlet, whether or not the water meets specification.

$$
t_{p}=\frac{f\cdot V}{F}
$$

$$
t_{p}\approx \frac{0.8\times 50}{10}
$$

$$
t_{p}\approx 4\,\text{h}
$$

### Qualified mixed heat

Stop an otherwise adiabatic mixed draw at the supply threshold. A tank already below the threshold yields no qualified service.

$$
E_{m}=C\cdot V\cdot \max\left(0,T_{b}-T_{m}\right)
$$

$$
E_{m}\approx 1.1611111\times 50\times \max\left(0,68.917375-65\right)
$$

$$
E_{m}\approx 227.42535\,\text{kWh}
$$

### Qualified mixed duration

Solve the mixed-tank exponential response for time to the threshold. Below the threshold, credit zero.

$$
t_{m}=\frac{V}{F}\cdot \max\left(0,\ln\left(\frac{T_{b}-T_{r}}{T_{m}-T_{r}}\right)\right)
$$

$$
t_{m}\approx \frac{50}{10}\times \max\left(0,\ln\left(\frac{68.917375-40}{65-40}\right)\right)
$$

$$
t_{m}\approx 0.72783392\,\text{h}
$$

Mixed initial supply = 68.9174 °C. Displacement interval = 4 h. Qualified mixed duration = 0.727834 h. Qualified mixed heat = 227.425 kWh. The selected test passes. A positive initial temperature margin is temporary. Displacement keeps a hot outlet much longer than complete mixing.

**Pitfall** · Calling all heat above return directly usable

Apply the supply-temperature condition at each time step. Heat remaining below the cutoff can have value for a different service.

**Pitfall** · Using process-loop flow as tank draw despite bypass mixing

Balance the hot withdrawal and bypass return around the mixing point. The flow actually leaving the tank determines breakthrough.

## Practice 1

1.1 · Use case A with Hot-layer temperature set to 70 °C. Keep the other inputs fixed. Find Mixed initial supply (°C).

1.2 · Use case A with Hot-layer temperature set to 76 °C. Keep the other inputs fixed. Find Mixed initial supply (°C).

1.3 · Use case A with Hot-layer temperature set to 82 °C. Keep the other inputs fixed. Find Mixed initial supply (°C).

1.4 · Use case A with Hot-layer temperature set to 88 °C. Keep the other inputs fixed. Find Mixed initial supply (°C).

1.5 · Use case A with Hot-layer temperature set to 95 °C. Keep the other inputs fixed. Find Mixed initial supply (°C).

## Practice 2

2.1 · Use case B with Initial hot fraction set to 0.4. Keep the other inputs fixed. Find Displacement interval (h).

2.2 · Use case B with Initial hot fraction set to 0.55. Keep the other inputs fixed. Find Displacement interval (h).

2.3 · Use case B with Initial hot fraction set to 0.7. Keep the other inputs fixed. Find Displacement interval (h).

2.4 · Use case B with Initial hot fraction set to 0.825. Keep the other inputs fixed. Find Displacement interval (h).

2.5 · Use case B with Initial hot fraction set to 0.975. Keep the other inputs fixed. Find Displacement interval (h).

## Knowledge check

1. Which sensor best indicates instantaneous direct supply quality?

- A. A calibrated probe at the delivery outlet
- B. An average calculated from vessel volume
- C. An external mid-shell probe alone
- D. A bottom return probe alone

2. What is conserved by ideal adiabatic mixing of two layers?

- A. Duration above every possible threshold
- B. Thermocline height
- C. Maximum temperature
- D. Total enthalpy

3. What is the ideal breakthrough time proportional to at fixed volume and flow?

- A. Initial hot fraction
- B. Vessel wall thickness alone
- C. The reciprocal of water heat capacity
- D. The square of outlet temperature

4. Which model produces exponential approach to return temperature during an adiabatic draw?

- A. A thermostat holding constant supply
- B. A closed vessel with zero flow
- C. Ideal displacement with a sharp front
- D. A perfectly mixed constant-volume vessel

5. Given Return temperature = 30 °C, Initial hot fraction = 0.8, Hot-layer lift after idle = 60.453463105 K, find Mixed initial supply.

- A. 30.01323 °C
- B. -18.36277 °C
- C. 78.36277 °C
- D. 49.36277 °C

6. Given Return temperature = 34 °C, Hot-layer lift after idle = 24.278377993 K, Minimum supply = 59 °C, find Hot-layer supply margin.

- A. -0.4166287 K
- B. -0.721622 K
- C. -24 K
- D. -1.249886 K

7. Given Volume heat capacity = 1.1611111111 kWh/(m³ K), Volumetric draw = 8 m³/h, Hot-layer lift after idle = 28.211675097 K, find Hot-layer thermal rate.

- A. 9.288889 kW
- B. 262.0551 kW
- C. 32.75689 kW
- D. 225.6934 kW

8. Given Volumetric draw = 21 m³/h, Initial hot fraction = 0.475, find Volume for three-hour displacement.

- A. 6.315789 m³
- B. 63 m³
- C. 132.6316 m³
- D. 29.925 m³

## Research extension

Use 5, 10, 20 and 40 nodes with an identical initial enthalpy. Adjust time step to maintain a Courant number of 0.5. Compare breakthrough times and integrated qualified heat. Require energy closure within 0.1% and report the last refinement change separately from the uncertainty in sensor height.

## References

- [EnergyPlus Engineering Reference · Mixed and stratified water tanks](https://bigladdersoftware.com/epx/docs/9-0/engineering-reference/water-thermal-tanks-includes-water-heaters.html)
- [US Department of Energy · Thermal energy storage fact sheet](https://betterbuildingssolutioncenter.energy.gov/sites/default/files/attachments/Thermal_Energy_Storage_Fact_Sheet_0.pdf)

# EST07 · Latent heat and phase change

## Why can a partly molten store miss its heat duty?

- Distinguish a phase-change material’s latent inventory from its accessible discharge rate.
- Derive the position of a planar freezing front at the minimum heat-transfer rate.
- Calculate the discharge time under fixed coolant temperature and under ideal modulation.
- Compare exchanger geometries at fixed material volume and identify residual inventory.

## Map the direction of heat flow

A thermal store contains a material that melts during charging and freezes during discharge. As a cooler fluid enters the heat exchanger, latent heat released at the liquid–solid interface conducts through the growing solid and crosses the coolant film. The transition temperature can remain nearly constant while the delivered thermal rate changes substantially.

The model begins with all material liquid at its phase temperature. There is no initial sensible cooling step. End service at the first instant that heat transfer falls below the required duty, or when the last liquid freezes. Sensible cooling of the remaining solid would constitute a different temperature range and requires its own balance.

![EST07 · Latent heat and phase change](EST07_equipment.svg)

The film and wall separate flowing coolant from the freezing medium. Here wall resistance is small. The growing solid conducts heat over a longer distance. Local flux therefore falls. Latent heat remains in the liquid when the exchanger can no longer meet the duty.

## Define the area and the freezing path together

Consider parallel coolant plates separated by equal gaps filled with phase-change material. Each wetted cooling face serves the adjacent half-gap. Fronts advancing from opposite plates meet at the symmetry plane. Add the physical areas of the active faces, then divide the material volume by that total area to obtain the maximum one-sided freezing distance.

If plate count is reduced at fixed inventory, two changes occur together. The available transfer area falls and each remaining surface must freeze material farther from the wall. A comparison that holds both area and freezing distance fixed while varying volume implicitly changes geometry elsewhere. Record which physical dimension has moved.

![EST07 · Latent heat and phase change](EST07_detail.svg)

Compare useful discharge time at 40 kW minimum, not just total latent heat.

## Build the resistance from the interface outward

The effective temperature difference is the phase transition temperature minus the coolant bulk temperature. The interface-to-wall drop drives conduction through the solid. The wall-to-fluid drop drives convection through the coolant film. In the quasi-steady approximation both resistances carry the same heat flux at each instant.

At the start, the solid thickness is almost zero and the external film dominates. As the front advances, conduction resistance increases in direct proportion to thickness for a planar slab. The film coefficient may then have little influence on service duration. Pumping harder can consume additional electricity while recovering little of the original heat-transfer rate.

![EST07 · Latent heat and phase change](EST07_study.svg)

Vary Total cooled face area with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. More cooling area extends service and leaves less latent heat unused. Doubling the area from 50 to 100 m² extends service from 0.28 to 1.12 hours.

## Identify the first binding limit

The ratio of required duty to active area sets the minimum acceptable heat flux. Divide available temperature difference by this flux to obtain the greatest allowed area-specific resistance. Subtract the film contribution before allocating any resistance to the solid. A negative remainder indicates that the fresh exchanger cannot meet the duty. A large remainder can permit complete freezing.

For an intermediate case, the moving front reaches its limiting location while liquid remains. The frozen fraction gives the proportion of latent energy already released. The remaining inventory can still support a smaller duty or a colder return stream. Calling the entire store empty at this point conceals the opportunity for a second load.

![A frozen layer can strand latent heat](EST07_principle.svg)

**Figure 4 · A frozen layer can strand latent heat.** Heat flows left through the solid toward the cold plate. At 40 kW the solid reaches its limiting thickness before the liquid is exhausted. The two slabs share a depth scale and contain the same 4 m³ of material.

## Distinguish free discharge from load following

With fixed coolant temperature and unrestricted heat acceptance, initial transfer can greatly exceed the contractual duty. The front moves rapidly at first. The elapsed time above the minimum duty is then shorter than the released energy divided by the required rate. The difference is heat removed faster than the contracted service needed it.

A controller can reduce the early driving force by adjusting coolant conditions, allowing the front to advance at a constant rate. The required temperature difference increases as the layer grows. Once the maximum available difference is reached, modulation cannot maintain the load. The ideal controlled duration assumes the required range is attainable without changing other limiting resistances.

![Two discharge policies for the same slab](EST07_decision.svg)

**Figure 5 · Two discharge policies for the same slab.** Case A releases 86.4 kWh by the 19.2 mm front position. With unrestricted heat acceptance it gets there in 1.123 h. Perfect regulation at 40 kW spreads the same energy over 2.160 h. The horizontal axis is elapsed time.

![Operating map · Unthrottled service time](EST07_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Total cooled face area and vertically for Phase-to-coolant approach. Require one hour above the minimum duty with the unthrottled freezing front. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

A one-dimensional quasi-steady freezing front starts at the phase temperature. Neglect sensible heat, wall resistance, subcooling, shrinkage and lateral gradients. Coolant bulk temperature is fixed in the unthrottled test. The controlled comparison assumes perfect modulation up to the same maximum driving temperature.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $A$ | Total cooled face area | m² | area |
| $\Delta T$ | Phase-to-coolant approach | K | delta |
| $P$ | Required thermal power | kW | duty |
| $V$ | Phase-change material volume | m³ | volume |
| $k$ | Solid conductivity | W/(m K) | conduct |
| $h$ | Coolant film coefficient | W/(m² K) | film |
| $L$ | Latent heat | kJ/kg | latent |
| $s$ | Available freezing depth | m | length |
| $E$ | Initial latent inventory | kWh | energy |
| $P_{0}$ | Initial heat transfer | kW | initial |
| $R$ | Allowable total resistance | m² K/W | resist |
| $x$ | Front at service cutoff | m | depth |
| $f$ | Frozen fraction at cutoff | 1 | fraction |
| $E_{q}$ | Heat released while qualified | kWh | useful |
| $E_{r}$ | Residual latent inventory | kWh | left |
| $t_{q}$ | Unthrottled service time | h | clock |
| $t_{c}$ | Ideal controlled service | h | regulated |

Depth divided by conductivity has units of m² K/W, identical to the reciprocal film coefficient. The enthalpy per unit volume must be converted to the same time and energy basis.

$$
s=\frac{V}{A}
$$

Planar channels share the total active face area. Material freezes from one side of each half-channel up to the symmetry plane.

$$
E=\frac{900\cdot V\cdot L}{3600}
$$

Assume a constant density of 900 kg/m³, fully molten at the transition. Convert kJ to kWh.

$$
P_{0}=\frac{h\cdot A\cdot \Delta T}{1000}
$$

At negligible solid thickness, the external film alone limits initial transfer. Convert watts to kilowatts.

$$
R=\frac{A\cdot \Delta T}{1000\cdot P}
$$

Invert the flux required to meet the specified duty. Use an area-specific resistance.

$$
x=\min\left(s,\max\left(0,k\cdot \left(R-\frac{1}{h}\right)\right)\right)
$$

Subtract the film resistance, multiply by solid conductivity and respect zero depth and the physical end of the slab.

$$
f=\frac{x}{s}
$$

At uniform cross-section and constant density the frozen fraction is the ratio of depths.

$$
E_{q}=E\cdot f
$$

This includes any excess transfer above the duty. It is not necessarily all useful to a load with a fixed maximum.

$$
E_{r}=E-E_{q}
$$

Liquid still present at the power threshold retains this latent heat.

$$
t_{q}=\frac{900\cdot L\cdot \left(\frac{x}{h}+\frac{{x}^{2}}{2\cdot k}\right)}{3.6\cdot \Delta T}
$$

Integrate the moving boundary at constant coolant temperature. The factor 3.6 combines kJ to J and seconds to hours.

$$
t_{c}=\frac{E_{q}}{P}
$$

A controllable sink able to throttle heat transfer to exactly the required load stretches service to this time, under the same final resistance bound.

## Derivation

### Eliminate the wall temperature

Let $q$ be heat flux in W/m² and $x$ the solid thickness in m. The conduction drop is $qx/k$ and the coolant film drop is $q/h$. Adding them eliminates wall temperature and gives $\Delta T=q(1/h+x/k)$. Multiply flux by area and divide by 1,000 to obtain the delivered rate in kW.

### Find the last qualified front position

Set $q=1000P/A$ at the required rate. Solving for thickness gives $x_*=k[A\Delta T/(1000P)-1/h]$. A negative solution means the film alone prevents service. A solution greater than $s=V/A$ exceeds the available slab. Restrict the front to the physical interval and multiply initial latent inventory by $x/s$.

### Integrate the moving boundary

With density $\rho$ in kg/m³ and latent heat $L$ in kJ/kg, the local energy balance is $1000\rho L\,dx/dt=q$ for time in seconds. Substitute the resistance law and integrate from zero thickness. Dividing seconds by 3,600 gives $t_q=\rho L[x/h+x^2/(2k)]/(3.6\Delta T)$ hours. The quadratic term captures the slowing front.

## Go deeper

### Test the quasi-steady assumption

The Stefan number $Ste=c_p\Delta T/L$ compares sensible cooling with latent release when heat capacity and latent heat use consistent units. For an illustrative 2 kJ/(kg K), 20 K and 180 kJ/kg, it is 0.222. Sensible energy may be consequential. Compare the moving-front model with a transient enthalpy calculation before accepting an error tolerance.

### Calculate the modulation range

Case A needs 400 W/m² to deliver 40 kW. Initially the required approach is only $400/500=0.8$ K. At 19.2 mm it rises to $400(1/500+0.0192/0.4)=20$ K. A controller unable to raise coolant temperature close to the transition at the start cannot realize the ideal throttled limit with constant film coefficient.

### Replace plates with a cylindrical tube

For a tube of outer radius $r_0$, length $\ell$ and freezing radius $r_f$, radial conduction resistance is $\ln(r_f/r_0)/(2\pi k\ell)$ in K/W. Frozen volume is $\pi\ell(r_f^2-r_0^2)$. Both resistance and volume now vary nonlinearly with radius. A planar approximation is plausible only for a thin layer relative to the tube radius. Refer each film and wall term to its physical area.

## Thin plates

A 4 m³ store has 100 m² of effective cooling area. Hold the coolant 20 K below the phase temperature and require at least 40 kW.

- Total cooled face area  $A=100\,\text{m²}$
- Phase-to-coolant approach  $\Delta T=20\,\text{K}$
- Required thermal power  $P=40\,\text{kW}$
- Phase-change material volume  $V=4\,\text{m³}$
- Solid conductivity  $k=0.4\,\text{W/(m K)}$
- Coolant film coefficient  $h=500\,\text{W/(m² K)}$
- Latent heat  $L=180\,\text{kJ/kg}$

### Available freezing depth

Planar channels share the total active face area. Material freezes from one side of each half-channel up to the symmetry plane.

$$
s=\frac{V}{A}
$$

$$
s\approx \frac{4}{100}
$$

$$
s\approx 0.04\,\text{m}
$$

### Initial latent inventory

Assume a constant density of 900 kg/m³, fully molten at the transition. Convert kJ to kWh.

$$
E=\frac{900\cdot V\cdot L}{3600}
$$

$$
E\approx \frac{900\times 4\times 180}{3600}
$$

$$
E\approx 180\,\text{kWh}
$$

### Initial heat transfer

At negligible solid thickness, the external film alone limits initial transfer. Convert watts to kilowatts.

$$
P_{0}=\frac{h\cdot A\cdot \Delta T}{1000}
$$

$$
P_{0}\approx \frac{500\times 100\times 20}{1000}
$$

$$
P_{0}\approx 1000\,\text{kW}
$$

### Allowable total resistance

Invert the flux required to meet the specified duty. Use an area-specific resistance.

$$
R=\frac{A\cdot \Delta T}{1000\cdot P}
$$

$$
R\approx \frac{100\times 20}{1000\times 40}
$$

$$
R\approx 0.05\,\text{m² K/W}
$$

### Front at service cutoff

Subtract the film resistance, multiply by solid conductivity and respect zero depth and the physical end of the slab.

$$
x=\min\left(s,\max\left(0,k\cdot \left(R-\frac{1}{h}\right)\right)\right)
$$

$$
x\approx \min\left(0.04,\max\left(0,0.4\times \left(0.05-\frac{1}{500}\right)\right)\right)
$$

$$
x\approx 0.0192\,\text{m}
$$

### Frozen fraction at cutoff

At uniform cross-section and constant density the frozen fraction is the ratio of depths.

$$
f=\frac{x}{s}
$$

$$
f\approx \frac{0.0192}{0.04}
$$

$$
f\approx 0.48
$$

### Heat released while qualified

This includes any excess transfer above the duty. It is not necessarily all useful to a load with a fixed maximum.

$$
E_{q}=E\cdot f
$$

$$
E_{q}\approx 180\times 0.48
$$

$$
E_{q}\approx 86.4\,\text{kWh}
$$

### Residual latent inventory

Liquid still present at the power threshold retains this latent heat.

$$
E_{r}=E-E_{q}
$$

$$
E_{r}\approx 180-86.4
$$

$$
E_{r}\approx 93.6\,\text{kWh}
$$

### Unthrottled service time

Integrate the moving boundary at constant coolant temperature. The factor 3.6 combines kJ to J and seconds to hours.

$$
t_{q}=\frac{900\cdot L\cdot \left(\frac{x}{h}+\frac{{x}^{2}}{2\cdot k}\right)}{3.6\cdot \Delta T}
$$

$$
t_{q}\approx \frac{900\times 180\times \left(\frac{0.0192}{500}+\frac{{0.0192}^{2}}{2\times 0.4}\right)}{3.6\times 20}
$$

$$
t_{q}\approx 1.1232\,\text{h}
$$

### Ideal controlled service

A controllable sink able to throttle heat transfer to exactly the required load stretches service to this time, under the same final resistance bound.

$$
t_{c}=\frac{E_{q}}{P}
$$

$$
t_{c}\approx \frac{86.4}{40}
$$

$$
t_{c}\approx 2.16\,\text{h}
$$

The 40 mm freezing path reaches the power threshold at 19.2 mm. Only 48% freezes. Free discharge meets duty for 1.123 h, compared with 2.16 h at perfectly controlled output. The remaining 93.6 kWh cannot sustain 40 kW.

## Consolidated plates

Keep the same 180 kWh latent inventory but halve the face area. The available freezing depth doubles.

- Total cooled face area  $A=50\,\text{m²}$
- Phase-to-coolant approach  $\Delta T=20\,\text{K}$
- Required thermal power  $P=40\,\text{kW}$
- Phase-change material volume  $V=4\,\text{m³}$
- Solid conductivity  $k=0.4\,\text{W/(m K)}$
- Coolant film coefficient  $h=500\,\text{W/(m² K)}$
- Latent heat  $L=180\,\text{kJ/kg}$

### Available freezing depth

Planar channels share the total active face area. Material freezes from one side of each half-channel up to the symmetry plane.

$$
s=\frac{V}{A}
$$

$$
s\approx \frac{4}{50}
$$

$$
s\approx 0.08\,\text{m}
$$

### Initial latent inventory

Assume a constant density of 900 kg/m³, fully molten at the transition. Convert kJ to kWh.

$$
E=\frac{900\cdot V\cdot L}{3600}
$$

$$
E\approx \frac{900\times 4\times 180}{3600}
$$

$$
E\approx 180\,\text{kWh}
$$

### Initial heat transfer

At negligible solid thickness, the external film alone limits initial transfer. Convert watts to kilowatts.

$$
P_{0}=\frac{h\cdot A\cdot \Delta T}{1000}
$$

$$
P_{0}\approx \frac{500\times 50\times 20}{1000}
$$

$$
P_{0}\approx 500\,\text{kW}
$$

### Allowable total resistance

Invert the flux required to meet the specified duty. Use an area-specific resistance.

$$
R=\frac{A\cdot \Delta T}{1000\cdot P}
$$

$$
R\approx \frac{50\times 20}{1000\times 40}
$$

$$
R\approx 0.025\,\text{m² K/W}
$$

### Front at service cutoff

Subtract the film resistance, multiply by solid conductivity and respect zero depth and the physical end of the slab.

$$
x=\min\left(s,\max\left(0,k\cdot \left(R-\frac{1}{h}\right)\right)\right)
$$

$$
x\approx \min\left(0.08,\max\left(0,0.4\times \left(0.025-\frac{1}{500}\right)\right)\right)
$$

$$
x\approx 0.0092\,\text{m}
$$

### Frozen fraction at cutoff

At uniform cross-section and constant density the frozen fraction is the ratio of depths.

$$
f=\frac{x}{s}
$$

$$
f\approx \frac{0.0092}{0.08}
$$

$$
f\approx 0.115
$$

### Heat released while qualified

This includes any excess transfer above the duty. It is not necessarily all useful to a load with a fixed maximum.

$$
E_{q}=E\cdot f
$$

$$
E_{q}\approx 180\times 0.115
$$

$$
E_{q}\approx 20.7\,\text{kWh}
$$

### Residual latent inventory

Liquid still present at the power threshold retains this latent heat.

$$
E_{r}=E-E_{q}
$$

$$
E_{r}\approx 180-20.7
$$

$$
E_{r}\approx 159.3\,\text{kWh}
$$

### Unthrottled service time

Integrate the moving boundary at constant coolant temperature. The factor 3.6 combines kJ to J and seconds to hours.

$$
t_{q}=\frac{900\cdot L\cdot \left(\frac{x}{h}+\frac{{x}^{2}}{2\cdot k}\right)}{3.6\cdot \Delta T}
$$

$$
t_{q}\approx \frac{900\times 180\times \left(\frac{0.0092}{500}+\frac{{0.0092}^{2}}{2\times 0.4}\right)}{3.6\times 20}
$$

$$
t_{q}\approx 0.27945\,\text{h}
$$

### Ideal controlled service

A controllable sink able to throttle heat transfer to exactly the required load stretches service to this time, under the same final resistance bound.

$$
t_{c}=\frac{E_{q}}{P}
$$

$$
t_{c}\approx \frac{20.7}{40}
$$

$$
t_{c}\approx 0.5175\,\text{h}
$$

The supply remains qualified for just 0.279 h unthrottled. With only 11.5% frozen the store still holds 159.3 kWh. Dividing inventory by duty would promise 4.5 h, far beyond even the 0.518 h controlled limit.

## Lab

Track the moving freezing front at a fixed driving temperature. Compare slab area, solid resistance and minimum duty. Extend the latent-only calculation to sensible heat and a changing temperature difference in the notebook.

Require one hour above the minimum duty with the unthrottled freezing front.

Time to first duty failure, residual enthalpy and the exchanger area needed to extend service.

## Plant Reality

### A phase-change store with energy trapped behind a solid layer

A module begins near its phase-change temperature and supplies its specified 40 kW. Later the coolant leaves too cold while much of the material remains liquid. Temperature alone gives little information about the solid fraction during a phase transition.

### Physical mechanism

As material freezes on the heat-transfer surface, heat from the moving front must conduct through a growing layer. The film and solid resistances act in series. Even infinite coolant flow cannot remove the conduction resistance. The last usable depth depends on duty per square metre and the available temperature difference.

### Locate the 40 kW cutoff

#### 1. Allocate resistance across 100 square metres at a 20 K driving difference

$$R''_{\max}=A\Delta T/\dot Q$$

$$100(20)/40\,000$$

$$R''_{\max}=0.050\ \mathrm{m^2 K/W}$$

#### 2. Subtract the film resistance and convert to solid depth

$$x_*=k(R''_{\max}-1/h)$$

$$0.4(0.050-1/500)$$

$$x_*=0.0192\ \mathrm m$$

#### 3. Compare with a 40 mm layer and 180 kWh latent inventory

$$E_*=E_L x_*/L$$

$$180(19.2/40)$$

$$E_*=86.4\ \mathrm{kWh}$$

### What to measure

Use measured coolant flow and temperature rise to reconstruct heat rate. Compare the resistance inferred from the driving temperature divided by heat flux at equal accumulated energy over several cycles. A high initial resistance suggests film or contact problems. A progressive rise that resets after melting supports front growth.

### Operating decision

At a regulated 40 kW, 86.4 kWh would support 2.16 hours. An uncontrolled early surge uses that energy sooner. For a duty-limited design, evaluate thinner layers or more surface and allow for incomplete melting before the next cycle.

## Check your reasoning

### Why does the reference unthrottled test last only 1.123 h?

The nominal store holds 180 kWh and the duty is 40 kW.

The geometry permits 48% release before the threshold, or 86.4 kWh. Dividing by 1.1232 h gives an average transfer of 76.92 kW during that period. At a constant 40 kW load, only 44.93 kWh is needed in that time. Account for the excess heat or regulate the discharge.

### Can this exchanger begin an 80 kW duty?

The initial film coefficient falls to 300 W/(m² K) over 30 m² with 10 K available.

Initial transfer is 300 × 30 × 10/1,000 = 90 kW, so the initial margin is 10 kW. Allowed resistance is 30 × 10/80,000 = 0.00375 m² K/W. Removing the film term leaves 0.000417 m² K/W, corresponding to just 0.167 mm at 0.4 W/(m K). Initial success gives little duration.

### Will accessible energy double?

Case A doubles the film coefficient to 1,000 W/(m² K) at the same 20 K approach.

The total resistance budget stays at 0.05 m² K/W. Subtract 0.001 and multiply by 0.4 to get 19.6 mm. The frozen fraction rises from 48% to 49%, an increase of only 1.8 kWh. Investigate area or conduction enhancement first.

### Does the exchanger still meet the one-hour requirement?

Start from case A. Set Total cooled face area = 85 m², Phase-to-coolant approach = 24 K. Require one hour above the minimum duty with the unthrottled freezing front.

### Available freezing depth

Planar channels share the total active face area. Material freezes from one side of each half-channel up to the symmetry plane.

$$
s=\frac{V}{A}
$$

$$
s\approx \frac{4}{85}
$$

$$
s\approx 0.047058824\,\text{m}
$$

### Initial latent inventory

Assume a constant density of 900 kg/m³, fully molten at the transition. Convert kJ to kWh.

$$
E=\frac{900\cdot V\cdot L}{3600}
$$

$$
E\approx \frac{900\times 4\times 180}{3600}
$$

$$
E\approx 180\,\text{kWh}
$$

### Allowable total resistance

Invert the flux required to meet the specified duty. Use an area-specific resistance.

$$
R=\frac{A\cdot \Delta T}{1000\cdot P}
$$

$$
R\approx \frac{85\times 24}{1000\times 40}
$$

$$
R\approx 0.051\,\text{m² K/W}
$$

### Front at service cutoff

Subtract the film resistance, multiply by solid conductivity and respect zero depth and the physical end of the slab.

$$
x=\min\left(s,\max\left(0,k\cdot \left(R-\frac{1}{h}\right)\right)\right)
$$

$$
x\approx \min\left(0.047058824,\max\left(0,0.4\times \left(0.051-\frac{1}{500}\right)\right)\right)
$$

$$
x\approx 0.0196\,\text{m}
$$

### Frozen fraction at cutoff

At uniform cross-section and constant density the frozen fraction is the ratio of depths.

$$
f=\frac{x}{s}
$$

$$
f\approx \frac{0.0196}{0.047058824}
$$

$$
f\approx 0.4165
$$

### Heat released while qualified

This includes any excess transfer above the duty. It is not necessarily all useful to a load with a fixed maximum.

$$
E_{q}=E\cdot f
$$

$$
E_{q}\approx 180\times 0.4165
$$

$$
E_{q}\approx 74.97\,\text{kWh}
$$

### Residual latent inventory

Liquid still present at the power threshold retains this latent heat.

$$
E_{r}=E-E_{q}
$$

$$
E_{r}\approx 180-74.97
$$

$$
E_{r}\approx 105.03\,\text{kWh}
$$

### Unthrottled service time

Integrate the moving boundary at constant coolant temperature. The factor 3.6 combines kJ to J and seconds to hours.

$$
t_{q}=\frac{900\cdot L\cdot \left(\frac{x}{h}+\frac{{x}^{2}}{2\cdot k}\right)}{3.6\cdot \Delta T}
$$

$$
t_{q}\approx \frac{900\times 180\times \left(\frac{0.0196}{500}+\frac{{0.0196}^{2}}{2\times 0.4}\right)}{3.6\times 24}
$$

$$
t_{q}\approx 0.973875\,\text{h}
$$

Unthrottled service time = 0.973875 h. Heat released while qualified = 74.97 kWh. Residual latent inventory = 105.03 kWh. The selected test fails. A large amount of heat emerges early. The freely moving front cannot sustain the required rate until the end of the hour.

### How much latent heat remains inaccessible at cutoff?

Start from case B. Set Total cooled face area = 65 m², Phase-to-coolant approach = 16 K. Require one hour above the minimum duty with the unthrottled freezing front.

### Available freezing depth

Planar channels share the total active face area. Material freezes from one side of each half-channel up to the symmetry plane.

$$
s=\frac{V}{A}
$$

$$
s\approx \frac{4}{65}
$$

$$
s\approx 0.061538462\,\text{m}
$$

### Initial latent inventory

Assume a constant density of 900 kg/m³, fully molten at the transition. Convert kJ to kWh.

$$
E=\frac{900\cdot V\cdot L}{3600}
$$

$$
E\approx \frac{900\times 4\times 180}{3600}
$$

$$
E\approx 180\,\text{kWh}
$$

### Allowable total resistance

Invert the flux required to meet the specified duty. Use an area-specific resistance.

$$
R=\frac{A\cdot \Delta T}{1000\cdot P}
$$

$$
R\approx \frac{65\times 16}{1000\times 40}
$$

$$
R\approx 0.026\,\text{m² K/W}
$$

### Front at service cutoff

Subtract the film resistance, multiply by solid conductivity and respect zero depth and the physical end of the slab.

$$
x=\min\left(s,\max\left(0,k\cdot \left(R-\frac{1}{h}\right)\right)\right)
$$

$$
x\approx \min\left(0.061538462,\max\left(0,0.4\times \left(0.026-\frac{1}{500}\right)\right)\right)
$$

$$
x\approx 0.0096\,\text{m}
$$

### Frozen fraction at cutoff

At uniform cross-section and constant density the frozen fraction is the ratio of depths.

$$
f=\frac{x}{s}
$$

$$
f\approx \frac{0.0096}{0.061538462}
$$

$$
f\approx 0.156
$$

### Heat released while qualified

This includes any excess transfer above the duty. It is not necessarily all useful to a load with a fixed maximum.

$$
E_{q}=E\cdot f
$$

$$
E_{q}\approx 180\times 0.156
$$

$$
E_{q}\approx 28.08\,\text{kWh}
$$

### Residual latent inventory

Liquid still present at the power threshold retains this latent heat.

$$
E_{r}=E-E_{q}
$$

$$
E_{r}\approx 180-28.08
$$

$$
E_{r}\approx 151.92\,\text{kWh}
$$

### Unthrottled service time

Integrate the moving boundary at constant coolant temperature. The factor 3.6 combines kJ to J and seconds to hours.

$$
t_{q}=\frac{900\cdot L\cdot \left(\frac{x}{h}+\frac{{x}^{2}}{2\cdot k}\right)}{3.6\cdot \Delta T}
$$

$$
t_{q}\approx \frac{900\times 180\times \left(\frac{0.0096}{500}+\frac{{0.0096}^{2}}{2\times 0.4}\right)}{3.6\times 16}
$$

$$
t_{q}\approx 0.378\,\text{h}
$$

Unthrottled service time = 0.378 h. Heat released while qualified = 28.08 kWh. Residual latent inventory = 151.92 kWh. The selected test fails. Less face area leaves a thicker slab per unit area. The front reaches its service limit well before full solidification.

**Pitfall** · Dividing full latent inventory by duty without checking the front

Check the maximum front depth compatible with duty before claiming an energy-limited duration.

**Pitfall** · Assigning all released heat to a fixed user

A free discharge can transfer more heat than the user accepts. Model the receiving circuit or show how output is regulated.

## Practice 1

1.1 · Use case A with Total cooled face area set to 30 m². Keep the other inputs fixed. Find Unthrottled service time (h).

1.2 · Use case A with Total cooled face area set to 60 m². Keep the other inputs fixed. Find Unthrottled service time (h).

1.3 · Use case A with Total cooled face area set to 85 m². Keep the other inputs fixed. Find Unthrottled service time (h).

1.4 · Use case A with Total cooled face area set to 115 m². Keep the other inputs fixed. Find Unthrottled service time (h).

1.5 · Use case A with Total cooled face area set to 140 m². Keep the other inputs fixed. Find Unthrottled service time (h).

## Practice 2

2.1 · Use case B with Phase-to-coolant approach set to 10 K. Keep the other inputs fixed. Find Heat released while qualified (kWh).

2.2 · Use case B with Phase-to-coolant approach set to 15 K. Keep the other inputs fixed. Find Heat released while qualified (kWh).

2.3 · Use case B with Phase-to-coolant approach set to 21 K. Keep the other inputs fixed. Find Heat released while qualified (kWh).

2.4 · Use case B with Phase-to-coolant approach set to 25 K. Keep the other inputs fixed. Find Heat released while qualified (kWh).

2.5 · Use case B with Phase-to-coolant approach set to 30 K. Keep the other inputs fixed. Find Heat released while qualified (kWh).

## Knowledge check

1. Why can discharge power fall at nearly constant phase temperature?

- A. The coolant temperature must be rising
- B. Latent heat is measured in watts
- C. The frozen layer adds conduction resistance
- D. The total active area necessarily increases

2. Which geometry gives a maximum path equal to material volume divided by total active face area?

- A. A solid sphere cooled from outside
- B. A radial front moving away from a tube
- C. An irregular packed bed with bypass
- D. Identical planar half-channels

3. When does the ideal controlled duration equal released energy divided by required power?

- A. Whenever all material starts molten
- B. Whenever the coolant temperature stays constant
- C. When delivery can be maintained exactly at the requested rate
- D. Only when all material has frozen

4. What does a calculated negative allowable solid thickness indicate?

- A. The film-limited initial rate is too low
- B. The material has a negative thermal conductivity
- C. All latent heat has already been recovered
- D. The transition temperature must be zero

5. Given Phase-change material volume = 7.25 m³, Latent heat = 140 kJ/kg, find Initial latent inventory.

- A. 146.5026 kWh
- B. 35 kWh
- C. 439.5079 kWh
- D. 253.75 kWh

6. Given Front at service cutoff = 0.014045545977 m, Available freezing depth = 0.073684210526 m, find Frozen fraction at cutoff.

- A. 0.1906181
- B. 0.3301603
- C. 0.1100534
- D. 0.01404555

7. Given Initial latent inventory = 337.5 kWh, Heat released while qualified = 15.065020161 kWh, find Residual latent inventory.

- A. -14.06502 kWh
- B. 322.435 kWh
- C. 352.565 kWh
- D. 336.5 kWh

8. Given Heat released while qualified = 56.766276042 kWh, Required thermal power = 64 kW, find Ideal controlled service.

- A. 0.8063391 h
- B. 0.8869731 h
- C. 1.536282 h
- D. 0.5120941 h

## Research extension

Implement a one-dimensional finite-volume enthalpy model with a narrow transition interval. Compare the time to a 40 kW cutoff under two mesh refinements and two transition widths. Report boundary energy closure, residual liquid fraction and sensitivity to solid heat capacity. Use the quasi-steady solution as a limiting check.

## References

- [Quasi-stationary modelling of solidification in a latent heat store with a plain tube exchanger](https://www.sciencedirect.com/science/article/pii/S2352152X18301671)
- [Energies · Shell shape and thermal performance during melting and solidification](https://www.mdpi.com/1996-1073/16/23/7822)

# EST08 · Thermochemical storage

## Can the available waste heat regenerate the store?

- Draw a closed hydration cycle with separate boundaries for heating, condensation, evaporation and useful heat.
- Calculate the equilibrium water vapour pressure from a reaction enthalpy and one measured point.
- Determine whether heat supply, vapour removal or reaction rate limits a charge.
- Distinguish a recoverable heat ceiling from the energy guaranteed at a specified load temperature.

## The two vessels exchange water as well as heat

Imagine a porous solid that can bind one mole of water per mole of available sites. During charging, heat liberates water from the hydrated solid. A separate condenser rejects heat and collects liquid. Isolate the dry bed from that water and the store can cool toward ambient while retaining the chemical separation. A sensible store would lose its temperature advantage during the same cooling period.

During discharge the evaporator must take up heat to return water as vapour. Hydration at the bed then releases heat to the user. A bed calorimeter measures reaction heat. The user receives only the portion crossing the exchanger at a suitable temperature. Label both boundaries before quoting capacity.

![EST08 · Thermochemical storage](EST08_equipment.svg)

Heat raises the equilibrium vapour pressure. The bed needs a sufficient driving force to dehydrate. Solid conversion depends on temperature, pressure and time. Account for finite heat supply. Water vapour leaves the bed for condensation. Backpressure can stop the reaction.

## Compare local chemical potentials

Water must leave the solid against the vapour pressure already present in its pores. At equilibrium the solid and vapour chemical potentials balance. For two pure solid phases the activity ratio is approximately one, so water partial pressure supplies the observable equilibrium coordinate. For ideal vapour the dehydration free energy per mole of water is $RT\ln(p_v/p_e)$. A positive value opposes dehydration.

Measure the bed temperature and local partial pressure together. The total pressure in a purge gas is unsuitable unless the water mole fraction is known. Even a well-instrumented condenser can understate bed pressure when the connecting duct carries a high vapour flux.

![EST08 · Thermochemical storage](EST08_detail.svg)

The same 430 K bed can be above or below equilibrium as the vapour pressure changes.

## The condenser controls charging feasibility

The instructional equilibrium curve is anchored at 10 kPa and 400 K. A bed held at 430 K can initially release water to a 10 kPa sink. Raising the sink to 40 kPa eliminates the driving force. The source still has a temperature surplus over the original threshold, but the threshold has moved.

A condenser can warm as coolant flow declines. Deposits can increase resistance between water vapour and the coolant. Either mechanism gives a similar conversion trace. Compare condenser approach, cooling-water duty and pressure drop before attributing a slow charge to damaged material.

![EST08 · Thermochemical storage](EST08_study.svg)

Vary Charge bed temperature with the remaining inputs fixed at A or B. Markers show the two specified cases. As bed temperature rises, useful heat begins to increase only after the regeneration margin turns positive. Raising vapour pressure moves this threshold from 400 to 430.54 K.

## Separate rate from equilibrium

A positive margin allows forward conversion but says little about completion time. The effective coefficient here combines heat and mass transport with intrinsic chemistry into an illustrative fit. The remaining unconverted fraction multiplies the rate, so a fixed additional hour recovers progressively less material. At equilibrium the rate vanishes even with an arbitrarily large nominal coefficient.

The integrated heat allowance can also be misleading. The isothermal reaction initially demands its highest heat rate. A source that supplies enough energy over three hours can still fail to maintain temperature during the first few minutes. The kinetic and heat calculations are separate ceilings.

![Water pressure sets the direction of regeneration](EST08_principle.svg)

**Figure 4 · Water pressure sets the direction of regeneration.** At 430 K the bed equilibrium pressure is 39.10 kPa. Water can leave the solid at 10 kPa. At 40 kPa, the forward-only model sets dehydration to zero even though the heater is on. The available duty alone cannot predict conversion.

## Follow a reaction front through a real bed

A deep bed can have a hot shell, a cool core and uneven gas access. Near the heating wall, dehydration may create a dry layer that changes thermal resistance. A wall thermocouple can indicate ample temperature while the core remains wet. Conversely a cool region may rehydrate using vapour from a hotter region. The net condensate rate then understates local turnover.

Close the water balance over the whole apparatus. Account for condensate inventory, vapour holdup and unreturned liquid. Compare successive cycles on the same initial hydration basis. A falling mass swing with unchanged local temperatures and pressures is stronger evidence of capacity loss than a fall in peak heat rate alone.

![Why one bed temperature can mislead](EST08_decision.svg)

**Figure 5 · Why one bed temperature can mislead.** These schematic particle sections show how a dry shell can surround a hydrated core. Compare wall and core probes with the vapour leaving the vessel. A warm wall and falling vapour rate can indicate transport resistance while the core still holds water.

![Operating map · Regeneration margin](EST08_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Charge bed temperature and vertically for Water vapour partial pressure. Require a positive temperature driving force for dehydration. A margin within one microkelvin of equilibrium counts as zero. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

This is a screening bound for a hypothetical pure-solid pair with ideal water vapour and constant reaction enthalpy. The forward rate law is illustrative. Condenser duty, evaporator heat, pressure gradients, sensible preheat, cycling damage and bed temperature profiles require separate balances. A positive margin alone cannot establish a discharge guarantee.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $T$ | Charge bed temperature | K | temp |
| $p_v$ | Water vapour partial pressure | kPa | vap |
| $k$ | Effective rate coefficient | 1/h | rate |
| $t_c$ | Charge interval | h | duration |
| $N$ | Cyclable water equivalent | kmol | amount |
| $P_h$ | Heat after warm-up and losses | kW | duty |
| $f$ | Useful recovery fraction | 1 | fraction |
| $p_e$ | Equilibrium pressure | kPa | saturation |
| $T_e$ | Equilibrium temperature | K | threshold |
| $\Delta T$ | Regeneration margin | K | margin |
| $g$ | Forward driving factor | 1 | force |
| $X_k$ | Kinetic ceiling | 1 | kinetic |
| $E_r$ | Full reaction inventory | kWh | capacity |
| $E_h$ | Available reaction heat | kWh | budget |
| $E_s$ | Stored chemical energy | kWh | stored |
| $X$ | Conversion ceiling | 1 | extent |
| $E_u$ | Useful heat ceiling | kWh | usable |

The pressure ratio inside a logarithm must be dimensionless. Use kelvins for both reciprocal temperatures.

$$
p_e=10\cdot \exp\left(\frac{65000}{8.314}\cdot \left(\frac{1}{400}-\frac{1}{T}\right)\right)
$$

Integrate the equilibrium slope with 65,000 J per mol of water and a 10 kPa anchor at 400 K. The gas constant is 8.314 J per mol K.

$$
T_e=\frac{1}{\frac{1}{400}-\frac{8.314}{65000}\cdot \ln\left(\frac{p_v}{10}\right)}
$$

Invert the same relation. The pressure ratio must use identical units and the temperature must be absolute.

$$
\Delta T=T-T_e
$$

A positive margin permits dehydration. At zero margin there is no net thermodynamic driving force.

$$
g=\max\left(0,1-\frac{p_v}{p_e}\right)
$$

A wet bed starts fully hydrated. The model only counts forward conversion and cannot hydrate this starting material further.

$$
X_k=1-\exp\left((-k)\cdot g\cdot t_c\right)
$$

Integrate a first-order approach to completion at constant bed temperature and gas composition.

$$
E_r=\frac{N\cdot 65000}{3600}
$$

One kmol of water equivalent represents 65,000 kJ of reversible reaction heat. Divide by 3,600 kJ per kWh.

$$
E_h=P_h\cdot t_c
$$

Multiplying the available heat rate by charge time gives an upper bound on heat supplied to the reaction.

$$
E_s=\min\left(X_k\cdot E_r,E_h\right)
$$

Take the lesser of independent kinetic and heat ceilings. A transient calculation may fall below this bound.

$$
X=\frac{E_s}{E_r}
$$

Normalize by the full inventory, excluding sensible heating of the vessel and solid.

$$
E_u=E_s\cdot f
$$

Apply the discharge recovery factor once. Its basis is chemical heat released at the bed, with adequate vapour supply assumed.

## Derivation

### Recover the charging threshold

For unit solid activities and one water equivalent, $K=p_e/p^\circ$. Integrate $d\ln K/dT=\Delta H/(RT^2)$ from the reference point. This gives $\ln(p_e/p_0)=(\Delta H/R)(1/T_0-1/T)$. At the threshold set $p_e=p_v$ and solve for the reciprocal temperature. The standard-state pressure cancels.

### Integrate the finite-duration law

Let $X$ denote fractional dehydration from an initially wet bed. With fixed positive driving factor $g$, separate $dX/(1-X)=kg\,dt$. The left side integrates to $-\ln(1-X)$. Exponentiation gives $X=1-\exp(-kgt)$. In the short-time limit conversion tends to $kgt$, which also gives a useful check on hours versus seconds.

### Convert extent into a service bound

At conversion $X$, the water transferred is $NX$ kmol. Multiplying by 65,000 kJ per kmol gives reaction energy. Divide by 3,600 to obtain kWh. Stored heat cannot exceed either the isothermal kinetic result or the supplied heat after warm-up. Multiply that lesser quantity by the measured useful fraction only after computing storage.

## Go deeper

### Enforce an instantaneous heat ceiling

In A the initial demand is $650(0.7)(0.74427)=338.64$ kW, above 240 kW. Under ideal rate control at fixed temperature use $dX/dt=\min[kg(1-X),P_h/E_r]$. The constant-rate segment ends near $X=0.291$ after about 0.79 h. For the remaining time, $X=1-(1-X_*)\exp[-kg(t-t_*)]$. Substituting the unrounded transition values gives 0.77603 conversion and about 403.54 kWh of useful heat. This falls below the 411.05 kWh integrated ceiling even without bed cooling.

### Specify a useful temperature margin

For 70% dehydration in three hours, $g\geq-\ln(0.30)/2.1=0.5733$. At 10 kPa that requires an equilibrium pressure of at least 23.44 kPa and a bed temperature of about 418.22 K under the kinetic model. Add a measured exchanger approach and check power before selecting a source. The 400 K equilibrium point alone is insufficient.

### Separate capacity loss from a rate change

Run short and long holds at equal vapour pressure and bed temperature. For a long hold with ample heat, a 10% loss of available sites changes the plateau from 650 to 585 kWh. A lower rate coefficient alone preserves the asymptotic plateau. Fit both parameters to time traces with mass and energy residuals and test a withheld hold duration.

## Cool condenser

A 430 K bed can discharge water vapour to a condenser maintaining 10 kPa partial pressure at the bed.

- Charge bed temperature  $T=430\,\text{K}$
- Water vapour partial pressure  $p_v=10\,\text{kPa}$
- Effective rate coefficient  $k=0.7\,\text{1/h}$
- Charge interval  $t_c=3\,\text{h}$
- Cyclable water equivalent  $N=36\,\text{kmol}$
- Heat after warm-up and losses  $P_h=240\,\text{kW}$
- Useful recovery fraction  $f=0.8$

### Equilibrium pressure

Integrate the equilibrium slope with 65,000 J per mol of water and a 10 kPa anchor at 400 K. The gas constant is 8.314 J per mol K.

$$
p_e=10\cdot \exp\left(\frac{65000}{8.314}\cdot \left(\frac{1}{400}-\frac{1}{T}\right)\right)
$$

$$
p_e\approx 10\times \exp\left(\frac{65000}{8.314}\times \left(\frac{1}{400}-\frac{1}{430}\right)\right)
$$

$$
p_e\approx 39.103572\,\text{kPa}
$$

### Equilibrium temperature

Invert the same relation. The pressure ratio must use identical units and the temperature must be absolute.

$$
T_e=\frac{1}{\frac{1}{400}-\frac{8.314}{65000}\cdot \ln\left(\frac{p_v}{10}\right)}
$$

$$
T_e\approx \frac{1}{\frac{1}{400}-\frac{8.314}{65000}\times \ln\left(\frac{10}{10}\right)}
$$

$$
T_e\approx 400\,\text{K}
$$

### Regeneration margin

A positive margin permits dehydration. At zero margin there is no net thermodynamic driving force.

$$
\Delta T=T-T_e
$$

$$
\Delta T\approx 430-400
$$

$$
\Delta T\approx 30\,\text{K}
$$

### Forward driving factor

A wet bed starts fully hydrated. The model only counts forward conversion and cannot hydrate this starting material further.

$$
g=\max\left(0,1-\frac{p_v}{p_e}\right)
$$

$$
g\approx \max\left(0,1-\frac{10}{39.103572}\right)
$$

$$
g\approx 0.74426889
$$

### Kinetic ceiling

Integrate a first-order approach to completion at constant bed temperature and gas composition.

$$
X_k=1-\exp\left((-k)\cdot g\cdot t_c\right)
$$

$$
X_k\approx 1-\exp\left((-0.7)\times 0.74426889\times 3\right)
$$

$$
X_k\approx 0.79048599
$$

### Full reaction inventory

One kmol of water equivalent represents 65,000 kJ of reversible reaction heat. Divide by 3,600 kJ per kWh.

$$
E_r=\frac{N\cdot 65000}{3600}
$$

$$
E_r\approx \frac{36\times 65000}{3600}
$$

$$
E_r\approx 650\,\text{kWh}
$$

### Available reaction heat

Multiplying the available heat rate by charge time gives an upper bound on heat supplied to the reaction.

$$
E_h=P_h\cdot t_c
$$

$$
E_h\approx 240\times 3
$$

$$
E_h\approx 720\,\text{kWh}
$$

### Stored chemical energy

Take the lesser of independent kinetic and heat ceilings. A transient calculation may fall below this bound.

$$
E_s=\min\left(X_k\cdot E_r,E_h\right)
$$

$$
E_s\approx \min\left(0.79048599\times 650,720\right)
$$

$$
E_s\approx 513.81589\,\text{kWh}
$$

### Conversion ceiling

Normalize by the full inventory, excluding sensible heating of the vessel and solid.

$$
X=\frac{E_s}{E_r}
$$

$$
X\approx \frac{513.81589}{650}
$$

$$
X\approx 0.79048599
$$

### Useful heat ceiling

Apply the discharge recovery factor once. Its basis is chemical heat released at the bed, with adequate vapour supply assumed.

$$
E_u=E_s\cdot f
$$

$$
E_u\approx 513.81589\times 0.8
$$

$$
E_u\approx 411.05271\,\text{kWh}
$$

The 30 K equilibrium margin permits dehydration. The isothermal kinetic ceiling is 79.05% after three hours. Available heating exceeds the integrated kinetic demand, so 411.05 kWh is an optimistic useful-heat ceiling. Check instantaneous power before committing this duty.

## Warm condenser

Keep the bed temperature and heating budget unchanged. Raise water vapour partial pressure at the bed to 40 kPa.

- Charge bed temperature  $T=430\,\text{K}$
- Water vapour partial pressure  $p_v=40\,\text{kPa}$
- Effective rate coefficient  $k=0.7\,\text{1/h}$
- Charge interval  $t_c=3\,\text{h}$
- Cyclable water equivalent  $N=36\,\text{kmol}$
- Heat after warm-up and losses  $P_h=240\,\text{kW}$
- Useful recovery fraction  $f=0.8$

### Equilibrium pressure

Integrate the equilibrium slope with 65,000 J per mol of water and a 10 kPa anchor at 400 K. The gas constant is 8.314 J per mol K.

$$
p_e=10\cdot \exp\left(\frac{65000}{8.314}\cdot \left(\frac{1}{400}-\frac{1}{T}\right)\right)
$$

$$
p_e\approx 10\times \exp\left(\frac{65000}{8.314}\times \left(\frac{1}{400}-\frac{1}{430}\right)\right)
$$

$$
p_e\approx 39.103572\,\text{kPa}
$$

### Equilibrium temperature

Invert the same relation. The pressure ratio must use identical units and the temperature must be absolute.

$$
T_e=\frac{1}{\frac{1}{400}-\frac{8.314}{65000}\cdot \ln\left(\frac{p_v}{10}\right)}
$$

$$
T_e\approx \frac{1}{\frac{1}{400}-\frac{8.314}{65000}\times \ln\left(\frac{40}{10}\right)}
$$

$$
T_e\approx 430.53671\,\text{K}
$$

### Regeneration margin

A positive margin permits dehydration. At zero margin there is no net thermodynamic driving force.

$$
\Delta T=T-T_e
$$

$$
\Delta T\approx 430-430.53671
$$

$$
\Delta T\approx -0.53671413\,\text{K}
$$

### Forward driving factor

A wet bed starts fully hydrated. The model only counts forward conversion and cannot hydrate this starting material further.

$$
g=\max\left(0,1-\frac{p_v}{p_e}\right)
$$

$$
g\approx \max\left(0,1-\frac{40}{39.103572}\right)
$$

$$
g\approx 0
$$

### Kinetic ceiling

Integrate a first-order approach to completion at constant bed temperature and gas composition.

$$
X_k=1-\exp\left((-k)\cdot g\cdot t_c\right)
$$

$$
X_k\approx 1-\exp\left((-0.7)\times 0\times 3\right)
$$

$$
X_k\approx 0
$$

### Full reaction inventory

One kmol of water equivalent represents 65,000 kJ of reversible reaction heat. Divide by 3,600 kJ per kWh.

$$
E_r=\frac{N\cdot 65000}{3600}
$$

$$
E_r\approx \frac{36\times 65000}{3600}
$$

$$
E_r\approx 650\,\text{kWh}
$$

### Available reaction heat

Multiplying the available heat rate by charge time gives an upper bound on heat supplied to the reaction.

$$
E_h=P_h\cdot t_c
$$

$$
E_h\approx 240\times 3
$$

$$
E_h\approx 720\,\text{kWh}
$$

### Stored chemical energy

Take the lesser of independent kinetic and heat ceilings. A transient calculation may fall below this bound.

$$
E_s=\min\left(X_k\cdot E_r,E_h\right)
$$

$$
E_s\approx \min\left(0\times 650,720\right)
$$

$$
E_s\approx 0\,\text{kWh}
$$

### Conversion ceiling

Normalize by the full inventory, excluding sensible heating of the vessel and solid.

$$
X=\frac{E_s}{E_r}
$$

$$
X\approx \frac{0}{650}
$$

$$
X\approx 0
$$

### Useful heat ceiling

Apply the discharge recovery factor once. Its basis is chemical heat released at the bed, with adequate vapour supply assumed.

$$
E_u=E_s\cdot f
$$

$$
E_u\approx 0\times 0.8
$$

$$
E_u\approx 0\,\text{kWh}
$$

Equilibrium shifts to 430.54 K. Even 720 kWh of available heat cannot dehydrate the fully hydrated material at 430 K. Verify local vapour pressure or provide a higher bed temperature before expanding inventory.

## Lab

Use a reversible hydration pair as a model. Relate equilibrium to temperature and vapour pressure, then add finite reaction rate, heat removal and incomplete conversion.

Require a positive temperature driving force for dehydration. A margin within one microkelvin of equilibrium counts as zero.

Recoverable heat per cycle and a defensible regeneration temperature range.

## Plant Reality

### Why a hot regeneration bed stops releasing water

The jacket indicates 430 K and the heater has spare capacity. Condensate collection almost stops after a condenser upset. A jacket temperature alone cannot tell whether dehydration is favoured. The reacting solid sees its own temperature and the local partial pressure of water.

### Physical mechanism

Water generated inside a porous bed must travel through particles and voids before it reaches the condenser. Flow resistance can raise local vapour pressure. Endothermic reaction can also cool the bed centre below the jacket. Both effects reduce the distance from equilibrium even at unchanged heater settings.

### Test the direction of reaction at 430 K

#### 1. Use the lesson equilibrium curve with pressure in kPa

$$p_* = 10\exp[\tfrac{65000}{8.314}(\tfrac1{400}-\tfrac1T)]$$

$$10\exp[7818.1(1/400-1/430)]$$

$$p_*(430)=39.10\ \mathrm{kPa}$$

#### 2. Evaluate the dry case at 10 kPa

$$F=\max(0,1-p_v/p_*)$$

$$1-10/39.10$$

$$F=0.744$$

#### 3. Recheck at 40 kPa

$$F=\max(0,1-p_v/p_*)$$

$$\max(0,1-40/39.10)$$

$$F=0$$

### What to measure

Reconcile vapour composition and absolute pressure at the bed with dew-point readings and internal thermocouples. A dry outlet can coexist with a wet core. Compare cumulative condensate with bed mass change and account for liquid held up in the condenser.

### Operating decision

The forward-only model credits no regeneration at 40 kPa. It does not predict the reverse rate. Resolve the pressure and temperature profile before fitting a lower kinetic coefficient. With only 0.90 kPa separating this case from equilibrium, measurement uncertainty may obscure the direction.

## Check your reasoning

### Can the initial bed dehydrate?

The bed sensor reads 430 K and the gas contains 25 mol% water at 120 kPa total.

First calculate 0.25 × 120 = 30 kPa water partial pressure. Compare with 39.10 kPa equilibrium pressure. The forward factor is about 0.233, so charging can begin slowly. Using total pressure would have predicted no charge.

### What useful heat could this represent?

The condenser collects 324 kg water from 36 kmol of possible release. Use 18 kg per kmol and negligible vapour holdup.

Divide 324 by 18 to get 18 kmol transferred. The conversion is 18/36 = 0.50. Half of 650 kWh is 325 kWh, so 80% useful recovery gives 260 kWh. Check discharge temperature before crediting all of it.

### Can better kinetics make the bid feasible?

A source delivers 120 kW to the reaction for three hours. A bid promises 320 kWh useful at 80% recovery.

The source delivers 360 kWh. The useful ceiling is 0.8 × 360 = 288 kWh, leaving at least 32 kWh unmet. Even unlimited reaction rate cannot meet the bid. At least 400 kWh must reach the reaction.

### Is reaching equilibrium enough to store heat?

Start from case A. Set Charge bed temperature = 400 K, Water vapour partial pressure = 10 kPa, Heat after warm-up and losses = 300 kW. Require a positive temperature driving force for dehydration. A margin within one microkelvin of equilibrium counts as zero.

### Equilibrium pressure

Integrate the equilibrium slope with 65,000 J per mol of water and a 10 kPa anchor at 400 K. The gas constant is 8.314 J per mol K.

$$
p_e=10\cdot \exp\left(\frac{65000}{8.314}\cdot \left(\frac{1}{400}-\frac{1}{T}\right)\right)
$$

$$
p_e\approx 10\times \exp\left(\frac{65000}{8.314}\times \left(\frac{1}{400}-\frac{1}{400}\right)\right)
$$

$$
p_e\approx 10\,\text{kPa}
$$

### Equilibrium temperature

Invert the same relation. The pressure ratio must use identical units and the temperature must be absolute.

$$
T_e=\frac{1}{\frac{1}{400}-\frac{8.314}{65000}\cdot \ln\left(\frac{p_v}{10}\right)}
$$

$$
T_e\approx \frac{1}{\frac{1}{400}-\frac{8.314}{65000}\times \ln\left(\frac{10}{10}\right)}
$$

$$
T_e\approx 400\,\text{K}
$$

### Regeneration margin

A positive margin permits dehydration. At zero margin there is no net thermodynamic driving force.

$$
\Delta T=T-T_e
$$

$$
\Delta T\approx 400-400
$$

$$
\Delta T\approx 0\,\text{K}
$$

### Forward driving factor

A wet bed starts fully hydrated. The model only counts forward conversion and cannot hydrate this starting material further.

$$
g=\max\left(0,1-\frac{p_v}{p_e}\right)
$$

$$
g\approx \max\left(0,1-\frac{10}{10}\right)
$$

$$
g\approx 0
$$

### Kinetic ceiling

Integrate a first-order approach to completion at constant bed temperature and gas composition.

$$
X_k=1-\exp\left((-k)\cdot g\cdot t_c\right)
$$

$$
X_k\approx 1-\exp\left((-0.7)\times 0\times 3\right)
$$

$$
X_k\approx 0
$$

### Full reaction inventory

One kmol of water equivalent represents 65,000 kJ of reversible reaction heat. Divide by 3,600 kJ per kWh.

$$
E_r=\frac{N\cdot 65000}{3600}
$$

$$
E_r\approx \frac{36\times 65000}{3600}
$$

$$
E_r\approx 650\,\text{kWh}
$$

### Available reaction heat

Multiplying the available heat rate by charge time gives an upper bound on heat supplied to the reaction.

$$
E_h=P_h\cdot t_c
$$

$$
E_h\approx 300\times 3
$$

$$
E_h\approx 900\,\text{kWh}
$$

### Stored chemical energy

Take the lesser of independent kinetic and heat ceilings. A transient calculation may fall below this bound.

$$
E_s=\min\left(X_k\cdot E_r,E_h\right)
$$

$$
E_s\approx \min\left(0\times 650,900\right)
$$

$$
E_s\approx 0\,\text{kWh}
$$

### Useful heat ceiling

Apply the discharge recovery factor once. Its basis is chemical heat released at the bed, with adequate vapour supply assumed.

$$
E_u=E_s\cdot f
$$

$$
E_u\approx 0\times 0.8
$$

$$
E_u\approx 0\,\text{kWh}
$$

Regeneration margin = 0 K. Useful heat ceiling = 0 kWh. The selected test fails. At equal equilibrium and imposed vapour pressures there is no net driving force in the assumed rate law.

### Does this bed have any positive driving force?

Start from case B. Set Charge bed temperature = 435 K, Water vapour partial pressure = 35 kPa. Require a positive temperature driving force for dehydration. A margin within one microkelvin of equilibrium counts as zero.

### Equilibrium pressure

Integrate the equilibrium slope with 65,000 J per mol of water and a 10 kPa anchor at 400 K. The gas constant is 8.314 J per mol K.

$$
p_e=10\cdot \exp\left(\frac{65000}{8.314}\cdot \left(\frac{1}{400}-\frac{1}{T}\right)\right)
$$

$$
p_e\approx 10\times \exp\left(\frac{65000}{8.314}\times \left(\frac{1}{400}-\frac{1}{435}\right)\right)
$$

$$
p_e\approx 48.192291\,\text{kPa}
$$

### Equilibrium temperature

Invert the same relation. The pressure ratio must use identical units and the temperature must be absolute.

$$
T_e=\frac{1}{\frac{1}{400}-\frac{8.314}{65000}\cdot \ln\left(\frac{p_v}{10}\right)}
$$

$$
T_e\approx \frac{1}{\frac{1}{400}-\frac{8.314}{65000}\times \ln\left(\frac{35}{10}\right)}
$$

$$
T_e\approx 427.3939\,\text{K}
$$

### Regeneration margin

A positive margin permits dehydration. At zero margin there is no net thermodynamic driving force.

$$
\Delta T=T-T_e
$$

$$
\Delta T\approx 435-427.3939
$$

$$
\Delta T\approx 7.606099\,\text{K}
$$

### Forward driving factor

A wet bed starts fully hydrated. The model only counts forward conversion and cannot hydrate this starting material further.

$$
g=\max\left(0,1-\frac{p_v}{p_e}\right)
$$

$$
g\approx \max\left(0,1-\frac{35}{48.192291}\right)
$$

$$
g\approx 0.27374277
$$

### Kinetic ceiling

Integrate a first-order approach to completion at constant bed temperature and gas composition.

$$
X_k=1-\exp\left((-k)\cdot g\cdot t_c\right)
$$

$$
X_k\approx 1-\exp\left((-0.7)\times 0.27374277\times 3\right)
$$

$$
X_k\approx 0.43721624
$$

### Full reaction inventory

One kmol of water equivalent represents 65,000 kJ of reversible reaction heat. Divide by 3,600 kJ per kWh.

$$
E_r=\frac{N\cdot 65000}{3600}
$$

$$
E_r\approx \frac{36\times 65000}{3600}
$$

$$
E_r\approx 650\,\text{kWh}
$$

### Available reaction heat

Multiplying the available heat rate by charge time gives an upper bound on heat supplied to the reaction.

$$
E_h=P_h\cdot t_c
$$

$$
E_h\approx 240\times 3
$$

$$
E_h\approx 720\,\text{kWh}
$$

### Stored chemical energy

Take the lesser of independent kinetic and heat ceilings. A transient calculation may fall below this bound.

$$
E_s=\min\left(X_k\cdot E_r,E_h\right)
$$

$$
E_s\approx \min\left(0.43721624\times 650,720\right)
$$

$$
E_s\approx 284.19056\,\text{kWh}
$$

### Useful heat ceiling

Apply the discharge recovery factor once. Its basis is chemical heat released at the bed, with adequate vapour supply assumed.

$$
E_u=E_s\cdot f
$$

$$
E_u\approx 284.19056\times 0.8
$$

$$
E_u\approx 227.35245\,\text{kWh}
$$

Regeneration margin = 7.6061 K. Useful heat ceiling = 227.352 kWh. The selected test passes. Check available heater power and time separately before treating this heat ceiling as an operating guarantee.

**Pitfall** · Treating the coolant temperature as the bed equilibrium temperature

Measure vapour pressure and invert the solid equilibrium relation. The condenser and bed follow different phase equilibria.

**Pitfall** · Charging the useful fraction against the whole heating bill

Separate reaction energy from warm-up and duct losses first. Include evaporation heat when reporting whole-system performance.

## Practice 1

1.1 · Use case A with Charge bed temperature set to 385 K. Keep the other inputs fixed. Find Regeneration margin (K).

1.2 · Use case A with Charge bed temperature set to 403 K. Keep the other inputs fixed. Find Regeneration margin (K).

1.3 · Use case A with Charge bed temperature set to 422 K. Keep the other inputs fixed. Find Regeneration margin (K).

1.4 · Use case A with Charge bed temperature set to 442 K. Keep the other inputs fixed. Find Regeneration margin (K).

1.5 · Use case A with Charge bed temperature set to 460 K. Keep the other inputs fixed. Find Regeneration margin (K).

## Practice 2

2.1 · Use case B with Water vapour partial pressure set to 4 kPa. Keep the other inputs fixed. Find Equilibrium temperature (K).

2.2 · Use case B with Water vapour partial pressure set to 17 kPa. Keep the other inputs fixed. Find Equilibrium temperature (K).

2.3 · Use case B with Water vapour partial pressure set to 29 kPa. Keep the other inputs fixed. Find Equilibrium temperature (K).

2.4 · Use case B with Water vapour partial pressure set to 42 kPa. Keep the other inputs fixed. Find Equilibrium temperature (K).

2.5 · Use case B with Water vapour partial pressure set to 54 kPa. Keep the other inputs fixed. Find Equilibrium temperature (K).

## Knowledge check

1. Which pressure belongs in the ideal dehydration reaction quotient?

- A. Total pressure of the purge stream
- B. Hydraulic pressure of coolant
- C. Local water partial pressure
- D. Pressure drop across the bed

2. What happens as bed temperature approaches the equilibrium value from above at fixed vapour pressure?

- A. The reaction enthalpy becomes zero
- B. The entire inventory converts instantly
- C. The forward driving factor tends to zero
- D. The useful fraction becomes unity

3. Which measurement most directly tracks completed dehydration in a closed, dry transfer line with negligible holdup?

- A. Maximum coolant pressure
- B. Installed heater capacity
- C. Peak wall temperature
- D. Increase in collected water mass

4. What duty must a closed store obtain during hydration from liquid inventory?

- A. Heat to evaporate the stored water
- B. Heat to dry the bed during the same step
- C. A fresh charge of reaction sites
- D. Compression work fixed by the solid mass

5. Given Water vapour partial pressure = 41 kPa, find Equilibrium temperature.

- A. 577.8719 K
- B. 431.123 K
- C. 415.0499 K
- D. 373.0681 K

6. Given Cyclable water equivalent = 57 kmol, find Full reaction inventory.

- A. 935.6061 kWh
- B. 1782.569 kWh
- C. 594.1897 kWh
- D. 1029.167 kWh

7. Given Heat after warm-up and losses = 205 kW, Charge interval = 7 h, find Available reaction heat.

- A. 1435 kWh
- B. 205 kWh
- C. 828.4976 kWh
- D. 2485.493 kWh

8. Given Stored chemical energy = 275 kWh, Useful recovery fraction = 0.5, find Useful heat ceiling.

- A. 79.38566 kWh
- B. 137.5 kWh
- C. 275 kWh
- D. 550 kWh

## Research extension

Build a two-zone bed model with a measured wall-to-core conductance. Fit it on one charge trace, then predict condensate mass and core temperature on another at changed coolant temperature. Report integrated mass closure and whether uncertainty in conductance could reverse a 70% conversion decision.

## References

- [Energies · Review of salt hydrate thermochemical storage](https://www.mdpi.com/1996-1073/18/10/2643)
- [Chemistry LibreTexts · The van ’t Hoff equation](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Physical_Chemistry_%28LibreTexts%29/26%253A_Chemical_Equilibrium/26.07%253A_The_van_%27t_Hoff_Equation)

# EST09 · Pumped hydro and compressed air

## Which energy inputs belong in the round-trip calculation?

- Integrate hydraulic work when two reservoir levels move during discharge.
- Reconcile stage temperatures, compression electricity and external heating.
- Compare mechanical stores at equal delivered electrical energy.
- Diagnose an apparent electrical return above unity with an expanded first-law boundary.

## The geometry determines the stored work

At the top of a discharge, a full upper reservoir and a low tailwater level create the largest elevation difference. The last cubic metre often sees less head because both free surfaces have moved. Multiplying initial head by the entire volume overstates stored work. A survey gives elevation as a function of contained volume. Two surveys are needed when both levels move significantly.

Start with equal volume withdrawn and returned over a complete cycle. The potential energy gained in pumping then equals the potential energy lost on discharge. The electrical meters will disagree because piping and machines dissipate work on both passes.

![EST09 · Pumped hydro and compressed air](EST09_equipment.svg)

Moving water changes the head during discharge. Integrate hydraulic work over the draw. Intercooling rejects heat during charging. A cavern stores compressed gas between runs. Any outside fuel adds energy at discharge. Meter it separately from charging electricity.

## Friction changes sign in the head account

At constant flow, pumping must overcome the elevation rise plus the head dissipated in the conduit. On generation, only the elevation fall remaining after the same dissipation reaches the turbine. Friction always consumes mechanical energy. Its opposite signs in the machine head equations follow from reversing the direction of useful work.

If the turbine and pump have different optimum flows, the friction head can differ substantially between passes. Increasing power by doubling flow approximately quadruples friction head at fixed friction factor. High discharge power can consume stored water more quickly and return less total electrical energy.

![EST09 · Pumped hydro and compressed air](EST09_detail.svg)

A hot expander can return more electricity than charging consumed because fuel also enters.

## A compressed gas also stores a thermal history

Air warms during compression. Removing that heat between stages lowers the next stage’s inlet specific volume and its compression work. Aftercooling makes storage near ambient temperature possible. In this example the cooler heat is rejected. A design with a separate thermal store would track its losses, temperature layers and ability to reheat the air on demand.

A pressure-compensated gas space changes volume as air moves. This example approximates a fixed storage pressure and returns the compensation mechanism to its starting state. A fixed cavern would follow a different pressure path and force both machine trains through varying pressure ratios.

![EST09 · Pumped hydro and compressed air](EST09_study.svg)

Vary Overall air pressure ratio with the remaining inputs fixed at A or B. Markers show the two specified cases. A higher pressure ratio lowers electrical output per unit of charging electricity in both cases. Including fuel gives a falling yield at 300 K and a broad maximum near a ratio of 54 at 700 K.

## Reheat changes the service being purchased

Expansion reduces temperature. Restoring the second inlet to 300 K already requires heat in the low-temperature case. Raising both inlets increases the expansion enthalpy drop at the same pressure ratio. A power meter downstream of the generator records the larger output without identifying whether its source was earlier charging or contemporaneous fuel.

Draw a boundary around compressor, store, heater and expander. Include purchased fuel on a lower-heating-value basis and mark where hot exhaust crosses the boundary. If external waste heat replaces fuel, report its quantity, temperature and alternative use. Zero purchase price does not imply zero heat input.

The stage outlet in case A is at 206 K, which is about −67 °C. Ordinary carbon steel can become brittle at such temperatures and break suddenly. Every part that the cold air can reach needs a material rated for its lowest temperature, including during start-up and faults. Real air also carries moisture. The moisture can freeze and block or damage valves, piping and the expander. The dry-air model does not show this ice. Qualified engineers must review the materials and the air drying.

![Reheat between two air expanders](EST09_principle.svg)

**Figure 4 · Reheat between two air expanders.** Read from left to right. The first expansion cools the gas. A heater restores the second inlet to the first inlet temperature. The 700 K case also needs preheating from 300 K. Fuel input includes the 90% heater efficiency.

## Normalize before selecting equipment

Inventory, power and duration are independent design choices. An air throughput of 20 tonnes fixes the energy calculation but leaves discharge time unspecified. Delivering that mass in half the time doubles the required average mass flow and changes component operating points. A reservoir and penstock have the same distinction.

For an equal-service comparison, divide inputs by delivered electrical output, then multiply by the target MWh. Check that machine ratings, heating rate and available inventory permit the resulting schedule. Total first-law yield is one diagnostic. A dispatch decision also needs time-specific electricity prices, fuel cost, available heat and a replacement service for outages.

![Why output can exceed charging electricity](EST09_decision.svg)

**Figure 5 · Why output can exceed charging electricity.** The same 20 tonnes of air require 2,444.7 kWh of compression electricity. The hot case has a second energy input. Counting its fuel lowers the apparent 100.18% electricity ratio to a 38.96% first-law yield.

![Operating map · Air output per charging electricity](EST09_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Overall air pressure ratio and vertically for Air inlet to each expander. Illustrative efficiency target of 35% on electricity plus fuel input. This is a comparison criterion. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Two equal air stages operate between fixed pressure boundaries with complete intercooling and aftercooling. Air storage is an ideal pressure-compensated buffer at 300 K with reversible compensation over a cycle. A rigid cavern with variable pressure requires a transient gas balance. The model assumes dry ideal air, independent charge and discharge trains, no air leakage, no auxiliaries and no recovery of compression heat.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $r$ | Overall air pressure ratio | 1 | ratio |
| $T_h$ | Air inlet to each expander | K | hot |
| $m_a$ | Air throughput | t | air |
| $V$ | Water transferred | m³ | volume |
| $H_0$ | Initial gross head | m | head |
| $\Delta H$ | Head decrease over draw | m | drop |
| $h_f$ | Head loss per pass | m | loss |
| $H_m$ | Mean gross head | m | mean |
| $E_p$ | Pump electrical input | kWh | pump |
| $E_w$ | Hydro electrical output | kWh | hydro |
| $a$ | Stage temperature ratio | 1 | factor |
| $C_a$ | Air heat capacity | kWh/K | thermal |
| $E_c$ | Compression electricity | kWh | work |
| $T_x$ | Stage outlet temperature | K | cold |
| $E_a$ | Air electrical output | kWh | output |
| $Q_h$ | External heating duty | kWh | outside |
| $F$ | Heater fuel input on LHV basis | kWh | fuel |
| $R_e$ | Air output per charging electricity | % | apparent |
| $R_f$ | Air output per total input | % | combined |

Density times volume times gravitational acceleration times head is in joules. Divide by 3.6 million for kWh before comparing with compressor electricity.

$$
H_m=H_0-\frac{\Delta H}{2}
$$

A linear fall with transferred volume makes the arithmetic mean exact for the potential energy integral.

$$
E_p=\frac{9.81\cdot V\cdot \left(H_m+h_f\right)}{3600\cdot 0.88}
$$

Water density of 1,000 kg per cubic metre makes 9.81 the specific weight in kN per cubic metre. Add friction and divide by a wire-to-water efficiency of 0.88 and 3,600 kJ per kWh.

$$
E_w=\frac{9.81\cdot V\cdot \left(H_m-h_f\right)\cdot 0.9}{3600}
$$

Friction reduces the turbine head. The water-to-wire efficiency is 0.90.

$$
a={r}^{\frac{1}{7}}
$$

Split pressure equally on a logarithmic scale. Each stage sees the square root of the overall ratio. For an ideal gas with heat capacity ratio 1.4 the combined exponent is 1/7.

$$
C_a=\frac{m_a\cdot 1000\cdot 1.005}{3600}
$$

Convert tonnes to kg, use 1.005 kJ per kg K for ideal air and convert kJ to kWh.

$$
E_c=\frac{2\cdot C_a\cdot 300\cdot \left(a-1\right)}{0.8}
$$

Both compressors receive air at 300 K with 80% isentropic efficiency. Ideal electric drives are assumed.

$$
T_x=T_h\cdot \left(1-0.85\cdot \left(1-\frac{1}{a}\right)\right)
$$

Apply 85% isentropic expansion efficiency to the ideal temperature decrease in each of two stages.

$$
E_a=2\cdot C_a\cdot \left(T_h-T_x\right)
$$

The second expander receives air reheated to the first inlet temperature. An ideal generator makes the total enthalpy drop electrical output.

$$
Q_h=C_a\cdot \left(T_h-300+T_h-T_x\right)
$$

Add preheating from 300 K and interstage reheating. Neither comes from the rejected compression heat in this case.

$$
F=\frac{Q_h}{0.9}
$$

Assume all external heat comes from a heater transferring 90% of the lower heating value into air.

$$
R_e=\frac{100\cdot E_a}{E_c}
$$

This ratio credits externally supplied heat to electrical storage. Use it only to diagnose a missing boundary term.

$$
R_f=\frac{100\cdot E_a}{E_c+F}
$$

Include LHV fuel energy as well as purchased electricity. This first-law yield does not assign equal economic or work value to each input.

## Derivation

### Integrate changing head

Let $v$ be the volume already withdrawn. With $H(v)=H_0-\Delta H\,v/V$, integrate $dE=\rho gH(v)\,dv$ over the full draw. The result is $\rho g V(H_0-\Delta H/2)$. For constant friction and efficiencies, the electrical return fraction is $\eta_p\eta_t(H_m-h_f)/(H_m+h_f)$. It approaches the product of machine efficiencies only as friction vanishes.

### Choose the intermediate pressure

For ideal gas heat-capacity ratio 1.4, the isentropic outlet temperature is proportional to the pressure ratio raised to 2/7. At equal inlet temperatures stage work depends on $u^{2/7}+(r/u)^{2/7}-2$ where $u$ is first-stage ratio. The two positive power terms have fixed product. Their sum is minimum when equal, so $u=\sqrt r$ and each temperature ratio is $r^{1/7}$.

### Close the expander energy balance

Let $C_a$ be the air inventory heat capacity and $T_x$ the actual outlet temperature of each stage. The air receives $C_a(T_h-300)$ before expansion and $C_a(T_h-T_x)$ between stages. Subtract the two-stage output $2C_a(T_h-T_x)$ to obtain $C_a(T_x-300)$ in exhaust enthalpy relative to intake. A negative result identifies a cold exhaust stream.

## Go deeper

### Track storage pressure during discharge

For a rigid, well-mixed insulated cavern, $d(mc_vT)=c_pT\,dm$ during withdrawal with signed mass change. Thus $dT/T=(\gamma-1)dm/m$. Integration gives $p/p_0=(m/m_0)^\gamma$. At half mass and $\gamma=1.4$, pressure falls to 37.9% of its initial value. A fixed-pressure expander calculation misses that loss of driving force.

### Test a heat-recovery claim

The compressor outlet is about 519 K in both cases. A passive thermal store charged from that stream cannot supply 700 K air even with perfect insulation. If an exchanger requires 20 K of approach at its hot end, air could reach at most about 499 K from this source. A supplemental heater would still be required in B.

### Move to equal electricity service

Hydro consumes about 1.396 MWh per returned MWh. In B, divide compressor electricity and fuel separately by 2,449.14 kWh. The air pathway requires about 0.998 MWh of electricity and 1.569 MWh of fuel per electrical MWh returned. Multiply these figures by their respective prices before comparing variable expenses. A heat-recovery route changes both terms.

## Low-temperature expansion

Aftercool the compressed air to 300 K, then supply both expanders at 300 K. Count the heater that restores temperature between stages.

- Overall air pressure ratio  $r=25$
- Air inlet to each expander  $T_h=300\,\text{K}$
- Air throughput  $m_a=20\,\text{t}$
- Water transferred  $V=3000\,\text{m³}$
- Initial gross head  $H_0=180\,\text{m}$
- Head decrease over draw  $\Delta H=40\,\text{m}$
- Head loss per pass  $h_f=8\,\text{m}$

### Mean gross head

A linear fall with transferred volume makes the arithmetic mean exact for the potential energy integral.

$$
H_m=H_0-\frac{\Delta H}{2}
$$

$$
H_m\approx 180-\frac{40}{2}
$$

$$
H_m\approx 160\,\text{m}
$$

### Pump electrical input

Water density of 1,000 kg per cubic metre makes 9.81 the specific weight in kN per cubic metre. Add friction and divide by a wire-to-water efficiency of 0.88 and 3,600 kJ per kWh.

$$
E_p=\frac{9.81\cdot V\cdot \left(H_m+h_f\right)}{3600\cdot 0.88}
$$

$$
E_p\approx \frac{9.81\times 3000\times \left(160+8\right)}{3600\times 0.88}
$$

$$
E_p\approx 1560.6818\,\text{kWh}
$$

### Hydro electrical output

Friction reduces the turbine head. The water-to-wire efficiency is 0.90.

$$
E_w=\frac{9.81\cdot V\cdot \left(H_m-h_f\right)\cdot 0.9}{3600}
$$

$$
E_w\approx \frac{9.81\times 3000\times \left(160-8\right)\times 0.9}{3600}
$$

$$
E_w\approx 1118.34\,\text{kWh}
$$

### Stage temperature ratio

Split pressure equally on a logarithmic scale. Each stage sees the square root of the overall ratio. For an ideal gas with heat capacity ratio 1.4 the combined exponent is 1/7.

$$
a={r}^{\frac{1}{7}}
$$

$$
a\approx {25}^{\frac{1}{7}}
$$

$$
a\approx 1.5838196
$$

### Air heat capacity

Convert tonnes to kg, use 1.005 kJ per kg K for ideal air and convert kJ to kWh.

$$
C_a=\frac{m_a\cdot 1000\cdot 1.005}{3600}
$$

$$
C_a\approx \frac{20\times 1000\times 1.005}{3600}
$$

$$
C_a\approx 5.5833333\,\text{kWh/K}
$$

### Compression electricity

Both compressors receive air at 300 K with 80% isentropic efficiency. Ideal electric drives are assumed.

$$
E_c=\frac{2\cdot C_a\cdot 300\cdot \left(a-1\right)}{0.8}
$$

$$
E_c\approx \frac{2\times 5.5833333\times 300\times \left(1.5838196-1\right)}{0.8}
$$

$$
E_c\approx 2444.7446\,\text{kWh}
$$

### Stage outlet temperature

Apply 85% isentropic expansion efficiency to the ideal temperature decrease in each of two stages.

$$
T_x=T_h\cdot \left(1-0.85\cdot \left(1-\frac{1}{a}\right)\right)
$$

$$
T_x\approx 300\times \left(1-0.85\times \left(1-\frac{1}{1.5838196}\right)\right)
$$

$$
T_x\approx 206.00318\,\text{K}
$$

### Air electrical output

The second expander receives air reheated to the first inlet temperature. An ideal generator makes the total enthalpy drop electrical output.

$$
E_a=2\cdot C_a\cdot \left(T_h-T_x\right)
$$

$$
E_a\approx 2\times 5.5833333\times \left(300-206.00318\right)
$$

$$
E_a\approx 1049.6311\,\text{kWh}
$$

### External heating duty

Add preheating from 300 K and interstage reheating. Neither comes from the rejected compression heat in this case.

$$
Q_h=C_a\cdot \left(T_h-300+T_h-T_x\right)
$$

$$
Q_h\approx 5.5833333\times \left(300-300+300-206.00318\right)
$$

$$
Q_h\approx 524.81556\,\text{kWh}
$$

### Heater fuel input on LHV basis

Assume all external heat comes from a heater transferring 90% of the lower heating value into air.

$$
F=\frac{Q_h}{0.9}
$$

$$
F\approx \frac{524.81556}{0.9}
$$

$$
F\approx 583.1284\,\text{kWh}
$$

### Air output per charging electricity

This ratio credits externally supplied heat to electrical storage. Use it only to diagnose a missing boundary term.

$$
R_e=\frac{100\cdot E_a}{E_c}
$$

$$
R_e\approx \frac{100\times 1049.6311}{2444.7446}
$$

$$
R_e\approx 42.934182\,\text{\%}
$$

### Air output per total input

Include LHV fuel energy as well as purchased electricity. This first-law yield does not assign equal economic or work value to each input.

$$
R_f=\frac{100\cdot E_a}{E_c+F}
$$

$$
R_f\approx \frac{100\times 1049.6311}{2444.7446+583.1284}
$$

$$
R_f\approx 34.665625\,\text{\%}
$$

Hydro returns 1,118.34 kWh from 1,560.68 kWh. Air returns 1,049.63 kWh from 2,444.74 kWh of electricity plus 583.13 kWh of fuel. Even heating only between stages incurs an external debit under the specified supply arrangement.

## Fuel-assisted expansion

Raise both expansion inlet temperatures to 700 K with an external heater. Keep the air inventory and hydro cycle fixed.

- Overall air pressure ratio  $r=25$
- Air inlet to each expander  $T_h=700\,\text{K}$
- Air throughput  $m_a=20\,\text{t}$
- Water transferred  $V=3000\,\text{m³}$
- Initial gross head  $H_0=180\,\text{m}$
- Head decrease over draw  $\Delta H=40\,\text{m}$
- Head loss per pass  $h_f=8\,\text{m}$

### Mean gross head

A linear fall with transferred volume makes the arithmetic mean exact for the potential energy integral.

$$
H_m=H_0-\frac{\Delta H}{2}
$$

$$
H_m\approx 180-\frac{40}{2}
$$

$$
H_m\approx 160\,\text{m}
$$

### Pump electrical input

Water density of 1,000 kg per cubic metre makes 9.81 the specific weight in kN per cubic metre. Add friction and divide by a wire-to-water efficiency of 0.88 and 3,600 kJ per kWh.

$$
E_p=\frac{9.81\cdot V\cdot \left(H_m+h_f\right)}{3600\cdot 0.88}
$$

$$
E_p\approx \frac{9.81\times 3000\times \left(160+8\right)}{3600\times 0.88}
$$

$$
E_p\approx 1560.6818\,\text{kWh}
$$

### Hydro electrical output

Friction reduces the turbine head. The water-to-wire efficiency is 0.90.

$$
E_w=\frac{9.81\cdot V\cdot \left(H_m-h_f\right)\cdot 0.9}{3600}
$$

$$
E_w\approx \frac{9.81\times 3000\times \left(160-8\right)\times 0.9}{3600}
$$

$$
E_w\approx 1118.34\,\text{kWh}
$$

### Stage temperature ratio

Split pressure equally on a logarithmic scale. Each stage sees the square root of the overall ratio. For an ideal gas with heat capacity ratio 1.4 the combined exponent is 1/7.

$$
a={r}^{\frac{1}{7}}
$$

$$
a\approx {25}^{\frac{1}{7}}
$$

$$
a\approx 1.5838196
$$

### Air heat capacity

Convert tonnes to kg, use 1.005 kJ per kg K for ideal air and convert kJ to kWh.

$$
C_a=\frac{m_a\cdot 1000\cdot 1.005}{3600}
$$

$$
C_a\approx \frac{20\times 1000\times 1.005}{3600}
$$

$$
C_a\approx 5.5833333\,\text{kWh/K}
$$

### Compression electricity

Both compressors receive air at 300 K with 80% isentropic efficiency. Ideal electric drives are assumed.

$$
E_c=\frac{2\cdot C_a\cdot 300\cdot \left(a-1\right)}{0.8}
$$

$$
E_c\approx \frac{2\times 5.5833333\times 300\times \left(1.5838196-1\right)}{0.8}
$$

$$
E_c\approx 2444.7446\,\text{kWh}
$$

### Stage outlet temperature

Apply 85% isentropic expansion efficiency to the ideal temperature decrease in each of two stages.

$$
T_x=T_h\cdot \left(1-0.85\cdot \left(1-\frac{1}{a}\right)\right)
$$

$$
T_x\approx 700\times \left(1-0.85\times \left(1-\frac{1}{1.5838196}\right)\right)
$$

$$
T_x\approx 480.6741\,\text{K}
$$

### Air electrical output

The second expander receives air reheated to the first inlet temperature. An ideal generator makes the total enthalpy drop electrical output.

$$
E_a=2\cdot C_a\cdot \left(T_h-T_x\right)
$$

$$
E_a\approx 2\times 5.5833333\times \left(700-480.6741\right)
$$

$$
E_a\approx 2449.1393\,\text{kWh}
$$

### External heating duty

Add preheating from 300 K and interstage reheating. Neither comes from the rejected compression heat in this case.

$$
Q_h=C_a\cdot \left(T_h-300+T_h-T_x\right)
$$

$$
Q_h\approx 5.5833333\times \left(700-300+700-480.6741\right)
$$

$$
Q_h\approx 3457.903\,\text{kWh}
$$

### Heater fuel input on LHV basis

Assume all external heat comes from a heater transferring 90% of the lower heating value into air.

$$
F=\frac{Q_h}{0.9}
$$

$$
F\approx \frac{3457.903}{0.9}
$$

$$
F\approx 3842.1144\,\text{kWh}
$$

### Air output per charging electricity

This ratio credits externally supplied heat to electrical storage. Use it only to diagnose a missing boundary term.

$$
R_e=\frac{100\cdot E_a}{E_c}
$$

$$
R_e\approx \frac{100\times 2449.1393}{2444.7446}
$$

$$
R_e\approx 100.17976\,\text{\%}
$$

### Air output per total input

Include LHV fuel energy as well as purchased electricity. This first-law yield does not assign equal economic or work value to each input.

$$
R_f=\frac{100\cdot E_a}{E_c+F}
$$

$$
R_f\approx \frac{100\times 2449.1393}{2444.7446+3842.1144}
$$

$$
R_f\approx 38.956485\,\text{\%}
$$

The air train appears to return 100.18% of compression electricity, yet consumes 3,842.11 kWh of fuel in addition. Its total first-law yield is 38.96%. Classify this service as combined storage and fuel conversion and price both inputs.

## Lab

Integrate hydraulic work over a changing head. Compare compressed-air expansion at two inlet temperatures and account separately for electricity and outside fuel. State the missing cavern and compressor data needed for detailed design.

Illustrative efficiency target of 35% on electricity plus fuel input. This is a comparison criterion.

Comparable net electrical output, loss accounts and limits on comparing fuel-assisted cycles.

## Plant Reality

### When a compressed-air plant appears to return more electricity than it bought

The generation meter records 2,449.1 kWh after the compressors consumed 2,444.7 kWh. The operator asks whether the meters are reversed. First trace the reheater. Expanding air cools, and raising the inlet temperature before each expansion stage increases the work delivered by the same mass of air.

### Physical mechanism

The extra work comes with a thermal input. Electricity divided by compressor electricity alone answers a power-purchase question. For a first-law comparison with pumped water, include the fuel crossing the plant boundary. Keep the fuel heating-value convention consistent with the heater efficiency.

### Close the reheated cycle

#### 1. Calculate the electricity-only ratio

$$r_e=100E_{\rm out}/E_c$$

$$100(2449.1/2444.7)$$

$$r_e=100.18\%$$

#### 2. Recover the fuel input from heat transferred at 90% efficiency

$$E_f=Q_{\rm air}/\eta_h$$

$$3457.9/0.90$$

$$E_f=3842.1\ \mathrm{kWh_{LHV}}$$

#### 3. Recalculate on total purchased energy

$$\eta=100E_{\rm out}/(E_c+E_f)$$

$$100(2449.1/6286.8)$$

$$\eta=38.96\%$$

### What to measure

Compare start and end cavern mass and temperature along with the compressor, fuel and generator totals. Equal pressure can hide different air inventories at different temperatures. An inventory drawdown can inflate apparent recovery even without an increase in reheat.

### Operating decision

If recovered process heat replaces fuel, report its source temperature, coincident availability and competing uses. Compare the two plants on delivered electricity, fuel use and operating cost separately. A single energy ratio assigns equal weight to heat and electricity regardless of their ability to do work.

## Check your reasoning

### How much does using the initial head overstate gross energy?

Reservoir surveys show 180 m initial head and 140 m final head with a linear volume relation.

The mean is 160 m. The excess is 20 m relative to the true mean, giving 20/160 = 12.5%. For 3,000 cubic metres the excess gross energy is 9.81 × 3,000 × 20/3,600 = 163.5 kWh. Correct the geometry before adjusting turbine efficiency.

### Can a single 95% pipe factor represent the complete cycle?

The operator logs 8 m friction head and a mean gross head of 160 m.

The turbine sees 152 m and the pump supplies 168 m. Their head ratio is 152/168 = 0.9048. A 95% factor describes only the generation-side deduction. With both machine efficiencies the total return is 71.66%.

### Does the apparent surplus violate energy conservation?

A dispatch report records 2,449 kWh exported and 2,445 kWh imported for compression.

Add approximately 3,842 kWh of fuel to the 2,445 kWh charging input. Compare the 2,449 kWh export with about 6,287 kWh total input. The yield is about 39%. Follow cooler rejection, heater losses and exhaust enthalpy to close the balance.

### Which input is omitted from the electrical ratio?

Start from case A. Set Overall air pressure ratio = 16, Air inlet to each expander = 450 K. Illustrative efficiency target of 35% on electricity plus fuel input. This is a comparison criterion.

### Stage temperature ratio

Split pressure equally on a logarithmic scale. Each stage sees the square root of the overall ratio. For an ideal gas with heat capacity ratio 1.4 the combined exponent is 1/7.

$$
a={r}^{\frac{1}{7}}
$$

$$
a\approx {16}^{\frac{1}{7}}
$$

$$
a\approx 1.4859943
$$

### Air heat capacity

Convert tonnes to kg, use 1.005 kJ per kg K for ideal air and convert kJ to kWh.

$$
C_a=\frac{m_a\cdot 1000\cdot 1.005}{3600}
$$

$$
C_a\approx \frac{20\times 1000\times 1.005}{3600}
$$

$$
C_a\approx 5.5833333\,\text{kWh/K}
$$

### Compression electricity

Both compressors receive air at 300 K with 80% isentropic efficiency. Ideal electric drives are assumed.

$$
E_c=\frac{2\cdot C_a\cdot 300\cdot \left(a-1\right)}{0.8}
$$

$$
E_c\approx \frac{2\times 5.5833333\times 300\times \left(1.4859943-1\right)}{0.8}
$$

$$
E_c\approx 2035.1011\,\text{kWh}
$$

### Stage outlet temperature

Apply 85% isentropic expansion efficiency to the ideal temperature decrease in each of two stages.

$$
T_x=T_h\cdot \left(1-0.85\cdot \left(1-\frac{1}{a}\right)\right)
$$

$$
T_x\approx 450\times \left(1-0.85\times \left(1-\frac{1}{1.4859943}\right)\right)
$$

$$
T_x\approx 324.90341\,\text{K}
$$

### Air electrical output

The second expander receives air reheated to the first inlet temperature. An ideal generator makes the total enthalpy drop electrical output.

$$
E_a=2\cdot C_a\cdot \left(T_h-T_x\right)
$$

$$
E_a\approx 2\times 5.5833333\times \left(450-324.90341\right)
$$

$$
E_a\approx 1396.9119\,\text{kWh}
$$

### External heating duty

Add preheating from 300 K and interstage reheating. Neither comes from the rejected compression heat in this case.

$$
Q_h=C_a\cdot \left(T_h-300+T_h-T_x\right)
$$

$$
Q_h\approx 5.5833333\times \left(450-300+450-324.90341\right)
$$

$$
Q_h\approx 1535.956\,\text{kWh}
$$

### Heater fuel input on LHV basis

Assume all external heat comes from a heater transferring 90% of the lower heating value into air.

$$
F=\frac{Q_h}{0.9}
$$

$$
F\approx \frac{1535.956}{0.9}
$$

$$
F\approx 1706.6177\,\text{kWh}
$$

### Air output per charging electricity

This ratio credits externally supplied heat to electrical storage. Use it only to diagnose a missing boundary term.

$$
R_e=\frac{100\cdot E_a}{E_c}
$$

$$
R_e\approx \frac{100\times 1396.9119}{2035.1011}
$$

$$
R_e\approx 68.64091\,\text{\%}
$$

### Air output per total input

Include LHV fuel energy as well as purchased electricity. This first-law yield does not assign equal economic or work value to each input.

$$
R_f=\frac{100\cdot E_a}{E_c+F}
$$

$$
R_f\approx \frac{100\times 1396.9119}{2035.1011+1706.6177}
$$

$$
R_f\approx 37.333428\,\text{\%}
$$

Air output per total input = 37.3334 %. Air output per charging electricity = 68.6409 %. The selected test passes. The electrical ratio omits the external fuel input used to condition the expanding air.

### Can the electrical ratio alone establish the combined yield?

Start from case B. Set Overall air pressure ratio = 40, Air inlet to each expander = 610 K. Illustrative efficiency target of 35% on electricity plus fuel input. This is a comparison criterion.

### Stage temperature ratio

Split pressure equally on a logarithmic scale. Each stage sees the square root of the overall ratio. For an ideal gas with heat capacity ratio 1.4 the combined exponent is 1/7.

$$
a={r}^{\frac{1}{7}}
$$

$$
a\approx {40}^{\frac{1}{7}}
$$

$$
a\approx 1.693814
$$

### Air heat capacity

Convert tonnes to kg, use 1.005 kJ per kg K for ideal air and convert kJ to kWh.

$$
C_a=\frac{m_a\cdot 1000\cdot 1.005}{3600}
$$

$$
C_a\approx \frac{20\times 1000\times 1.005}{3600}
$$

$$
C_a\approx 5.5833333\,\text{kWh/K}
$$

### Compression electricity

Both compressors receive air at 300 K with 80% isentropic efficiency. Ideal electric drives are assumed.

$$
E_c=\frac{2\cdot C_a\cdot 300\cdot \left(a-1\right)}{0.8}
$$

$$
E_c\approx \frac{2\times 5.5833333\times 300\times \left(1.693814-1\right)}{0.8}
$$

$$
E_c\approx 2905.346\,\text{kWh}
$$

### Stage outlet temperature

Apply 85% isentropic expansion efficiency to the ideal temperature decrease in each of two stages.

$$
T_x=T_h\cdot \left(1-0.85\cdot \left(1-\frac{1}{a}\right)\right)
$$

$$
T_x\approx 610\times \left(1-0.85\times \left(1-\frac{1}{1.693814}\right)\right)
$$

$$
T_x\approx 397.6139\,\text{K}
$$

### Air electrical output

The second expander receives air reheated to the first inlet temperature. An ideal generator makes the total enthalpy drop electrical output.

$$
E_a=2\cdot C_a\cdot \left(T_h-T_x\right)
$$

$$
E_a\approx 2\times 5.5833333\times \left(610-397.6139\right)
$$

$$
E_a\approx 2371.6448\,\text{kWh}
$$

### External heating duty

Add preheating from 300 K and interstage reheating. Neither comes from the rejected compression heat in this case.

$$
Q_h=C_a\cdot \left(T_h-300+T_h-T_x\right)
$$

$$
Q_h\approx 5.5833333\times \left(610-300+610-397.6139\right)
$$

$$
Q_h\approx 2916.6557\,\text{kWh}
$$

### Heater fuel input on LHV basis

Assume all external heat comes from a heater transferring 90% of the lower heating value into air.

$$
F=\frac{Q_h}{0.9}
$$

$$
F\approx \frac{2916.6557}{0.9}
$$

$$
F\approx 3240.7286\,\text{kWh}
$$

### Air output per charging electricity

This ratio credits externally supplied heat to electrical storage. Use it only to diagnose a missing boundary term.

$$
R_e=\frac{100\cdot E_a}{E_c}
$$

$$
R_e\approx \frac{100\times 2371.6448}{2905.346}
$$

$$
R_e\approx 81.630373\,\text{\%}
$$

### Air output per total input

Include LHV fuel energy as well as purchased electricity. This first-law yield does not assign equal economic or work value to each input.

$$
R_f=\frac{100\cdot E_a}{E_c+F}
$$

$$
R_f\approx \frac{100\times 2371.6448}{2905.346+3240.7286}
$$

$$
R_f\approx 38.58796\,\text{\%}
$$

Air output per total input = 38.588 %. Air output per charging electricity = 81.6304 %. The selected test passes. Count the fuel input as well as the electricity used during compression. The two ratios describe different boundaries.

**Pitfall** · Using the geometric mean of the two reservoir heads

Integrate head against displaced volume. Linear elevation curves give an arithmetic mean. Geometric means enter the ideal two-stage pressure split instead.

**Pitfall** · Assigning zero heat to both expanders when inlet equals ambient

The first discharge can be colder than ambient. Calculate interstage heat from the measured outlet and reheat target.

## Practice 1

1.1 · Use case A with Overall air pressure ratio set to 9. Keep the other inputs fixed. Find Air output per charging electricity (%).

1.2 · Use case A with Overall air pressure ratio set to 23. Keep the other inputs fixed. Find Air output per charging electricity (%).

1.3 · Use case A with Overall air pressure ratio set to 37. Keep the other inputs fixed. Find Air output per charging electricity (%).

1.4 · Use case A with Overall air pressure ratio set to 50. Keep the other inputs fixed. Find Air output per charging electricity (%).

1.5 · Use case A with Overall air pressure ratio set to 64. Keep the other inputs fixed. Find Air output per charging electricity (%).

## Practice 2

2.1 · Use case B with Air inlet to each expander set to 310 K. Keep the other inputs fixed. Find Air electrical output (kWh).

2.2 · Use case B with Air inlet to each expander set to 410 K. Keep the other inputs fixed. Find Air electrical output (kWh).

2.3 · Use case B with Air inlet to each expander set to 500 K. Keep the other inputs fixed. Find Air electrical output (kWh).

2.4 · Use case B with Air inlet to each expander set to 590 K. Keep the other inputs fixed. Find Air electrical output (kWh).

2.5 · Use case B with Air inlet to each expander set to 690 K. Keep the other inputs fixed. Find Air electrical output (kWh).

## Knowledge check

1. What quantity weights the head in a variable-head energy calculation?

- A. Incremental water volume
- B. The square of elapsed time
- C. Only the initial elevation
- D. The shaft speed

2. Why does ideal intercooling lower subsequent compression work?

- A. The compressor becomes reversible
- B. The overall pressure ratio vanishes
- C. The mass throughput is halved
- D. The next stage receives denser air at its inlet pressure

3. Which condition most directly invalidates fixed storage pressure?

- A. The pump maintains constant efficiency
- B. The machine shaft turns at fixed speed
- C. A rigid cavern loses substantial mass during discharge
- D. The cooler rejects heat to ambient

4. Which denominator belongs to the combined first-law yield of the fuel-assisted train?

- A. Charging electricity plus fuel LHV input
- B. Heater output plus heater fuel input
- C. Charging electricity less the reheat duty
- D. Generator electricity alone

5. Given Water transferred = 9300 m³, Mean gross head = 73 m, Head loss per pass = 6 m, find Hydro electrical output.

- A. 1886.608 kWh
- B. -114.0413 kWh
- C. 1528.153 kWh
- D. 1801.852 kWh

6. Given Air inlet to each expander = 370 K, Stage temperature ratio = 1.7680104305, find Stage outlet temperature.

- A. 586.588 K
- B. 233.3836 K
- C. 506.6164 K
- D. -353.9996 K

7. Given External heating duty = 4615.2583777 kWh, find Heater fuel input on LHV basis.

- A. 4153.733 kWh
- B. 8882.069 kWh
- C. 2960.69 kWh
- D. 5128.065 kWh

8. Given Air electrical output = 3006.5084499 kWh, Compression electricity = 6737.3034959 kWh, Heater fuel input on LHV basis = 1843.9861759 kWh, find Air output per total input.

- A. 61.44111 %
- B. 35.03562 %
- C. 162.9556 %
- D. 44.61818 %

## Research extension

Use a measured reservoir elevation table and a variable-pressure cavern model. Require the same four-hour electrical output from both alternatives. Plot machine flow, pressure or head, thermal demand and unmet energy. Reject designs that require either train to exceed its specified operating map.

## References

- [U.S. DOE · Pumped storage hydropower](https://www.energy.gov/cmei/water/pumped-storage-hydropower)
- [U.S. DOE · Compressed air technology assessment](https://www.energy.gov/sites/default/files/2023-07/Technology%20Strategy%20Assessment%20-%20Compressed%20Air%20Energy%20Storage_0.pdf)

# EST10 · Hydrogen and fuel-cell pathways

## Does the preferred route change when the product is hydrogen?

- Close hydrogen mass and AC energy accounts across production, storage, direct demand and reconversion.
- Calculate a compression work estimate with an explicit pressure and temperature basis.
- Separate a mixed-product recovery indicator from the electrical pathway efficiency.
- Determine which product requirement makes an apparently efficient operating plan infeasible.

## Choose the delivered service first

An industrial user can require hydrogen as feedstock, electricity during an outage, or both. A kilogram delivered to a reactor cannot also power a fuel cell during the same interval. The proper comparison begins with a list of obligations, including hydrogen purity, outlet pressure, delivery time and the electrical load at the AC bus.

Sketch one balance around the electrolyser, compressor and tank. Draw two lines out of the tank. Mark a mass meter on the process line and a net AC meter downstream of the fuel cell. The product meters carry different units and answer different questions. Adding kilograms and electrical kWh has no physical meaning.

![EST10 · Hydrogen and fuel-cell pathways](EST10_equipment.svg)

Electricity produces hydrogen. State specific consumption at the same mass boundary as compression. Raise gas pressure before storage. Account for inventory losses before splitting the outlets. Report hydrogen sold and electricity returned separately. Only reconverted gas feeds the fuel cell.

## What does the electrolyser rating include?

Current drives gas production through the electrochemical reaction. Actual AC input also supplies conversion losses and auxiliaries. A specific consumption of 52 kWh per kg means the entire production block in this example draws 5,200 kWh to deliver 100 kg at the compressor inlet. Confirm whether a supplier already includes drying or pressure boosting before adding those terms.

An operating point with low stack current may have a small voltage loss, yet a large auxiliary consumption per kilogram. A fixed cooling or circulation load spread over lower production raises the specific consumption. Use an integrated energy reading divided by integrated hydrogen production for variable loads.

![EST10 · Hydrogen and fuel-cell pathways](EST10_detail.svg)

Better fuel-cell conversion can coexist with lower total electrical return.

## Compression consumes electricity before storage losses occur

An ideal gas compressed reversibly at constant temperature requires work that grows with the logarithm of absolute pressure ratio. The compressor sees every kilogram produced. A loss during storage does not refund any of that work. Increasing storage pressure improves inventory density but also raises charge demand and changes the usable fraction above the minimum withdrawal pressure.

For each measured batch, record initial and final recoverable mass. A reduction in apparent inventory can reflect an inaccessible pressure heel or a change in gas temperature. Treat an unexplained reduction as a possible leak until a leak has been ruled out. Then establish the pressure, temperature and real-gas relation to explain the residual.
Hydrogen is a serious fire and explosion hazard. It is flammable over a very wide range of concentrations in air and it ignites very easily. Its flame can be almost invisible. Equipment that makes, compresses or stores hydrogen needs leak detection, ventilation and control of ignition sources. Qualified specialists must review the design and the operating procedures. This energy balance does not check any of these.

![EST10 · Hydrogen and fuel-cell pathways](EST10_study.svg)

Vary Electrolyser AC consumption with the remaining inputs fixed at A or B. Markers show the two specified cases. Higher electricity use per kilogram lowers both efficiencies. Case B has the more efficient electrical pathway, yet returns a smaller share of total charging energy because more hydrogen goes to the process.

## Match fuel-cell efficiency to the heating-value convention

The fuel cell converts a fraction of hydrogen chemical energy to electricity. The lower heating value here is 33.33 kWh per kg, rounded for instruction. A net LHV efficiency includes its electrical auxiliaries and conversion to the AC bus. Multiplying that efficiency by a higher heating value would overstate the electrical output.

Recovered low-temperature heat can be valuable to a nearby process. Keep its temperature and actual useful duty separate from the net electricity figure. A heat credit during a cold shift should disappear in a warm period with no sink. The electrochemical conversion did not improve simply because a heat buyer arrived.

![Follow one kilogram through the fuel cell](EST10_principle.svg)

**Figure 4 · Follow one kilogram through the fuel cell.** Use the lower heating value of 33.33 kWh per kg throughout. At 50% efficiency, 16.665 kWh per kg becomes electricity. A higher conversion efficiency cannot offset a large reduction in the hydrogen directed to the cell.

## Allocate shared input without duplicating it

Imagine placing a coloured tag on the mass assigned to each outlet at production. If both fractions experience the same storage loss and charging cost per kilogram, the tagged fraction of total electricity follows the same mass split. Divide returned electricity by this allocated input to compare reconversion pathways.

A different question asks how much electricity a given total purchase returns while serving the process. Now use all purchased electricity as the denominator. The ratio must fall as direct demand increases at fixed fuel-cell performance. The two answers can move in opposite directions when the fuel cell improves and the process also takes more gas.

![Allocate the charging bill once](EST10_decision.svg)

**Figure 5 · Allocate the charging bill once.** After a common 2% storage loss, 98 kg remains. The bar partitions that mass and its share of the 5,358.4 kWh charging bill. The electricity-path denominator includes only the share assigned to reconversion.

![Operating map · Electric pathway efficiency](EST10_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Electrolyser AC consumption and vertically for Net fuel-cell LHV efficiency. Compare against 30% electric pathway efficiency after assigning input to the relevant hydrogen stream. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Steady specific consumption and a fixed retention factor describe one batch. Assume demand for all direct product at the delivery boundary and no additional purification or pressure recovery. Isothermal compression with one fitted efficiency is a screen. Use a real-gas compressor map, measured turndown and a chronological tank balance for capacity design.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $e_s$ | Electrolyser AC consumption | kWh/kg | elec |
| $\eta_f$ | Net fuel-cell LHV efficiency | 1 | eff |
| $m_p$ | Hydrogen produced | kg | mass |
| $r$ | Compressor pressure ratio | 1 | ratio |
| $f$ | Inventory retention | 1 | kept |
| $x$ | Direct-use share after storage | 1 | split |
| $c_e$ | Electricity purchase price | CAD/MWh | price |
| $e_c$ | Compression electricity | kWh/kg | compress |
| $E_c$ | Total charging electricity | kWh | charge |
| $m_s$ | Hydrogen after storage | kg | available |
| $m_d$ | Process hydrogen delivered | kg | direct |
| $m_f$ | Fuel-cell hydrogen | kg | reconvert |
| $E_f$ | Net electricity returned | kWh | returned |
| $R_a$ | Electric recovery from total charge | % | ratioall |
| $R_f$ | Electric pathway efficiency | % | roundtrip |
| $c_d$ | Electricity expense per delivered kg | CAD/kg | unitcost |
| $c_f$ | Electricity expense per returned MWh | CAD/MWh | powercost |

Specific electricity in kWh/kg times hydrogen mass in kg is kWh. Divide by 1,000 before applying a CAD/MWh price.

$$
e_c=\frac{4.124\cdot 300\cdot \ln\left(r\right)}{0.65\cdot 3600}
$$

Use 4.124 kJ per kg K for the hydrogen gas constant, 300 K for compression and 65% isothermal efficiency. Divide by 3,600 to convert kJ to kWh.

$$
E_c=m_p\cdot \left(e_s+e_c\right)
$$

Compression occurs before any inventory loss. Electrolyser consumption includes its own balance of plant.

$$
m_s=m_p\cdot f
$$

Retention represents the recoverable mass fraction over one specified residence period.

$$
m_d=m_s\cdot x
$$

The process and fuel cell divide the same metered outlet inventory.

$$
m_f=m_s-m_d
$$

Only the remaining mass contributes to electrical return.

$$
E_f=m_f\cdot 33.33\cdot \eta_f
$$

Use a rounded hydrogen lower heating value of 33.33 kWh per kg and net AC fuel-cell efficiency on that basis.

$$
R_a=\frac{100\cdot E_f}{E_c}
$$

This mixed-output indicator falls when a larger share of hydrogen goes to the process.

$$
R_f=\frac{100\cdot E_f}{E_c\cdot \left(1-x\right)}
$$

Allocate charge electricity and storage losses in proportion to outlet mass. This equals an all-reconversion run with identical component performance.

$$
c_d=\frac{c_e\cdot E_c}{1000\cdot m_s}
$$

Distribute charging expenditure across all recovered kilograms before splitting. Divide CAD per MWh by 1,000 for CAD per kWh.

$$
c_f=\frac{100\cdot c_e}{R_f}
$$

Divide the purchase tariff by the pathway efficiency as a fraction. These costs exclude installed equipment, water, maintenance and financing.

## Derivation

### From a pressure path to specific work

For reversible steady compression, integrate $v\,dp$ from suction to discharge. Inserting $v=R_sT/p$ gives $w_{iso}=R_sT\ln(p_2/p_1)$. Divide by isothermal efficiency for actual work under this convention. The gas constant is specific to hydrogen and temperatures must be absolute. With kJ per kg, division by 3,600 gives kWh per kg.

### Eliminate the product split

Write $E_f=m_pf(1-x)L\eta_f$ for returned electricity, with $L$ the LHV in kWh per kg. Total charging is $m_p(e_s+e_c)$. Allocate the fraction $1-x$ to the electrical route. Cancellation gives $fL\eta_f/(e_s+e_c)$ for route efficiency. At $x=1$ there is no measured reconversion path. Cancelling algebraically does not create a measured efficiency in that limit.

### Calculate variable cost by outlet

Let the electricity cost be $c_e$ in CAD per MWh. The recovered inventory costs $c_e E_c/1000$ in Canadian dollars. Divide by $m_s$ for purchased electricity per delivered kg. Assign this unit cost to $m_f$, then divide by $E_f/1000$ for CAD per returned MWh. The two outlet allocations sum to the original purchase before any separate product revenues.

## Go deeper

### Test the split against a reserve commitment

Case B promises 1,000 kWh of backup. At 55% efficiency it requires $1000/(33.33\times0.55)=54.55$ kg after storage. Only 98 kg are available. The process can take at most 43.45 kg, or about 44.34% of the recoverable batch. Delivery at 70% fails the reserve even with the improved cell.

### Estimate the effect of turndown

Suppose variable electrolysis consumption is 50 kWh per kg and fixed auxiliaries draw 20 kW during production. At 10 kg per hour the result is 52 kWh per kg. At 2 kg per hour it becomes 60. Evaluate both at an unchanged tariff, then solve for the lower tariff required to make reduced output competitive after compression.

### Replace static retention with inventory dynamics

A storage loss rate $k$ gives surviving mass $m_0\exp(-k\Delta t)$ for a closed hold. During filling solve $dm/dt=q_{in}-q_{out}-km$ for constant flows. The added inventory is $(q_{in}-q_{out})(1-\exp(-k\Delta t))/k$. As $k$ approaches zero this reduces to the ordinary mass balance. Test withdrawal order when process delivery and reserve compete.

## Electric reserve priority

Store a 100 kg production batch and supply 10% of recovered hydrogen to the process. Use a fuel cell at 50% LHV efficiency.

- Electrolyser AC consumption  $e_s=52\,\text{kWh/kg}$
- Net fuel-cell LHV efficiency  $\eta_f=0.5$
- Hydrogen produced  $m_p=100\,\text{kg}$
- Compressor pressure ratio  $r=20$
- Inventory retention  $f=0.98$
- Direct-use share after storage  $x=0.1$
- Electricity purchase price  $c_e=80\,\text{CAD/MWh}$

### Compression electricity

Use 4.124 kJ per kg K for the hydrogen gas constant, 300 K for compression and 65% isothermal efficiency. Divide by 3,600 to convert kJ to kWh.

$$
e_c=\frac{4.124\cdot 300\cdot \ln\left(r\right)}{0.65\cdot 3600}
$$

$$
e_c\approx \frac{4.124\times 300\times \ln\left(20\right)}{0.65\times 3600}
$$

$$
e_c\approx 1.5838974\,\text{kWh/kg}
$$

### Total charging electricity

Compression occurs before any inventory loss. Electrolyser consumption includes its own balance of plant.

$$
E_c=m_p\cdot \left(e_s+e_c\right)
$$

$$
E_c\approx 100\times \left(52+1.5838974\right)
$$

$$
E_c\approx 5358.3897\,\text{kWh}
$$

### Hydrogen after storage

Retention represents the recoverable mass fraction over one specified residence period.

$$
m_s=m_p\cdot f
$$

$$
m_s\approx 100\times 0.98
$$

$$
m_s\approx 98\,\text{kg}
$$

### Process hydrogen delivered

The process and fuel cell divide the same metered outlet inventory.

$$
m_d=m_s\cdot x
$$

$$
m_d\approx 98\times 0.1
$$

$$
m_d\approx 9.8\,\text{kg}
$$

### Fuel-cell hydrogen

Only the remaining mass contributes to electrical return.

$$
m_f=m_s-m_d
$$

$$
m_f\approx 98-9.8
$$

$$
m_f\approx 88.2\,\text{kg}
$$

### Net electricity returned

Use a rounded hydrogen lower heating value of 33.33 kWh per kg and net AC fuel-cell efficiency on that basis.

$$
E_f=m_f\cdot 33.33\cdot \eta_f
$$

$$
E_f\approx 88.2\times 33.33\times 0.5
$$

$$
E_f\approx 1469.853\,\text{kWh}
$$

### Electric recovery from total charge

This mixed-output indicator falls when a larger share of hydrogen goes to the process.

$$
R_a=\frac{100\cdot E_f}{E_c}
$$

$$
R_a\approx \frac{100\times 1469.853}{5358.3897}
$$

$$
R_a\approx 27.430871\,\text{\%}
$$

### Electric pathway efficiency

Allocate charge electricity and storage losses in proportion to outlet mass. This equals an all-reconversion run with identical component performance.

$$
R_f=\frac{100\cdot E_f}{E_c\cdot \left(1-x\right)}
$$

$$
R_f\approx \frac{100\times 1469.853}{5358.3897\times \left(1-0.1\right)}
$$

$$
R_f\approx 30.478746\,\text{\%}
$$

### Electricity expense per delivered kg

Distribute charging expenditure across all recovered kilograms before splitting. Divide CAD per MWh by 1,000 for CAD per kWh.

$$
c_d=\frac{c_e\cdot E_c}{1000\cdot m_s}
$$

$$
c_d\approx \frac{80\times 5358.3897}{1000\times 98}
$$

$$
c_d\approx 4.3741957\,\text{CAD/kg}
$$

### Electricity expense per returned MWh

Divide the purchase tariff by the pathway efficiency as a fraction. These costs exclude installed equipment, water, maintenance and financing.

$$
c_f=\frac{100\cdot c_e}{R_f}
$$

$$
c_f\approx \frac{100\times 80}{30.478746}
$$

$$
c_f\approx 262.47799\,\text{CAD/MWh}
$$

The process receives 9.8 kg and the fuel cell returns 1,469.85 kWh. Electrical return divided by total charging is 27.43%, while the allocated electrical pathway yields 30.48%. Match the ratio to the question.

## Process priority

Send 70% of the recovered gas directly to the process and improve fuel-cell efficiency to 55% LHV.

- Electrolyser AC consumption  $e_s=52\,\text{kWh/kg}$
- Net fuel-cell LHV efficiency  $\eta_f=0.55$
- Hydrogen produced  $m_p=100\,\text{kg}$
- Compressor pressure ratio  $r=20$
- Inventory retention  $f=0.98$
- Direct-use share after storage  $x=0.7$
- Electricity purchase price  $c_e=80\,\text{CAD/MWh}$

### Compression electricity

Use 4.124 kJ per kg K for the hydrogen gas constant, 300 K for compression and 65% isothermal efficiency. Divide by 3,600 to convert kJ to kWh.

$$
e_c=\frac{4.124\cdot 300\cdot \ln\left(r\right)}{0.65\cdot 3600}
$$

$$
e_c\approx \frac{4.124\times 300\times \ln\left(20\right)}{0.65\times 3600}
$$

$$
e_c\approx 1.5838974\,\text{kWh/kg}
$$

### Total charging electricity

Compression occurs before any inventory loss. Electrolyser consumption includes its own balance of plant.

$$
E_c=m_p\cdot \left(e_s+e_c\right)
$$

$$
E_c\approx 100\times \left(52+1.5838974\right)
$$

$$
E_c\approx 5358.3897\,\text{kWh}
$$

### Hydrogen after storage

Retention represents the recoverable mass fraction over one specified residence period.

$$
m_s=m_p\cdot f
$$

$$
m_s\approx 100\times 0.98
$$

$$
m_s\approx 98\,\text{kg}
$$

### Process hydrogen delivered

The process and fuel cell divide the same metered outlet inventory.

$$
m_d=m_s\cdot x
$$

$$
m_d\approx 98\times 0.7
$$

$$
m_d\approx 68.6\,\text{kg}
$$

### Fuel-cell hydrogen

Only the remaining mass contributes to electrical return.

$$
m_f=m_s-m_d
$$

$$
m_f\approx 98-68.6
$$

$$
m_f\approx 29.4\,\text{kg}
$$

### Net electricity returned

Use a rounded hydrogen lower heating value of 33.33 kWh per kg and net AC fuel-cell efficiency on that basis.

$$
E_f=m_f\cdot 33.33\cdot \eta_f
$$

$$
E_f\approx 29.4\times 33.33\times 0.55
$$

$$
E_f\approx 538.9461\,\text{kWh}
$$

### Electric recovery from total charge

This mixed-output indicator falls when a larger share of hydrogen goes to the process.

$$
R_a=\frac{100\cdot E_f}{E_c}
$$

$$
R_a\approx \frac{100\times 538.9461}{5358.3897}
$$

$$
R_a\approx 10.057986\,\text{\%}
$$

### Electric pathway efficiency

Allocate charge electricity and storage losses in proportion to outlet mass. This equals an all-reconversion run with identical component performance.

$$
R_f=\frac{100\cdot E_f}{E_c\cdot \left(1-x\right)}
$$

$$
R_f\approx \frac{100\times 538.9461}{5358.3897\times \left(1-0.7\right)}
$$

$$
R_f\approx 33.526621\,\text{\%}
$$

### Electricity expense per delivered kg

Distribute charging expenditure across all recovered kilograms before splitting. Divide CAD per MWh by 1,000 for CAD per kWh.

$$
c_d=\frac{c_e\cdot E_c}{1000\cdot m_s}
$$

$$
c_d\approx \frac{80\times 5358.3897}{1000\times 98}
$$

$$
c_d\approx 4.3741957\,\text{CAD/kg}
$$

### Electricity expense per returned MWh

Divide the purchase tariff by the pathway efficiency as a fraction. These costs exclude installed equipment, water, maintenance and financing.

$$
c_f=\frac{100\cdot c_e}{R_f}
$$

$$
c_f\approx \frac{100\times 80}{33.526621}
$$

$$
c_f\approx 238.61635\,\text{CAD/MWh}
$$

The process receives 68.6 kg. The electrical pathway improves to 33.53%, yet only 538.95 kWh returns to the bus. Compare both products with the demand schedule before selecting the improved cell.

## Lab

Combine electrolyser specific consumption, compression, tank inventory and fuel-cell reconversion. Keep hydrogen heating values consistent and distinguish direct use from electricity return.

Compare against 30% electric pathway efficiency after assigning input to the relevant hydrogen stream.

A carrier balance, net return efficiency and a separate cost per kilogram delivered.

## Plant Reality

### Where the hydrogen went during a low-return test

A site makes 100 kg of hydrogen and returns only 539 kWh through its fuel cell. The electrical return looks poor until the process line’s hydrogen meter is included. A shared header creates two useful products with different units and a common compression cost.

### Physical mechanism

Start with the mass ledger. After storage losses, the process takes its share before the fuel cell can draw. Apply the fuel-cell efficiency to the lower heating value of the allocated mass. Applying it to all production would count process hydrogen a second time.

### Reconcile the 70% process allocation

#### 1. Compute retained mass after a 2% inventory loss

$$m_r=m_0 f_r$$

$$100(0.98)$$

$$m_r=98.0\ \mathrm{kg}$$

#### 2. Reserve the process draw before conversion

$$m_{\rm FC}=m_r(1-f_p)$$

$$98(1-0.70)$$

$$m_{\rm FC}=29.4\ \mathrm{kg}$$

#### 3. Use 33.33 kWh per kilogram on an LHV basis

$$E_{\rm AC}=m_{\rm FC}H_L\eta_{\rm FC}$$

$$29.4(33.33)(0.55)$$

$$E_{\rm AC}=538.95\ \mathrm{kWh}$$

### What to measure

Reconcile production and branch mass totals over the same period, correcting for the change in vessel and header inventory. Treat an unexplained residual first as a possible leak. Follow the site’s hydrogen safety procedures, with leak detection, ventilation and control of ignition sources. Once a leak has been ruled out, check pressure and temperature compensation and look for a meter basis mismatch.

### Operating decision

The full 5,358.4 kWh charge yields a 10.06% electrical return plus 68.6 kg of process product. Allocating 30% of common charging energy to the fuel-cell route gives 33.53% for that route. State the allocation rule and measure branch-specific compression separately where delivery pressures differ.

## Check your reasoning

### Which specific consumption belongs in the purchasing model?

A stack consumes 4,900 kWh and the AC meter logs 5,200 kWh during a 100 kg batch.

Divide each reading by 100 kg to obtain 49 and 52 kWh per kg. The 3 kWh per kg difference belongs to conversion and auxiliaries within the AC boundary. Use 52 and add only the downstream compressor.

### Can the plant meet both obligations?

The inventory meter shows 98 kg after charging 100 kg. The user requests 60 kg and 800 kWh of backup at 50% LHV efficiency.

Subtract 60 from 98 to leave 38 kg. That mass yields 38 × 33.33 × 0.50 = 633.27 kWh. The deficit is 166.73 kWh, so the process allocation or reserve supply must change.

### What bias appears for 20 kg?

A planner applies a 50% LHV efficiency to 39.4 kWh per kg on an assumed higher-value basis.

The consistent result is 20 × 33.33 × 0.50 = 333.3 kWh. The mixed-basis result is 394 kWh, an overstatement of 60.7 kWh. Convert the efficiency to the alternative convention before using that basis.

### How does diversion to the user change the two performance measures?

Start from case A. Set Electrolyser AC consumption = 55 kWh/kg, Net fuel-cell LHV efficiency = 0.56. Compare against 30% electric pathway efficiency after assigning input to the relevant hydrogen stream.

### Compression electricity

Use 4.124 kJ per kg K for the hydrogen gas constant, 300 K for compression and 65% isothermal efficiency. Divide by 3,600 to convert kJ to kWh.

$$
e_c=\frac{4.124\cdot 300\cdot \ln\left(r\right)}{0.65\cdot 3600}
$$

$$
e_c\approx \frac{4.124\times 300\times \ln\left(20\right)}{0.65\times 3600}
$$

$$
e_c\approx 1.5838974\,\text{kWh/kg}
$$

### Total charging electricity

Compression occurs before any inventory loss. Electrolyser consumption includes its own balance of plant.

$$
E_c=m_p\cdot \left(e_s+e_c\right)
$$

$$
E_c\approx 100\times \left(55+1.5838974\right)
$$

$$
E_c\approx 5658.3897\,\text{kWh}
$$

### Hydrogen after storage

Retention represents the recoverable mass fraction over one specified residence period.

$$
m_s=m_p\cdot f
$$

$$
m_s\approx 100\times 0.98
$$

$$
m_s\approx 98\,\text{kg}
$$

### Process hydrogen delivered

The process and fuel cell divide the same metered outlet inventory.

$$
m_d=m_s\cdot x
$$

$$
m_d\approx 98\times 0.1
$$

$$
m_d\approx 9.8\,\text{kg}
$$

### Fuel-cell hydrogen

Only the remaining mass contributes to electrical return.

$$
m_f=m_s-m_d
$$

$$
m_f\approx 98-9.8
$$

$$
m_f\approx 88.2\,\text{kg}
$$

### Net electricity returned

Use a rounded hydrogen lower heating value of 33.33 kWh per kg and net AC fuel-cell efficiency on that basis.

$$
E_f=m_f\cdot 33.33\cdot \eta_f
$$

$$
E_f\approx 88.2\times 33.33\times 0.56
$$

$$
E_f\approx 1646.2354\,\text{kWh}
$$

### Electric recovery from total charge

This mixed-output indicator falls when a larger share of hydrogen goes to the process.

$$
R_a=\frac{100\cdot E_f}{E_c}
$$

$$
R_a\approx \frac{100\times 1646.2354}{5658.3897}
$$

$$
R_a\approx 29.093707\,\text{\%}
$$

### Electric pathway efficiency

Allocate charge electricity and storage losses in proportion to outlet mass. This equals an all-reconversion run with identical component performance.

$$
R_f=\frac{100\cdot E_f}{E_c\cdot \left(1-x\right)}
$$

$$
R_f\approx \frac{100\times 1646.2354}{5658.3897\times \left(1-0.1\right)}
$$

$$
R_f\approx 32.326342\,\text{\%}
$$

Electric pathway efficiency = 32.3263 %. Electric recovery from total charge = 29.0937 %. The selected test passes. Direct product diverts part of the hydrogen. Only the portion allocated to the fuel cell contributes to the pathway figure.

### Does improving the cell mean most of the input electricity returns?

Start from case B. Set Electrolyser AC consumption = 50 kWh/kg, Net fuel-cell LHV efficiency = 0.58. Compare against 30% electric pathway efficiency after assigning input to the relevant hydrogen stream.

### Compression electricity

Use 4.124 kJ per kg K for the hydrogen gas constant, 300 K for compression and 65% isothermal efficiency. Divide by 3,600 to convert kJ to kWh.

$$
e_c=\frac{4.124\cdot 300\cdot \ln\left(r\right)}{0.65\cdot 3600}
$$

$$
e_c\approx \frac{4.124\times 300\times \ln\left(20\right)}{0.65\times 3600}
$$

$$
e_c\approx 1.5838974\,\text{kWh/kg}
$$

### Total charging electricity

Compression occurs before any inventory loss. Electrolyser consumption includes its own balance of plant.

$$
E_c=m_p\cdot \left(e_s+e_c\right)
$$

$$
E_c\approx 100\times \left(50+1.5838974\right)
$$

$$
E_c\approx 5158.3897\,\text{kWh}
$$

### Hydrogen after storage

Retention represents the recoverable mass fraction over one specified residence period.

$$
m_s=m_p\cdot f
$$

$$
m_s\approx 100\times 0.98
$$

$$
m_s\approx 98\,\text{kg}
$$

### Process hydrogen delivered

The process and fuel cell divide the same metered outlet inventory.

$$
m_d=m_s\cdot x
$$

$$
m_d\approx 98\times 0.7
$$

$$
m_d\approx 68.6\,\text{kg}
$$

### Fuel-cell hydrogen

Only the remaining mass contributes to electrical return.

$$
m_f=m_s-m_d
$$

$$
m_f\approx 98-68.6
$$

$$
m_f\approx 29.4\,\text{kg}
$$

### Net electricity returned

Use a rounded hydrogen lower heating value of 33.33 kWh per kg and net AC fuel-cell efficiency on that basis.

$$
E_f=m_f\cdot 33.33\cdot \eta_f
$$

$$
E_f\approx 29.4\times 33.33\times 0.58
$$

$$
E_f\approx 568.34316\,\text{kWh}
$$

### Electric recovery from total charge

This mixed-output indicator falls when a larger share of hydrogen goes to the process.

$$
R_a=\frac{100\cdot E_f}{E_c}
$$

$$
R_a\approx \frac{100\times 568.34316}{5158.3897}
$$

$$
R_a\approx 11.017841\,\text{\%}
$$

### Electric pathway efficiency

Allocate charge electricity and storage losses in proportion to outlet mass. This equals an all-reconversion run with identical component performance.

$$
R_f=\frac{100\cdot E_f}{E_c\cdot \left(1-x\right)}
$$

$$
R_f\approx \frac{100\times 568.34316}{5158.3897\times \left(1-0.7\right)}
$$

$$
R_f\approx 36.726135\,\text{\%}
$$

Electric pathway efficiency = 36.7261 %. Electric recovery from total charge = 11.0178 %. The selected test passes. The fuel cell is more efficient, yet most hydrogen goes to the process. Allocated efficiency and total recovery answer different questions.

**Pitfall** · Counting process hydrogen again in the generator

Deduct direct deliveries before computing fuel-cell input. Verify the mass split sums to recovered inventory.

**Pitfall** · Reporting electricity expense as the full cost of hydrogen

Add capital recovery, utilization, water, maintenance and replacements at the same product boundary before making an investment comparison.

## Practice 1

1.1 · Use case A with Electrolyser AC consumption set to 48 kWh/kg. Keep the other inputs fixed. Find Electric pathway efficiency (%).

1.2 · Use case A with Electrolyser AC consumption set to 51.5 kWh/kg. Keep the other inputs fixed. Find Electric pathway efficiency (%).

1.3 · Use case A with Electrolyser AC consumption set to 55.5 kWh/kg. Keep the other inputs fixed. Find Electric pathway efficiency (%).

1.4 · Use case A with Electrolyser AC consumption set to 58.5 kWh/kg. Keep the other inputs fixed. Find Electric pathway efficiency (%).

1.5 · Use case A with Electrolyser AC consumption set to 62 kWh/kg. Keep the other inputs fixed. Find Electric pathway efficiency (%).

## Practice 2

2.1 · Use case B with Net fuel-cell LHV efficiency set to 0.35. Keep the other inputs fixed. Find Net electricity returned (kWh).

2.2 · Use case B with Net fuel-cell LHV efficiency set to 0.42. Keep the other inputs fixed. Find Net electricity returned (kWh).

2.3 · Use case B with Net fuel-cell LHV efficiency set to 0.49. Keep the other inputs fixed. Find Net electricity returned (kWh).

2.4 · Use case B with Net fuel-cell LHV efficiency set to 0.58. Keep the other inputs fixed. Find Net electricity returned (kWh).

2.5 · Use case B with Net fuel-cell LHV efficiency set to 0.65. Keep the other inputs fixed. Find Net electricity returned (kWh).

## Knowledge check

1. Where is the recoverable mass split applied in this model?

- A. After the fuel-cell inverter
- B. Before the compressor
- C. At the grid transformer
- D. At the storage outlet

2. Which pressure ratio enters the reversible isothermal work equation?

- A. Discharge gauge pressure divided by suction gauge pressure
- B. Suction pressure minus discharge pressure
- C. Discharge absolute pressure divided by suction absolute pressure
- D. Arithmetic mean of inlet and outlet pressure

3. What happens to allocated electrical efficiency when only direct-use share increases below unity?

- A. It falls to the storage retention factor
- B. It rises to the fuel-cell efficiency
- C. It increases with the tank inventory
- D. It stays constant in the proportional model

4. Which change can increase useful site output without increasing net electricity returned?

- A. Using reject heat in a suitable process
- B. Multiplying LHV efficiency by HHV
- C. Eliminating the final inventory requirement
- D. Counting direct hydrogen twice

5. Given Hydrogen produced = 260 kg, Electrolyser AC consumption = 49.5 kWh/kg, Compression electricity = 1.7982741028 kWh/kg, find Total charging electricity.

- A. 13337.55 kWh
- B. 7700.439 kWh
- C. 12402.45 kWh
- D. 727.5513 kWh

6. Given Fuel-cell hydrogen = 171.785 kg, Net fuel-cell LHV efficiency = 0.6, find Net electricity returned.

- A. 5725.594 kWh
- B. 3435.356 kWh
- C. 1983.404 kWh
- D. 9542.657 kWh

7. Given Net electricity returned = 3546.312 kWh, Total charging electricity = 22363.134774 kWh, Direct-use share after storage = 0.2, find Electric pathway efficiency.

- A. 12.68628 %
- B. 19.82231 %
- C. 11.44442 %
- D. 13.21487 %

8. Given Electricity purchase price = 150 CAD/MWh, Electric pathway efficiency = 26.297979897 %, find Electricity expense per returned MWh.

- A. 15000 CAD/MWh
- B. 329.3125 CAD/MWh
- C. 570.386 CAD/MWh
- D. 987.9376 CAD/MWh

## Research extension

Fit a load-dependent electrolyser curve from paired production and AC energy data. Replay an hourly process-withdrawal schedule with an outage reserve. Compare proportional cost allocation with the incremental cost of satisfying the reserve. Report the first infeasible hour and the smallest inventory increase that removes it.

## References

- [U.S. DOE · Gaseous hydrogen compression](https://www.energy.gov/cmei/fuels/gaseous-hydrogen-compression)
- [U.S. DOE · Long-duration storage with hydrogen and fuel cells](https://www.energy.gov/cmei/fuels/h2iq-hour-long-duration-energy-storage-using-hydrogen-and-fuel-cells-text)

# EST11 · Three-phase power and transformers

## Can a transformer overload below the real-power limit?

- Construct a power triangle from real load and lagging power factor.
- Calculate balanced line current and the available margin against kVA and rated current.
- Separate winding loss from core loss and estimate efficiency at part load.
- Evaluate a proposed load addition when power factor and operating voltage change.

## Real energy and conductor duty are different measurements

A process meter shows the average electrical work entering a motor drive or heating bank. A winding heats according to the mean square of current. An alternating current can contribute to the second quantity without contributing to the first. This distinction explains how a steady production rate can coexist with increased transformer heating.

Take voltage as the reference phasor. The in-phase component of sinusoidal current transfers real power. The quadrature component exchanges energy with magnetic and electric fields within each cycle. The conductor carries the vector sum. Both components contribute to RMS current and resistive loss.

![EST11 · Three-phase power and transformers](EST11_equipment.svg)

Alternating voltage drives flux in the magnetic core. The core draws power even at light load. Current causes winding losses. Refer resistance and current to the same side of the transformer. An inductive load draws reactive power in addition to the real power that drives the shaft.

## Read the secondary nameplate as a current limit

The secondary of a balanced three-phase unit has three line conductors. The 600 V label here is line to line. A wye calculation would use 600 divided by the square root of three for each phase. Summing three identical phase powers returns the line formula used in the worksheet.

The transformer winding was selected for a current corresponding to its rated kVA at nameplate voltage. If terminal voltage falls and the process maintains fixed real demand, current rises. Substituting the reduced voltage into the nameplate conversion would incorrectly raise the permissible current at exactly the moment extra current is flowing.

![EST11 · Three-phase power and transformers](EST11_detail.svg)

At 850 kW the lower power factor pushes apparent demand above 1,000 kVA.

## Follow reactive current through the electrical network

Compare a motor drawing reactive current from the transformer with the same motor supplied partly by a local compensator. A compensator on the secondary can supply local reactive demand, reducing what the winding must carry. A device placed upstream may correct power factor at the utility meter while leaving secondary current unchanged.

Draw the connection point before calculating benefits. Sum real and reactive powers separately at each bus and then construct the apparent power. Adding apparent powers assumes matching phase angles. The error can be large when one load is capacitive and the other inductive.

![EST11 · Three-phase power and transformers](EST11_study.svg)

Vary Three-phase real load with the remaining inputs fixed at A or B. Markers show the two specified cases. Higher real load increases current loading and reduces the real-power margin. At 600 V the margin reaches zero at 800 kW for a power factor of 0.80 and 950 kW for 0.95.

## Look inside the loss budget

At nearly constant supply voltage and frequency an energized core consumes real power even with the secondary open. Winding losses grow roughly as current squared when resistance is constant. This creates two distinct penalties. A lightly loaded unit spreads core loss over little useful output. A heavily loaded unit pays disproportionately for current.

The loss model is a steady approximation. Copper resistance changes with temperature and stray losses depend on waveform and geometry. A transformer can remain above 98% efficiency while violating the stated continuous-current criterion. The small fraction of input lost becomes heat concentrated in a limited cooling system.

![Separate iron losses from copper losses](EST11_principle.svg)

**Figure 4 · Separate iron losses from copper losses.** At 850 kW and 600 V, lowering power factor raises winding current without increasing useful power. The core still consumes 2 kW. Winding loss rises with the square of current. Case B exceeds the transformer rating.

## A service change needs a load model

A regulated converter carrying constant kW may demand more current as voltage falls. A fixed resistor instead draws less current. A motor under changing torque has its own relation between current, efficiency and power factor. The same measured voltage change can produce quite different thermal outcomes.

Before accepting an expansion request, align the production record with simultaneous voltage, real power, reactive power and current data. Check whether peaks on separate lines coincide. Reserve capacity for starts or abnormal operation should come from the operating requirement. The steady power triangle cannot predict a transient voltage dip.

![The same voltage dip can move current either way](EST11_decision.svg)

**Figure 5 · The same voltage dip can move current either way.** This separate sensitivity test reduces voltage from 600 to 540 V. A regulated constant-power load at fixed power factor requires 1/0.90 times its original current. A fixed resistor draws 0.90 times its original current. Compare each load with its own baseline.

![Operating map · Current loading](EST11_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Three-phase real load and vertically for Lagging power factor. Require apparent demand within the nameplate kVA rating and secondary current within its 600 V rated-current limit. Winding temperature requires a separate thermal model. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Balanced fundamental-frequency quantities, 600 V nameplate secondary with variable operating voltage and constant real-power demand. Rated winding loss is specified at a reference temperature. No-load loss is held fixed over a small voltage range. The screen excludes harmonics, asymmetry, magnetizing vars, tap mechanics and thermal transients.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P$ | Three-phase real load | kW | power |
| $\lambda$ | Lagging power factor | 1 | pf |
| $V$ | Secondary line voltage | V | voltage |
| $S_n$ | Transformer nameplate | kVA | rating |
| $P_0$ | No-load loss | kW | core |
| $P_r$ | Rated-current winding loss | kW | copper |
| $S$ | Apparent demand | kVA | apparent |
| $Q$ | Inductive reactive demand | kvar | reactive |
| $I$ | Secondary RMS current | A | current |
| $I_n$ | Rated current at 600 V | A | rated |
| $L_i$ | Current loading | % | loading |
| $M_s$ | Nameplate margin | kVA | room |
| $M_p$ | Real-power margin at fixed power factor | kW | realroom |
| $P_w$ | Winding loss | kW | winding |
| $P_s$ | Upstream real input | kW | supply |
| $\eta$ | Transformer efficiency | % | yieldratio |

Using kVA and line voltage in kV gives amperes after dividing by the three-phase factor. Reactive and real power are orthogonal.

$$
S=\frac{P}{\lambda}
$$

Power factor is real power divided by apparent power. Use balanced RMS quantities at the secondary.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

The positive square root denotes lagging current. This power triangle assumes sinusoidal waveforms.

$$
I=\frac{1000\cdot S}{\sqrt{3}\cdot V}
$$

Convert kVA to VA. Line-to-line voltage and line current require the square root of three.

$$
I_n=\frac{1000\cdot S_n}{\sqrt{3}\cdot 600}
$$

Keep the nameplate reference at 600 V as the operating voltage changes.

$$
L_i=\frac{100\cdot I}{I_n}
$$

A value over 100% flags the steady current screen. A loading guide and measured thermal history are needed for time-limited overloads.

$$
M_s=S_n-S
$$

A negative difference means the apparent load exceeds the kVA rating even before checking current.

$$
M_p=\lambda\cdot \left(\min\left(S_n,\frac{S_n\cdot V}{600}\right)-S\right)
$$

Take the lower of the nameplate kVA ceiling and the kVA allowed by rated current at the actual secondary voltage.

$$
P_w=P_r\cdot \left(\frac{I}{I_n}\right)^{2}
$$

Scale resistance heating by current squared at fixed winding temperature.

$$
P_s=P+P_0+P_w
$$

Add the assumed constant core loss and the current-dependent winding loss to useful load.

$$
\eta=\frac{100\cdot P}{P_s}
$$

Use real power at both boundaries. High conversion efficiency does not prove acceptable loading.

## Derivation

### Obtain line current from complex power

Use RMS phase voltages and currents. For a balanced load the total complex power is $3V_{ph}I_{ph}^{*}$. In a wye connection $V_{ph}=V/\sqrt{3}$ and phase current equals line current. Taking magnitudes gives $S=\sqrt{3}VI$. In a delta connection the voltage and current conversion factors move to opposite sides and produce the same magnitude formula.

### Recover the reactive component

Set $\lambda=P/S$. Then $Q^2=S^2-P^2=P^2(\lambda^{-2}-1)$. Take the positive root for a lagging load. To combine two loads add their signed reactive terms and real terms separately. For correction at unchanged real output, the required capacitive magnitude is the difference between initial and target reactive demand.

### Separate the two loading tests

Current loading is $I/I_n=(S/S_n)(600/V)$ using volts. Requiring this ratio at most one imposes $S\le S_nV/600$. The independent nameplate check imposes $S\le S_n$. The smaller bound multiplied by the assumed power factor gives the maximum real demand. Subtract present real power for the allowable change at that same power factor.

## Go deeper

### Find the efficiency maximum

Write $z=I/I_n$. At fixed power factor and voltage useful output has the form $az$ while loss is $P_0+P_r z^2$. Differentiate the loss per useful kW, $P_0/(az)+P_rz/a$. The stationary point is $z=\sqrt{P_0/P_r}$. Here it is 0.426. This energy-efficiency result does not set an economically optimal transformer size.

### Quantify secondary correction

Case B draws 637.5 kvar. A target of 0.95 at 850 kW implies 279.38 kvar, so the model needs 358.12 kvar of local capacitive contribution. Winding losses decrease by about 3.61 kW. At 4,000 identical hours this represents 14.45 MWh before compensator losses. Actual switching, resonance and voltage control require a separate study.

### Test a distorted current waveform

With nearly sinusoidal voltage, current distortion can reduce true power factor below the fundamental displacement factor. For distortion defined relative to fundamental RMS current, $\lambda\approx\cos\phi_1/\sqrt{1+\mathrm{THD}_I^2}$. At a displacement factor of 0.95 and distortion of 0.40 this is about 0.882. Use measured harmonic currents to assess additional losses beyond the simple winding model.

## Corrected load

Operate a 1,000 kVA transformer at 600 V with 850 kW of useful load and a lagging power factor of 0.95.

- Three-phase real load  $P=850\,\text{kW}$
- Lagging power factor  $\lambda=0.95$
- Secondary line voltage  $V=600\,\text{V}$
- Transformer nameplate  $S_n=1000\,\text{kVA}$
- No-load loss  $P_0=2\,\text{kW}$
- Rated-current winding loss  $P_r=11\,\text{kW}$

### Apparent demand

Power factor is real power divided by apparent power. Use balanced RMS quantities at the secondary.

$$
S=\frac{P}{\lambda}
$$

$$
S\approx \frac{850}{0.95}
$$

$$
S\approx 894.73684\,\text{kVA}
$$

### Inductive reactive demand

The positive square root denotes lagging current. This power triangle assumes sinusoidal waveforms.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

$$
Q\approx 850\times \sqrt{\frac{1}{{0.95}^{2}}-1}
$$

$$
Q\approx 279.38149\,\text{kvar}
$$

### Secondary RMS current

Convert kVA to VA. Line-to-line voltage and line current require the square root of three.

$$
I=\frac{1000\cdot S}{\sqrt{3}\cdot V}
$$

$$
I\approx \frac{1000\times 894.73684}{\sqrt{3}\times 600}
$$

$$
I\approx 860.96093\,\text{A}
$$

### Rated current at 600 V

Keep the nameplate reference at 600 V as the operating voltage changes.

$$
I_n=\frac{1000\cdot S_n}{\sqrt{3}\cdot 600}
$$

$$
I_n\approx \frac{1000\times 1000}{\sqrt{3}\times 600}
$$

$$
I_n\approx 962.25045\,\text{A}
$$

### Current loading

A value over 100% flags the steady current screen. A loading guide and measured thermal history are needed for time-limited overloads.

$$
L_i=\frac{100\cdot I}{I_n}
$$

$$
L_i\approx \frac{100\times 860.96093}{962.25045}
$$

$$
L_i\approx 89.473684\,\text{\%}
$$

### Nameplate margin

A negative difference means the apparent load exceeds the kVA rating even before checking current.

$$
M_s=S_n-S
$$

$$
M_s\approx 1000-894.73684
$$

$$
M_s\approx 105.26316\,\text{kVA}
$$

### Real-power margin at fixed power factor

Take the lower of the nameplate kVA ceiling and the kVA allowed by rated current at the actual secondary voltage.

$$
M_p=\lambda\cdot \left(\min\left(S_n,\frac{S_n\cdot V}{600}\right)-S\right)
$$

$$
M_p\approx 0.95\times \left(\min\left(1000,\frac{1000\times 600}{600}\right)-894.73684\right)
$$

$$
M_p\approx 100\,\text{kW}
$$

### Winding loss

Scale resistance heating by current squared at fixed winding temperature.

$$
P_w=P_r\cdot \left(\frac{I}{I_n}\right)^{2}
$$

$$
P_w\approx 11\times \left(\frac{860.96093}{962.25045}\right)^{2}
$$

$$
P_w\approx 8.8060942\,\text{kW}
$$

### Upstream real input

Add the assumed constant core loss and the current-dependent winding loss to useful load.

$$
P_s=P+P_0+P_w
$$

$$
P_s\approx 850+2+8.8060942
$$

$$
P_s\approx 860.80609\,\text{kW}
$$

### Transformer efficiency

Use real power at both boundaries. High conversion efficiency does not prove acceptable loading.

$$
\eta=\frac{100\cdot P}{P_s}
$$

$$
\eta\approx \frac{100\times 850}{860.80609}
$$

$$
\eta\approx 98.744654\,\text{\%}
$$

The load draws 860.96 A and leaves 105.26 kVA of nameplate capacity. An additional 100 kW at the same power factor just reaches the screen. Any planning allowance must reduce that increment.

## Uncorrected load

Hold the real load and voltage fixed. Allow the power factor to fall to 0.80.

- Three-phase real load  $P=850\,\text{kW}$
- Lagging power factor  $\lambda=0.8$
- Secondary line voltage  $V=600\,\text{V}$
- Transformer nameplate  $S_n=1000\,\text{kVA}$
- No-load loss  $P_0=2\,\text{kW}$
- Rated-current winding loss  $P_r=11\,\text{kW}$

### Apparent demand

Power factor is real power divided by apparent power. Use balanced RMS quantities at the secondary.

$$
S=\frac{P}{\lambda}
$$

$$
S\approx \frac{850}{0.8}
$$

$$
S\approx 1062.5\,\text{kVA}
$$

### Inductive reactive demand

The positive square root denotes lagging current. This power triangle assumes sinusoidal waveforms.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

$$
Q\approx 850\times \sqrt{\frac{1}{{0.8}^{2}}-1}
$$

$$
Q\approx 637.5\,\text{kvar}
$$

### Secondary RMS current

Convert kVA to VA. Line-to-line voltage and line current require the square root of three.

$$
I=\frac{1000\cdot S}{\sqrt{3}\cdot V}
$$

$$
I\approx \frac{1000\times 1062.5}{\sqrt{3}\times 600}
$$

$$
I\approx 1022.3911\,\text{A}
$$

### Rated current at 600 V

Keep the nameplate reference at 600 V as the operating voltage changes.

$$
I_n=\frac{1000\cdot S_n}{\sqrt{3}\cdot 600}
$$

$$
I_n\approx \frac{1000\times 1000}{\sqrt{3}\times 600}
$$

$$
I_n\approx 962.25045\,\text{A}
$$

### Current loading

A value over 100% flags the steady current screen. A loading guide and measured thermal history are needed for time-limited overloads.

$$
L_i=\frac{100\cdot I}{I_n}
$$

$$
L_i\approx \frac{100\times 1022.3911}{962.25045}
$$

$$
L_i\approx 106.25\,\text{\%}
$$

### Nameplate margin

A negative difference means the apparent load exceeds the kVA rating even before checking current.

$$
M_s=S_n-S
$$

$$
M_s\approx 1000-1062.5
$$

$$
M_s\approx -62.5\,\text{kVA}
$$

### Real-power margin at fixed power factor

Take the lower of the nameplate kVA ceiling and the kVA allowed by rated current at the actual secondary voltage.

$$
M_p=\lambda\cdot \left(\min\left(S_n,\frac{S_n\cdot V}{600}\right)-S\right)
$$

$$
M_p\approx 0.8\times \left(\min\left(1000,\frac{1000\times 600}{600}\right)-1062.5\right)
$$

$$
M_p\approx -50\,\text{kW}
$$

### Winding loss

Scale resistance heating by current squared at fixed winding temperature.

$$
P_w=P_r\cdot \left(\frac{I}{I_n}\right)^{2}
$$

$$
P_w\approx 11\times \left(\frac{1022.3911}{962.25045}\right)^{2}
$$

$$
P_w\approx 12.417969\,\text{kW}
$$

### Upstream real input

Add the assumed constant core loss and the current-dependent winding loss to useful load.

$$
P_s=P+P_0+P_w
$$

$$
P_s\approx 850+2+12.417969
$$

$$
P_s\approx 864.41797\,\text{kW}
$$

### Transformer efficiency

Use real power at both boundaries. High conversion efficiency does not prove acceptable loading.

$$
\eta=\frac{100\cdot P}{P_s}
$$

$$
\eta\approx \frac{100\times 850}{864.41797}
$$

$$
\eta\approx 98.33206\,\text{\%}
$$

Demand reaches 1,062.5 kVA and 1,022.39 A, with a current loading of 106.25%. Winding loss rises to 12.42 kW. The 98.33% efficiency hides an overload. Review reactive demand and coincident loading.

## Lab

Derive balanced three-phase real, reactive and apparent power. Sweep voltage and power factor at fixed useful load. Include transformer core and copper losses.

Require apparent demand within the nameplate kVA rating and secondary current within its 600 V rated-current limit. Winding temperature requires a separate thermal model.

Line current, transformer loading, loss budget and remaining kVA capacity.

## Plant Reality

### A transformer runs hot at only 850 kW

A 1,000 kVA transformer supplies a steady 850 kW. After a motor schedule changes, the winding temperature rises. The demand chart looks flat because it records real power. Magnetizing current also travels through the windings and creates heat without adding useful shaft work.

### Physical mechanism

At fixed line voltage and real power, current varies inversely with power factor. Copper losses therefore rise with the inverse square of power factor if resistance is unchanged. The oil and winding temperatures lag the electrical change, so compare thermal readings with the preceding load history.

### Reconstruct the low-power-factor interval

#### 1. Convert the load at 0.80 power factor

$$S=P/{\rm PF}$$

$$850/0.80$$

$$S=1062.5\ \mathrm{kVA}$$

#### 2. Find balanced line current at 600 V

$$I=S/(\sqrt3 V_{LL})$$

$$1062.5/(\sqrt3\,0.600)$$

$$I=1022\ \mathrm A$$

#### 3. Compare copper heating with operation at 0.95 power factor

$$P_{\rm Cu,2}/P_{\rm Cu,1}=(I_2/I_1)^2$$

$$(0.95/0.80)^2$$

$$P_{\rm Cu,2}/P_{\rm Cu,1}=1.41$$

### What to measure

The rated line current is about 962 A. Use installed meters to check true RMS current on each phase and the harmonic spectrum. Also check ambient temperature and cooling status. Do not open energized equipment to take a reading. Electric shock and arc flash can kill. Work on energized equipment is only for qualified electrical workers under the site procedure. A single overloaded phase can hide in a three-phase average. A gap between true and displacement power factor points to waveform distortion.

### Operating decision

Use 41% as the estimated rise in winding loss only. Core loss and heat rejection follow different mechanisms. Before crediting reactive compensation, establish whether fundamental reactive demand explains the excess current and obtain a harmonic and resonance assessment.

## Check your reasoning

### Can the kVA check alone approve the load?

A 1,000 kVA, 600 V transformer serves 900 kW at 0.95 power factor. The operating voltage is 560 V.

Demand is 947.37 kVA, below nameplate. Rated current permits only 1,000 × 560/600 = 933.33 kVA at this voltage. Current loading is about 101.5%, so review the low-voltage condition before accepting the service.

### What apparent power crosses their common transformer?

Two loads draw 300 kW and 400 kW. The first draws 200 kvar and the second supplies 100 kvar.

Sum real loads to 700 kW. Add signed vars to 100 kvar. The vector magnitude is 707.11 kVA. Summing individual magnitudes gives about 772.87 kVA and misses cancellation.

### How much energy is lost?

An energized unit has 2 kW core loss and 11 kW rated winding loss. It operates at half rated current for 12 hours.

Winding loss is 11 × 0.5² = 2.75 kW. Add the constant 2 kW for 4.75 kW total. Over 12 hours this is 57 kWh. Scaling every loss by current squared would understate core consumption.

### Can acceptable current conceal a nameplate overload?

Start from case A. Set Three-phase real load = 900 kW, Lagging power factor = 0.88, Secondary line voltage = 630 V. Require apparent demand within the nameplate kVA rating and secondary current within its 600 V rated-current limit. Winding temperature requires a separate thermal model.

### Apparent demand

Power factor is real power divided by apparent power. Use balanced RMS quantities at the secondary.

$$
S=\frac{P}{\lambda}
$$

$$
S\approx \frac{900}{0.88}
$$

$$
S\approx 1022.7273\,\text{kVA}
$$

### Secondary RMS current

Convert kVA to VA. Line-to-line voltage and line current require the square root of three.

$$
I=\frac{1000\cdot S}{\sqrt{3}\cdot V}
$$

$$
I\approx \frac{1000\times 1022.7273}{\sqrt{3}\times 630}
$$

$$
I\approx 937.25693\,\text{A}
$$

### Rated current at 600 V

Keep the nameplate reference at 600 V as the operating voltage changes.

$$
I_n=\frac{1000\cdot S_n}{\sqrt{3}\cdot 600}
$$

$$
I_n\approx \frac{1000\times 1000}{\sqrt{3}\times 600}
$$

$$
I_n\approx 962.25045\,\text{A}
$$

### Current loading

A value over 100% flags the steady current screen. A loading guide and measured thermal history are needed for time-limited overloads.

$$
L_i=\frac{100\cdot I}{I_n}
$$

$$
L_i\approx \frac{100\times 937.25693}{962.25045}
$$

$$
L_i\approx 97.402597\,\text{\%}
$$

### Nameplate margin

A negative difference means the apparent load exceeds the kVA rating even before checking current.

$$
M_s=S_n-S
$$

$$
M_s\approx 1000-1022.7273
$$

$$
M_s\approx -22.727273\,\text{kVA}
$$

### Real-power margin at fixed power factor

Take the lower of the nameplate kVA ceiling and the kVA allowed by rated current at the actual secondary voltage.

$$
M_p=\lambda\cdot \left(\min\left(S_n,\frac{S_n\cdot V}{600}\right)-S\right)
$$

$$
M_p\approx 0.88\times \left(\min\left(1000,\frac{1000\times 630}{600}\right)-1022.7273\right)
$$

$$
M_p\approx -20\,\text{kW}
$$

Current loading = 97.4026 %. Nameplate margin = -22.7273 kVA. Real-power margin at fixed power factor = -20 kW. The selected test fails. The high secondary voltage reduces current, but the load still exceeds 1,000 kVA. Reduce demand by at least 20 kW at unchanged power factor.

### Can a positive kVA margin coexist with excess current?

Start from case B. Set Three-phase real load = 930 kW, Lagging power factor = 0.95, Secondary line voltage = 570 V. Require apparent demand within the nameplate kVA rating and secondary current within its 600 V rated-current limit. Winding temperature requires a separate thermal model.

### Apparent demand

Power factor is real power divided by apparent power. Use balanced RMS quantities at the secondary.

$$
S=\frac{P}{\lambda}
$$

$$
S\approx \frac{930}{0.95}
$$

$$
S\approx 978.94737\,\text{kVA}
$$

### Secondary RMS current

Convert kVA to VA. Line-to-line voltage and line current require the square root of three.

$$
I=\frac{1000\cdot S}{\sqrt{3}\cdot V}
$$

$$
I\approx \frac{1000\times 978.94737}{\sqrt{3}\times 570}
$$

$$
I\approx 991.5711\,\text{A}
$$

### Rated current at 600 V

Keep the nameplate reference at 600 V as the operating voltage changes.

$$
I_n=\frac{1000\cdot S_n}{\sqrt{3}\cdot 600}
$$

$$
I_n\approx \frac{1000\times 1000}{\sqrt{3}\times 600}
$$

$$
I_n\approx 962.25045\,\text{A}
$$

### Current loading

A value over 100% flags the steady current screen. A loading guide and measured thermal history are needed for time-limited overloads.

$$
L_i=\frac{100\cdot I}{I_n}
$$

$$
L_i\approx \frac{100\times 991.5711}{962.25045}
$$

$$
L_i\approx 103.04709\,\text{\%}
$$

### Nameplate margin

A negative difference means the apparent load exceeds the kVA rating even before checking current.

$$
M_s=S_n-S
$$

$$
M_s\approx 1000-978.94737
$$

$$
M_s\approx 21.052632\,\text{kVA}
$$

### Real-power margin at fixed power factor

Take the lower of the nameplate kVA ceiling and the kVA allowed by rated current at the actual secondary voltage.

$$
M_p=\lambda\cdot \left(\min\left(S_n,\frac{S_n\cdot V}{600}\right)-S\right)
$$

$$
M_p\approx 0.95\times \left(\min\left(1000,\frac{1000\times 570}{600}\right)-978.94737\right)
$$

$$
M_p\approx -27.5\,\text{kW}
$$

Current loading = 103.047 %. Nameplate margin = 21.0526 kVA. Real-power margin at fixed power factor = -27.5 kW. The selected test fails. The lower voltage raises current above its winding limit before demand reaches 1,000 kVA. At this power factor a 27.5 kW reduction is required.

**Pitfall** · Using real kW in place of kVA to calculate current

Divide real power by true power factor first. At 0.80 power factor, omitting this step understates actual current by 20%.

**Pitfall** · Increasing the allowable current when supply voltage falls

Convert nameplate kVA using rated voltage. Calculate actual current separately with measured voltage.

## Practice 1

1.1 · Use case A with Three-phase real load set to 300 kW. Keep the other inputs fixed. Find Current loading (%).

1.2 · Use case A with Three-phase real load set to 520 kW. Keep the other inputs fixed. Find Current loading (%).

1.3 · Use case A with Three-phase real load set to 740 kW. Keep the other inputs fixed. Find Current loading (%).

1.4 · Use case A with Three-phase real load set to 980 kW. Keep the other inputs fixed. Find Current loading (%).

1.5 · Use case A with Three-phase real load set to 1200 kW. Keep the other inputs fixed. Find Current loading (%).

## Practice 2

2.1 · Use case B with Lagging power factor set to 0.6. Keep the other inputs fixed. Find Winding loss (kW).

2.2 · Use case B with Lagging power factor set to 0.7. Keep the other inputs fixed. Find Winding loss (kW).

2.3 · Use case B with Lagging power factor set to 0.79. Keep the other inputs fixed. Find Winding loss (kW).

2.4 · Use case B with Lagging power factor set to 0.89. Keep the other inputs fixed. Find Winding loss (kW).

2.5 · Use case B with Lagging power factor set to 1. Keep the other inputs fixed. Find Winding loss (kW).

## Knowledge check

1. Which change increases secondary current with useful kW and voltage held fixed?

- A. A lower power factor
- B. A reduced annual operating time
- C. A higher nameplate kVA alone
- D. A smaller core loss alone

2. What remains in this loss model at zero secondary load while energized?

- A. Full-load reactive demand
- B. Core loss
- C. Rated winding loss
- D. Rated electrical output

3. Where should local reactive supply connect to reduce transformer secondary current for an inductive load?

- A. Across a separate isolated service
- B. Only ahead of the primary meter
- C. On the shaft of a disconnected motor
- D. On the load side of the transformer

4. Which measurement directly tests the winding-current screen under distorted loading?

- A. Fundamental displacement angle alone
- B. Monthly kWh alone
- C. True RMS phase currents compared with their ratings
- D. Nameplate efficiency alone

5. Given Three-phase real load = 320 kW, Lagging power factor = 0.6, find Inductive reactive demand.

- A. 621.9682 kvar
- B. 240 kvar
- C. 426.6667 kvar
- D. 739.0083 kvar

6. Given Transformer nameplate = 1800 kVA, Apparent demand = 800 kVA, find Nameplate margin.

- A. 1000 kVA
- B. 1799 kVA
- C. -799 kVA
- D. 2600 kVA

7. Given Rated-current winding loss = 16 kW, Secondary RMS current = 925.24081601 A, Rated current at 600 V = 1395.2631505 A, find Winding loss.

- A. 4.062157 kW
- B. 7.035862 kW
- C. 0.4397414 kW
- D. 36.38502 kW

8. Given Three-phase real load = 760 kW, Upstream real input = 772.81451882 kW, find Transformer efficiency.

- A. 89.40167 %
- B. 56.77769 %
- C. 170.3331 %
- D. 98.34184 %

## Research extension

Fit no-load and current-squared losses to simultaneous primary and secondary meter data at several temperatures. Estimate uncertainty in the small difference between two large readings. Compare the fitted model with an independent high-current period and quantify the impact on available expansion capacity.

## References

- [Electrical Installation Guide · Reactive power](https://www.electrical-installation.org/enwiki/Definition_of_reactive_power)
- [Electrical Installation Guide · MV/LV transformer selection](https://www.electrical-installation.org/enwiki/Choice_of_MV/LV_transformer)

# EST12 · Feeder losses and voltage regulation

## Can the receiving voltage fail before the cable reaches its current limit?

- Derive the high-voltage root of the balanced two-bus power-flow equation.
- Predict the bias of a linearized voltage estimate as route length changes.
- Separate the operating thresholds set by voltage drop and line current.
- Close real and reactive power balances with independent current calculations.

## Specify where the power is demanded

The receiving plant requires 3 MW at its terminals. A series feeder consumes real power along its length, so the sending generator must deliver more than 3 MW. If a study enters the source measurement as the load requirement and adds losses again, the inferred current is too large.

In this problem a regulated plant maintains its terminal real and reactive demand as voltage varies. The assumption makes the current unknown until the voltage is known. Specifying a fixed current from a nominal voltage is a useful first iteration, but can misclassify a marginal design.

![EST12 · Feeder losses and voltage regulation](EST12_equipment.svg)

Specify line-to-line voltage. A balanced per-phase model refers all quantities to one voltage base. Resistance dissipates power. Reactance also rotates the voltage phasor and changes its magnitude. A constant-power load draws more current as voltage falls. Check the high-voltage solution.

## The impedance has two effects

Resistance produces conductor heating and an in-phase voltage drop relative to current. Reactance produces a voltage difference at right angles to current. The current itself lags the receiving voltage. Projecting both drops onto the receiving-voltage axis produces the combination of resistance times real power and reactance times reactive power.

The perpendicular projection changes the angle between terminal voltages. It also affects the magnitude indirectly through the length of the resulting phasor. Omitting this projection is a second approximation, separate from replacing the receiving voltage with the sending voltage in the current calculation.

![EST12 · Feeder losses and voltage regulation](EST12_detail.svg)

A longer feeder increases loss and voltage drop even when the useful load stays constant.

## Why the receiving voltage feeds back into current

Longer routes increase series impedance. A drop in terminal voltage raises the current needed by a constant-power load, which increases the voltage difference again. The extra current also raises conductor temperature and may increase resistance. The model solves the electrical feedback exactly for fixed impedance and holds the thermal feedback outside its boundary.

Contrast an impedance load. If voltage falls to 95% of nominal, a fixed resistance draws 95% of the original current, while a constant-power load with fixed power factor draws about 105.3%. A model that matches the same nominal test can therefore give the wrong response under stress.

![EST12 · Feeder losses and voltage regulation](EST12_study.svg)

Vary Route length with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. Voltage drop and current both increase with distance. At 9 km the voltage drop exceeds 5% while current remains below 180 A.

## Separate conductor heating and service quality

A current rating is a thermal constraint for specified installation and environmental conditions. A voltage criterion represents the receiving equipment’s required service. A long route at moderate current may violate the latter before conductor heating approaches the rating. Adding a larger source transformer does little if the series impedance remains dominant.

The demonstration compares the drop with 5% of sending voltage and current with 180 A. Both are instructional thresholds. A project needs a source-voltage range, measured or calculated conductor temperature, equipment tolerances and a separate check of starting and fault conditions.

![Current and voltage give different verdicts](EST12_principle.svg)

**Figure 4 · Current and voltage give different verdicts.** At a 3 MW receiving load and 0.90 power factor both feeders are below 180 A. The 9 km route loses 6.00% of the sending voltage and violates the 5% criterion. Each black tick marks its own limit.

## Read the voltage profile as a diagnostic

In a series path with no intermediate loads, the same phasor current flows throughout. The complex voltage varies linearly with distance when impedance per length is uniform. Its magnitude need not form a perfectly straight line. An intermediate meter can reveal a missing branch, a regulator, unequal cable sections or an inconsistent meter reference.

Plot voltages with synchronized load records. A rising temperature can increase drop across a long shift even when receiving power is nearly unchanged. A step change at fixed load is more consistent with switching or tap action. Separate these mechanisms before using the data to identify a single effective impedance.

![Read the magnitude along the series feeder](EST12_decision.svg)

**Figure 5 · Read the magnitude along the series feeder.** The source is 13.8 kV. The midpoint follows from half the complex voltage drop along a uniform feeder with no intermediate loads. The red line is 95% of sending voltage. A sudden step in an actual survey calls for a separate explanation.

![Operating map · Voltage drop relative to source](EST12_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Route length and vertically for Receiving real load. Both voltage drop at or below 5% and line current at or below 180 A are required. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Balanced radial series impedance, fixed sending voltage, lagging constant-power load and no line charging, tap action or other injections. Use the high-voltage root on the specified range. A 5% drop and 180 A ceiling are teaching criteria only. Actual conductor temperature, system voltage requirements and protection must be studied separately.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $L$ | Route length | km | length |
| $P$ | Receiving real load | MW | power |
| $r$ | Resistance per phase per km | Ω/km | res |
| $x$ | Reactance per phase per km | Ω/km | react |
| $\lambda$ | Receiving power factor lagging | 1 | pf |
| $V_s$ | Sending line voltage | kV | voltage |
| $Q$ | Lagging load | Mvar | reactive |
| $R$ | Phase resistance | Ω | ohm |
| $X$ | Phase reactance | Ω | induct |
| $A$ | Longitudinal product | kV² | along |
| $B$ | Quadrature product | kV² | cross |
| $V_l$ | Linear estimate | kV | linear |
| $\Delta$ | Power-flow discriminant | kV⁴ | disc |
| $V_r$ | Receiving line voltage | kV | received |
| $I$ | Receiving current | A | current |
| $P_l$ | Total conductor heating | kW | loss |
| $d$ | Voltage drop relative to source | % | reg |
| $\epsilon$ | Linear voltage bias | V | error |

Per-phase ohms multiplied by three-phase MW or Mvar give squared kV in the balanced line-to-line expression. The discriminant therefore has units of kV to the fourth power.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

Treat the load as balanced, constant complex power. Positive reactive demand adds to the longitudinal drop.

$$
R=r\cdot L
$$

Use one-way route length for each conductor in this balanced circuit.

$$
X=x\cdot L
$$

Reactance represents the quadrature voltage term. It has the same unit as resistance.

$$
A=R\cdot P+X\cdot Q
$$

With three-phase power in MW and line voltage in kV, resistance times real power and reactance times vars both have units of squared kV.

$$
B=X\cdot P-R\cdot Q
$$

This term captures the angle effect neglected in a first-order magnitude estimate.

$$
V_l=V_s-\frac{A}{V_s}
$$

Approximate the current with its sending-voltage magnitude and drop the quadrature correction.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

The allowed range keeps this nonnegative. A negative value outside the range means no real solution in the two-bus model.

$$
V_r=\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}
$$

Use the branch that approaches source voltage as load tends to zero.

$$
I=\frac{1000\cdot P}{\sqrt{3}\cdot \lambda\cdot V_r}
$$

Use actual receiving voltage. MW divided by kV gives kA before converting to A.

$$
P_l=\frac{3\cdot R\cdot {I}^{2}}{1000}
$$

Sum three phase losses in watts and divide by 1,000.

$$
d=100\cdot \left(1-\frac{V_r}{V_s}\right)
$$

Compare with an illustrative 5% drop screen. The denominator is the sending voltage.

$$
\epsilon=1000\cdot \left(V_l-V_r\right)
$$

Positive bias means the shortcut overstates the receiving voltage. Multiply by 1,000 to convert kV to V.

## Derivation

### Project the complex drop

Choose the receiving phase voltage as the angle reference. With line voltage $V_r$ and total complex power $P+jQ$, the line current is $(P-jQ)/(\sqrt3 V_r)$. Multiply by $R+jX$ and scale the phase voltage equation by $\sqrt3$. The resulting sending phasor in that reference is $V_r+(A+jB)/V_r$, with $A=RP+XQ$ and $B=XP-RQ$.

### Solve for squared voltage

Taking the squared magnitude gives $V_s^2=V_r^2+2A+(A^2+B^2)/V_r^2$. Substitute $u=V_r^2$ and multiply by $u$ to obtain $u^2+(2A-V_s^2)u+A^2+B^2=0$. Its discriminant simplifies to $V_s^4-4V_s^2A-4B^2$. Only the plus sign gives $u=V_s^2$ in the no-load limit.

### Recover branch losses and input

Each conductor dissipates $I^2R$. Sum the three and use $3I^2=(P^2+Q^2)/V_r^2$ in consistent base units. Then $P_s=P+R(P^2+Q^2)/V_r^2$ and $Q_s=Q+X(P^2+Q^2)/V_r^2$. Checking both balances can reveal a hidden phase conversion even when the voltage magnitude looks plausible.

## Go deeper

### Estimate the dropped terms

Set $a=A/V_s^2$ and $b=B/V_s^2$. Expanding the exact root for small products gives $V_r/V_s\approx1-a-a^2-b^2/2$. The linear screen retains only $1-a$. For constant load, both products scale with length. Doubling a short route should approximately quadruple the absolute bias before higher terms become significant.

### Locate a false pass

Hold case B inputs fixed except length. At 7.60 km the linear estimate is 13.147 kV and the exact value is 13.109 kV. The 95% floor is 13.110 kV. The shortcut accepts the case and the full model rejects it. Use bisection on the unrounded result to find the crossing near 7.589 km. Refine the bracket separately from the slider grid.

### Track approach to the solution boundary

As the discriminant approaches zero, the two voltage roots coalesce. A derivative of the upper root contains a term proportional to the reciprocal square root of that discriminant. Small load changes can then shift predicted voltage substantially. A negative value signals failure of this specified steady model. A dynamic stability assessment requires control and load dynamics.

## Near plant

Supply 3 MW at 0.90 lagging power factor through a 4 km feeder from a 13.8 kV bus.

- Route length  $L=4\,\text{km}$
- Receiving real load  $P=3\,\text{MW}$
- Resistance per phase per km  $r=0.25\,\text{Ω/km}$
- Reactance per phase per km  $x=0.3\,\text{Ω/km}$
- Receiving power factor lagging  $\lambda=0.9$
- Sending line voltage  $V_s=13.8\,\text{kV}$

### Lagging load

Treat the load as balanced, constant complex power. Positive reactive demand adds to the longitudinal drop.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

$$
Q\approx 3\times \sqrt{\frac{1}{{0.9}^{2}}-1}
$$

$$
Q\approx 1.4529663\,\text{Mvar}
$$

### Phase resistance

Use one-way route length for each conductor in this balanced circuit.

$$
R=r\cdot L
$$

$$
R\approx 0.25\times 4
$$

$$
R\approx 1\,\text{Ω}
$$

### Phase reactance

Reactance represents the quadrature voltage term. It has the same unit as resistance.

$$
X=x\cdot L
$$

$$
X\approx 0.3\times 4
$$

$$
X\approx 1.2\,\text{Ω}
$$

### Longitudinal product

With three-phase power in MW and line voltage in kV, resistance times real power and reactance times vars both have units of squared kV.

$$
A=R\cdot P+X\cdot Q
$$

$$
A\approx 1\times 3+1.2\times 1.4529663
$$

$$
A\approx 4.7435596\,\text{kV²}
$$

### Quadrature product

This term captures the angle effect neglected in a first-order magnitude estimate.

$$
B=X\cdot P-R\cdot Q
$$

$$
B\approx 1.2\times 3-1\times 1.4529663
$$

$$
B\approx 2.1470337\,\text{kV²}
$$

### Linear estimate

Approximate the current with its sending-voltage magnitude and drop the quadrature correction.

$$
V_l=V_s-\frac{A}{V_s}
$$

$$
V_l\approx 13.8-\frac{4.7435596}{13.8}
$$

$$
V_l\approx 13.456264\,\text{kV}
$$

### Power-flow discriminant

The allowed range keeps this nonnegative. A negative value outside the range means no real solution in the two-bus model.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.8}^{4}-4\times {13.8}^{2}\times 4.7435596-4\times {2.1470337}^{2}
$$

$$
\Delta\approx 32635.501\,\text{kV⁴}
$$

### Receiving line voltage

Use the branch that approaches source voltage as load tends to zero.

$$
V_r=\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}
$$

$$
V_r\approx \sqrt{\frac{{13.8}^{2}-2\times 4.7435596+\sqrt{32635.501}}{2}}
$$

$$
V_r\approx 13.446298\,\text{kV}
$$

### Receiving current

Use actual receiving voltage. MW divided by kV gives kA before converting to A.

$$
I=\frac{1000\cdot P}{\sqrt{3}\cdot \lambda\cdot V_r}
$$

$$
I\approx \frac{1000\times 3}{\sqrt{3}\times 0.9\times 13.446298}
$$

$$
I\approx 143.12496\,\text{A}
$$

### Total conductor heating

Sum three phase losses in watts and divide by 1,000.

$$
P_l=\frac{3\cdot R\cdot {I}^{2}}{1000}
$$

$$
P_l\approx \frac{3\times 1\times {143.12496}^{2}}{1000}
$$

$$
P_l\approx 61.454264\,\text{kW}
$$

### Voltage drop relative to source

Compare with an illustrative 5% drop screen. The denominator is the sending voltage.

$$
d=100\cdot \left(1-\frac{V_r}{V_s}\right)
$$

$$
d\approx 100\times \left(1-\frac{13.446298}{13.8}\right)
$$

$$
d\approx 2.5630573\,\text{\%}
$$

### Linear voltage bias

Positive bias means the shortcut overstates the receiving voltage. Multiply by 1,000 to convert kV to V.

$$
\epsilon=1000\cdot \left(V_l-V_r\right)
$$

$$
\epsilon\approx 1000\times \left(13.456264-13.446298\right)
$$

$$
\epsilon\approx 9.9657044\,\text{V}
$$

The receiving voltage is 13.446 kV. A 2.56% drop and 143.12 A leave both teaching constraints slack. The linear estimate is about 10 V high.

## Remote plant

Increase the route to 9 km with the same conductor, source and required receiving power.

- Route length  $L=9\,\text{km}$
- Receiving real load  $P=3\,\text{MW}$
- Resistance per phase per km  $r=0.25\,\text{Ω/km}$
- Reactance per phase per km  $x=0.3\,\text{Ω/km}$
- Receiving power factor lagging  $\lambda=0.9$
- Sending line voltage  $V_s=13.8\,\text{kV}$

### Lagging load

Treat the load as balanced, constant complex power. Positive reactive demand adds to the longitudinal drop.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

$$
Q\approx 3\times \sqrt{\frac{1}{{0.9}^{2}}-1}
$$

$$
Q\approx 1.4529663\,\text{Mvar}
$$

### Phase resistance

Use one-way route length for each conductor in this balanced circuit.

$$
R=r\cdot L
$$

$$
R\approx 0.25\times 9
$$

$$
R\approx 2.25\,\text{Ω}
$$

### Phase reactance

Reactance represents the quadrature voltage term. It has the same unit as resistance.

$$
X=x\cdot L
$$

$$
X\approx 0.3\times 9
$$

$$
X\approx 2.7\,\text{Ω}
$$

### Longitudinal product

With three-phase power in MW and line voltage in kV, resistance times real power and reactance times vars both have units of squared kV.

$$
A=R\cdot P+X\cdot Q
$$

$$
A\approx 2.25\times 3+2.7\times 1.4529663
$$

$$
A\approx 10.673009\,\text{kV²}
$$

### Quadrature product

This term captures the angle effect neglected in a first-order magnitude estimate.

$$
B=X\cdot P-R\cdot Q
$$

$$
B\approx 2.7\times 3-2.25\times 1.4529663
$$

$$
B\approx 4.8308258\,\text{kV²}
$$

### Linear estimate

Approximate the current with its sending-voltage magnitude and drop the quadrature correction.

$$
V_l=V_s-\frac{A}{V_s}
$$

$$
V_l\approx 13.8-\frac{10.673009}{13.8}
$$

$$
V_l\approx 13.026594\,\text{kV}
$$

### Power-flow discriminant

The allowed range keeps this nonnegative. A negative value outside the range means no real solution in the two-bus model.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.8}^{4}-4\times {13.8}^{2}\times 10.673009-4\times {4.8308258}^{2}
$$

$$
\Delta\approx 28043.775\,\text{kV⁴}
$$

### Receiving line voltage

Use the branch that approaches source voltage as load tends to zero.

$$
V_r=\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}
$$

$$
V_r\approx \sqrt{\frac{{13.8}^{2}-2\times 10.673009+\sqrt{28043.775}}{2}}
$$

$$
V_r\approx 12.972215\,\text{kV}
$$

### Receiving current

Use actual receiving voltage. MW divided by kV gives kA before converting to A.

$$
I=\frac{1000\cdot P}{\sqrt{3}\cdot \lambda\cdot V_r}
$$

$$
I\approx \frac{1000\times 3}{\sqrt{3}\times 0.9\times 12.972215}
$$

$$
I\approx 148.35561\,\text{A}
$$

### Total conductor heating

Sum three phase losses in watts and divide by 1,000.

$$
P_l=\frac{3\cdot R\cdot {I}^{2}}{1000}
$$

$$
P_l\approx \frac{3\times 2.25\times {148.35561}^{2}}{1000}
$$

$$
P_l\approx 148.56336\,\text{kW}
$$

### Voltage drop relative to source

Compare with an illustrative 5% drop screen. The denominator is the sending voltage.

$$
d=100\cdot \left(1-\frac{V_r}{V_s}\right)
$$

$$
d\approx 100\times \left(1-\frac{12.972215}{13.8}\right)
$$

$$
d\approx 5.9984401\,\text{\%}
$$

### Linear voltage bias

Positive bias means the shortcut overstates the receiving voltage. Multiply by 1,000 to convert kV to V.

$$
\epsilon=1000\cdot \left(V_l-V_r\right)
$$

$$
\epsilon\approx 1000\times \left(13.026594-12.972215\right)
$$

$$
\epsilon\approx 54.378276\,\text{V}
$$

Current is only 148.36 A against a 180 A screen, but voltage falls to 12.972 kV. The 6.00% drop exceeds the assumed limit. A thermal check alone would accept an unsuitable route.

## Lab

Solve for receiving voltage, current and losses as distance, power and impedance change. Compare the linear and exact solutions, then check the complex-voltage balance in the notebook.

Both voltage drop at or below 5% and line current at or below 180 A are required.

Receiving voltage, losses and the operating range where the approximation is acceptable.

## Plant Reality

### Why a distant motor bus sags more than the quick estimate

A process expansion draws 3 MW at 0.90 power factor through a 9 km feeder. The source stays at 13.8 kV while the remote bus measures about 12.97 kV. A calculation using nominal current understates the drop because a regulated constant-power load draws more current as its terminal voltage falls.

### Physical mechanism

Both resistance and reactance affect voltage. Only the resistive component directly accounts for conductor heating in this model. Using the full voltage-magnitude difference times current as real loss would assign a fictitious energy cost to part of the reactive drop.

### Check the receiving-end solution against the meters

#### 1. Use the solved receiving voltage for the load current

$$I=\frac{P}{\sqrt3 V_r\,{\rm PF}}$$

$$\frac{3000}{\sqrt3(12.972)(0.90)}$$

$$I=148.36\ \mathrm A$$

#### 2. Evaluate three conductors at 2.25 ohms per phase

$$P_{\rm loss}=3I^2R$$

$$3(148.36)^2(2.25)$$

$$P_{\rm loss}\approx 148\,600\ \mathrm W$$

#### 3. Compare with the example’s 5% drop criterion

$$d=100(1-V_r/V_s)$$

$$100(1-12.972/13.8)$$

$$d=6.00\%$$

### What to measure

Synchronize the terminal voltage, real power and reactive power readings. With no taps or other loads between meters, sending power should approach 3.149 MW. If voltage disagreement persists with plausible losses, check regulator tap records, voltage transformer ratios and the assumed load response.

### Operating decision

A sustained 6% drop exceeds the study allowance. Separate it from a short motor-start dip using event records. Recheck the feeder model at minimum source voltage and maximum conductor temperature before assigning a new load allowance.

## Check your reasoning

### How much power should the difference between end meters show?

A three-wire circuit carries 150 A through 2 Ω resistance per phase.

Each phase dissipates 150² × 2 = 45,000 W. Three phases dissipate 135 kW. A 3 MW receiving load then needs 3.135 MW sent before other equipment losses. A single-phase calculation misses 90 kW.

### What is the consequence for calculated heating?

An analyst uses 13.8 kV for a 3 MW, 0.90 power-factor receiving load on the 9 km route.

Nominal voltage gives 139.46 A, while the solved receiving voltage gives 148.36 A. Heating scales with the square, so the shortcut estimates about 88.4% of the actual conductor loss. Use receiving voltage in the current relation.

### Why do two reports show 5.80% and 6.15% for the same event?

A meter pair records 13.8 kV sent and 13.0 kV received.

The magnitude difference is 0.8 kV. Divide by 13.8 for 5.80% and by 13.0 for 6.15%. The reports use different reference voltages. Apply the denominator stated in the service criterion before comparing compliance.

### Does checking current alone give the same verdict?

Start from case A. Set Route length = 7.5 km, Receiving real load = 3.1 MW. Both voltage drop at or below 5% and line current at or below 180 A are required.

### Lagging load

Treat the load as balanced, constant complex power. Positive reactive demand adds to the longitudinal drop.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

$$
Q\approx 3.1\times \sqrt{\frac{1}{{0.9}^{2}}-1}
$$

$$
Q\approx 1.5013985\,\text{Mvar}
$$

### Phase resistance

Use one-way route length for each conductor in this balanced circuit.

$$
R=r\cdot L
$$

$$
R\approx 0.25\times 7.5
$$

$$
R\approx 1.875\,\text{Ω}
$$

### Phase reactance

Reactance represents the quadrature voltage term. It has the same unit as resistance.

$$
X=x\cdot L
$$

$$
X\approx 0.3\times 7.5
$$

$$
X\approx 2.25\,\text{Ω}
$$

### Longitudinal product

With three-phase power in MW and line voltage in kV, resistance times real power and reactance times vars both have units of squared kV.

$$
A=R\cdot P+X\cdot Q
$$

$$
A\approx 1.875\times 3.1+2.25\times 1.5013985
$$

$$
A\approx 9.1906467\,\text{kV²}
$$

### Quadrature product

This term captures the angle effect neglected in a first-order magnitude estimate.

$$
B=X\cdot P-R\cdot Q
$$

$$
B\approx 2.25\times 3.1-1.875\times 1.5013985
$$

$$
B\approx 4.1598778\,\text{kV²}
$$

### Power-flow discriminant

The allowed range keeps this nonnegative. A negative value outside the range means no real solution in the two-bus model.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.8}^{4}-4\times {13.8}^{2}\times 9.1906467-4\times {4.1598778}^{2}
$$

$$
\Delta\approx 29197.108\,\text{kV⁴}
$$

### Receiving line voltage

Use the branch that approaches source voltage as load tends to zero.

$$
V_r=\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}
$$

$$
V_r\approx \sqrt{\frac{{13.8}^{2}-2\times 9.1906467+\sqrt{29197.108}}{2}}
$$

$$
V_r\approx 13.094471\,\text{kV}
$$

### Receiving current

Use actual receiving voltage. MW divided by kV gives kA before converting to A.

$$
I=\frac{1000\cdot P}{\sqrt{3}\cdot \lambda\cdot V_r}
$$

$$
I\approx \frac{1000\times 3.1}{\sqrt{3}\times 0.9\times 13.094471}
$$

$$
I\approx 151.86952\,\text{A}
$$

### Voltage drop relative to source

Compare with an illustrative 5% drop screen. The denominator is the sending voltage.

$$
d=100\cdot \left(1-\frac{V_r}{V_s}\right)
$$

$$
d\approx 100\times \left(1-\frac{13.094471}{13.8}\right)
$$

$$
d\approx 5.112532\,\text{\%}
$$

Voltage drop relative to source = 5.11253 %. Receiving current = 151.87 A. The selected test fails. The receiving voltage fails the 5% drop screen before current reaches 180 A. The current reading alone would accept this case.

### Which limit should the operator investigate first?

Start from case B. Set Route length = 5 km, Receiving real load = 4 MW. Both voltage drop at or below 5% and line current at or below 180 A are required.

### Lagging load

Treat the load as balanced, constant complex power. Positive reactive demand adds to the longitudinal drop.

$$
Q=P\cdot \sqrt{\frac{1}{{\lambda}^{2}}-1}
$$

$$
Q\approx 4\times \sqrt{\frac{1}{{0.9}^{2}}-1}
$$

$$
Q\approx 1.9372884\,\text{Mvar}
$$

### Phase resistance

Use one-way route length for each conductor in this balanced circuit.

$$
R=r\cdot L
$$

$$
R\approx 0.25\times 5
$$

$$
R\approx 1.25\,\text{Ω}
$$

### Phase reactance

Reactance represents the quadrature voltage term. It has the same unit as resistance.

$$
X=x\cdot L
$$

$$
X\approx 0.3\times 5
$$

$$
X\approx 1.5\,\text{Ω}
$$

### Longitudinal product

With three-phase power in MW and line voltage in kV, resistance times real power and reactance times vars both have units of squared kV.

$$
A=R\cdot P+X\cdot Q
$$

$$
A\approx 1.25\times 4+1.5\times 1.9372884
$$

$$
A\approx 7.9059326\,\text{kV²}
$$

### Quadrature product

This term captures the angle effect neglected in a first-order magnitude estimate.

$$
B=X\cdot P-R\cdot Q
$$

$$
B\approx 1.5\times 4-1.25\times 1.9372884
$$

$$
B\approx 3.5783895\,\text{kV²}
$$

### Power-flow discriminant

The allowed range keeps this nonnegative. A negative value outside the range means no real solution in the two-bus model.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.8}^{4}-4\times {13.8}^{2}\times 7.9059326-4\times {3.5783895}^{2}
$$

$$
\Delta\approx 30193.751\,\text{kV⁴}
$$

### Receiving line voltage

Use the branch that approaches source voltage as load tends to zero.

$$
V_r=\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}
$$

$$
V_r\approx \sqrt{\frac{{13.8}^{2}-2\times 7.9059326+\sqrt{30193.751}}{2}}
$$

$$
V_r\approx 13.198326\,\text{kV}
$$

### Receiving current

Use actual receiving voltage. MW divided by kV gives kA before converting to A.

$$
I=\frac{1000\cdot P}{\sqrt{3}\cdot \lambda\cdot V_r}
$$

$$
I\approx \frac{1000\times 4}{\sqrt{3}\times 0.9\times 13.198326}
$$

$$
I\approx 194.41868\,\text{A}
$$

### Voltage drop relative to source

Compare with an illustrative 5% drop screen. The denominator is the sending voltage.

$$
d=100\cdot \left(1-\frac{V_r}{V_s}\right)
$$

$$
d\approx 100\times \left(1-\frac{13.198326}{13.8}\right)
$$

$$
d\approx 4.3599555\,\text{\%}
$$

Voltage drop relative to source = 4.35996 %. Receiving current = 194.419 A. The selected test fails. Voltage passes, but current exceeds the assumed ampacity. Investigate the conductor and its thermal conditions first.

**Pitfall** · Doubling a three-phase one-way length to account for the return

The balanced three-phase model already includes the three conductor currents. Calculate each phase impedance from its actual route.

**Pitfall** · Reducing the drop to resistance times current magnitude

Project the complex impedance drop into the voltage reference. Reactive load and the quadrature component change the result.

## Practice 1

1.1 · Use case A with Route length set to 1 km. Keep the other inputs fixed. Find Voltage drop relative to source (%).

1.2 · Use case A with Route length set to 3.5 km. Keep the other inputs fixed. Find Voltage drop relative to source (%).

1.3 · Use case A with Route length set to 6.5 km. Keep the other inputs fixed. Find Voltage drop relative to source (%).

1.4 · Use case A with Route length set to 9.5 km. Keep the other inputs fixed. Find Voltage drop relative to source (%).

1.5 · Use case A with Route length set to 12 km. Keep the other inputs fixed. Find Voltage drop relative to source (%).

## Practice 2

2.1 · Use case B with Receiving real load set to 1 MW. Keep the other inputs fixed. Find Total conductor heating (kW).

2.2 · Use case B with Receiving real load set to 1.7 MW. Keep the other inputs fixed. Find Total conductor heating (kW).

2.3 · Use case B with Receiving real load set to 2.4 MW. Keep the other inputs fixed. Find Total conductor heating (kW).

2.4 · Use case B with Receiving real load set to 3.3 MW. Keep the other inputs fixed. Find Total conductor heating (kW).

2.5 · Use case B with Receiving real load set to 4 MW. Keep the other inputs fixed. Find Total conductor heating (kW).

## Knowledge check

1. Which root is continuous with the unloaded energized feeder?

- A. The negative voltage magnitude
- B. The larger positive squared-voltage root
- C. The lower squared-voltage root
- D. The discriminant itself

2. What changes first when a fixed-power load experiences a small voltage reduction at constant power factor?

- A. Its required current increases
- B. Its required current falls in proportion to voltage
- C. Its series resistance vanishes
- D. Its apparent power becomes zero

3. What does the longitudinal product contain for a lagging load?

- A. Three times phase resistance alone
- B. Only the magnitude of line current
- C. Reactance times real power alone
- D. Resistance times real power plus reactance times reactive demand

4. Which conclusion follows from meeting only the 180 A teaching limit?

- A. All transformer limits are satisfied
- B. Voltage must exceed 95% of sending voltage
- C. The linear voltage model is exact
- D. The assumed current screen passes

5. Given Reactance per phase per km = 0.27 Ω/km, Route length = 3.5 km, find Phase reactance.

- A. 0.07714286 Ω
- B. 0.945 Ω
- C. 0.27 Ω
- D. 3.5 Ω

6. Given Sending line voltage = 14.1 kV, Longitudinal product = 4.655955882 kV², Quadrature product = 4.2450176472 kV², find Power-flow discriminant.

- A. 43155.94 kV⁴
- B. 20640.7 kV⁴
- C. 35750.73 kV⁴
- D. 39453.24 kV⁴

7. Given Phase resistance = 0.18 Ω, Receiving current = 66.111468319 A, find Total conductor heating.

- A. 72.84544 kW
- B. 1.362658 kW
- C. 2.360192 kW
- D. 13.11218 kW

8. Given Linear estimate = 14.045571916 kV, Receiving line voltage = 14.032600962 kV, find Linear voltage bias.

- A. 12.97095 V
- B. 22.46635 V
- C. 7.488784 V
- D. 11.79178 V

## Research extension

Implement a backward and forward current sweep in complex arithmetic. Compare its converged receiving voltage with the quadratic root across the length range. Add a midpoint load while preserving total demand, then quantify the error from placing every load at the end. Report residual tolerances, iterations and any change in the voltage screening decision.

## References

- [Electrical Installation Guide · Steady-load voltage drop](https://www.electrical-installation.org/enwiki/Calculation_of_voltage_drop_in_steady_load_conditions)
- [MATPOWER manual · Radial distribution power flow](https://matpower.app/manual/matpower/DistributionPowerFlow.html)

# EST13 · AC and high-voltage DC transmission

## Is there always a distance at which DC wins?

- Derive the conductor-loss contribution of distributed AC charging current.
- Estimate current-limited distance and reject electrically infeasible comparisons.
- Locate separate real-loss and annualized-cost crossovers for AC and DC.
- Explain how cable compensation and utilization alter the choice of transmission technology.

## Compare routes at the receiving meter

A distant renewable plant must deliver a contracted power at the receiving bus. If two alternatives inject equal power at the source but lose different amounts in transit, they deliver different services. Specify the delivered MW and calculate the additional real power needed to supply each route’s losses.

The AC system has three conductors at 230 kV line to line. The illustrative bipolar DC system has two current paths at 400 kV pole to pole. Each conductor is assigned the same resistance per kilometre for transparency. This does not imply that insulation, installation costs, right of way or contingency capability are identical.

![EST13 · AC and high-voltage DC transmission](EST13_equipment.svg)

The dielectric draws charging current along the route. Compensation changes residual current. Rectification and inversion have fixed costs and conversion losses at opposite ends. Match power at the receiver. Keep the energy-loss comparison separate from annualized cost.

## Where terminal penalties enter

An AC connection incurs terminal losses, including transformer losses. A DC route converts AC to DC at one end and converts back at the other. This imposes a relatively large terminal penalty even for a short route. At equal service the line terms can eventually compensate for this difference.

The coefficients here are instructional fractions of delivered power for the pair of terminals. Do not apply them twice. At a different loading, standby losses and the dependence of switching and conduction losses on current should be fitted separately. A yearly total based on a single full-load point suits a simple on-and-off schedule.

![EST13 · AC and high-voltage DC transmission](EST13_detail.svg)

The economic preference can reverse even when the same route still loses less energy.

## Why a cable can carry current without delivering real power

Capacitance between conductors and their surroundings requires periodic charging under alternating voltage. In a simple uncompensated section each upstream span carries the charging contributions of the cable downstream. Starting at a unity-power-factor receiving end, the quadrature current grows approximately linearly toward the source if voltage magnitude is nearly constant.

That charging current consumes part of the permissible conductor current and generates heat. At steady DC voltage a charged ideal capacitance has no continuing displacement current. Converter losses, leakage, insulation requirements and switching transients still matter. The DC conductor is not lossless.

![EST13 · AC and high-voltage DC transmission](EST13_study.svg)

Vary Route length with the remaining inputs fixed at A or B. Markers show the two specified cases. The B curve ends at 130 km. At 135 km and beyond the AC conductor exceeds 1,000 A. As distance increases, AC losses rise relative to DC losses. Only the subsea case develops a DC cost advantage in the plotted range.

## The location of compensation matters

A reactor at the source can reduce the reactive exchange seen by the supplying system. It does not remove all charging current already flowing through the line. Compensation at the remote terminal changes the current along the route. Intermediate compensation changes the shape again.

The model uses a residual slope to represent a specified idealized current profile. It cannot reproduce every compensator location by changing that slope. Draw the current triangle at each end and examine where current reaches its largest value before using any loss estimate.

![Where does the charging current flow?](EST13_principle.svg)

**Figure 4 · Where does the charging current flow?** In the 120 km example, charging current accumulates at 5 A/km toward the source. A shunt reactor on the supply bus can offset that reactive exchange upstream. The adjacent cable segment still carries the full charging component in this constant-voltage illustration.

## Economic and electrical crossovers answer different questions

A route can have higher energy losses yet lower annual expense when construction savings outweigh the loss penalty. Conversely a more efficient route may see too few operating hours to recover a large fixed terminal investment. Treat cost assumptions as scenario inputs and obtain comparable quotes for the same capacity and reliability.

First discard alternatives exceeding their current limits. Within the remaining interval, locate the distances where real losses match and where annual expenses match. Either equality may lie outside the study range. A crossover in a region where one design cannot operate is a mathematical observation only.

![A loss advantage is only one part of annual cost](EST13_decision.svg)

**Figure 5 · A loss advantage is only one part of annual cost.** Case B delivers 300 MW over 120 km. DC loses 0.267 MW more. At 5,000 hours and 80 CAD/MWh, that costs 0.107 million CAD per year. Annualizing a 14 million CAD capital saving at 8% more than offsets the penalty.

![Operating map · AC minus DC total loss](EST13_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Route length and vertically for Residual AC charging current slope. Apply both 1,000 A ratings before ranking corridors by losses or cost. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

An illustrative comparison at equal delivered MW, with independent route and charging parameters. Both conductor ratings are 1,000 A. Exclude overcurrent points even if calculated cost looks favourable. This constant-voltage loss screen omits AC wave effects, dielectric losses, stability, corrective equipment and part-load converter curves. Use detailed line and converter models for a project.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $L$ | Route length | km | length |
| $k$ | Residual AC charging current slope | A/km | charging |
| $P$ | Delivered real power | MW | power |
| $t$ | Annual full-load hours | h | hours |
| $c$ | Loss energy value | CAD/MWh | price |
| $s$ | AC minus DC route cost | MCAD/km | saving |
| $K$ | DC terminal pair premium | MCAD | premium |
| $I_p$ | AC active current | A | active |
| $I_c$ | Source-end charging current | A | reactive |
| $I_s$ | AC sending current | A | sending |
| $W_a$ | AC conductor loss | MW | acline |
| $I_d$ | DC pole current | A | direct |
| $W_d$ | DC conductor loss | MW | dcline |
| $F_a$ | Total AC losses | MW | acloss |
| $F_d$ | Total DC losses | MW | dcloss |
| $\Delta W$ | AC minus DC total loss | MW | delta |
| $B_e$ | Annual loss benefit of DC | MCAD/y | benefit |
| $\Delta K$ | AC minus DC capital | MCAD | capital |
| $B_d$ | Annualized DC advantage | MCAD/y | advantage |

Amperes squared times total conductor resistance is watts. Divide by one million to compare with terminal losses in MW.

$$
I_p=\frac{1000\cdot P}{\sqrt{3}\cdot 230}
$$

Use three-phase 230 kV and unity receiving power factor. Convert kA to A and neglect the small extra current for terminal losses.

$$
I_c=k\cdot L
$$

Residual charging current rises linearly with distance from the receiving end in the constant-voltage approximation.

$$
I_s=\sqrt{{I_p}^{2}+{I_c}^{2}}
$$

The charging and active components are in quadrature. Compare the magnitude with the illustrative 1,000 A rating.

$$
W_a=\frac{3\cdot 0.035\cdot L\cdot \left({I_p}^{2}+\frac{{I_c}^{2}}{3}\right)}{1000000}
$$

Integrating squared charging current along the route gives one third of its source-end square. Each phase has 0.035 ohm per km.

$$
I_d=\frac{1000\cdot P}{400}
$$

Use 400 kV pole to pole with two balanced conductors. Convert kA to A.

$$
W_d=\frac{2\cdot 0.035\cdot L\cdot {I_d}^{2}}{1000000}
$$

Sum both current paths. The resistance per conductor is 0.035 ohm per km. Divide watts by one million.

$$
F_a=W_a+0.004\cdot P
$$

The AC terminal pair consumes an assumed 0.4% of delivered MW at this operating point.

$$
F_d=W_d+0.018\cdot P
$$

Both DC converters together consume an assumed 1.8% of delivered MW.

$$
\Delta W=F_a-F_d
$$

A positive value means DC loses fewer MW for this service. Disqualify infeasible currents before ranking.

$$
B_e=\frac{\Delta W\cdot t\cdot c}{1000000}
$$

Assume full delivery when energized and zero losses otherwise. One MCAD is one million Canadian dollars.

$$
\Delta K=s\cdot L-K
$$

Route savings scale with distance while the terminal premium occurs once at the two ends combined.

$$
B_d=B_e+0.08\cdot \Delta K
$$

Apply a synthetic annual capital charge of 8% to the installed difference and add the loss benefit. Positive favours DC.

## Derivation

### Integrate source-to-load charging

Let $z$ be distance measured from the receiving end. With constant active current $I_p$ and residual charging slope $k$, the squared current is $I_p^2+k^2z^2$. Integrate $3r(I_p^2+k^2z^2)$ over length $L$. The result in watts is $3rL[I_p^2+(kL)^2/3]$. This is why using source current along every kilometre triples the charging contribution.

### Separate terminal and line losses

The bipolar DC line dissipates $2rLI_d^2$ watts. Subtract total DC loss from AC loss to obtain $\Delta W=-0.014P+10^{-6}rL(3I_p^2-2I_d^2+k^2L^2)$ in MW when $P$ is in MW. The first term penalizes DC at zero length. When $k$ is negligible, a positive crossing needs a positive linear coefficient.

### Price the difference consistently

Let $s$ be route savings per km and $K$ the extra terminal cost in millions of CAD. Annualized DC capital savings are $0.08(sL-K)$. The avoided loss purchase is $\Delta Wtc/10^6$ in the same annual units. Add them and solve for zero. At zero capital difference the cost and loss preferences agree for positive energy value.

## Go deeper

### Bracket the two crossover distances

With A’s parameters, total losses cross near 208.18 km but DC remains more expensive throughout the 20 to 400 km study range. With B’s residual charging and capital assumptions, annual cost crosses near 111.42 km and losses cross near 124.50 km. Bisect each function separately. A single interpolated price threshold cannot answer the electrical question.

### Enforce the current ceiling before quoting a distance

For nonzero charging slope and feasible active current, $L_{max}=\sqrt{I_{max}^2-I_p^2}/k$. Case B gives about 131.59 km. Beyond this length the original AC arrangement is disqualified. At zero slope, current is independent of length in this approximation, so dividing by the slope has no meaning. Voltage and stability still require checks.

### Change the compensation profile

If ideal terminal compensation shifts the charging profile to $k(z-L/2)$, the maximum residual magnitude becomes $kL/2$. The mean square becomes $k^2L^2/12$ instead of $k^2L^2/3$. The charging contribution to loss therefore falls to one quarter. This thought experiment excludes reactor losses, physical installation limits and overvoltage during switching.

## Overhead corridor

Compare a 100 km route with negligible residual charging and a modest per-kilometre DC cost saving.

- Route length  $L=100\,\text{km}$
- Residual AC charging current slope  $k=0.05\,\text{A/km}$
- Delivered real power  $P=300\,\text{MW}$
- Annual full-load hours  $t=5000\,\text{h}$
- Loss energy value  $c=80\,\text{CAD/MWh}$
- AC minus DC route cost  $s=0.15\,\text{MCAD/km}$
- DC terminal pair premium  $K=130\,\text{MCAD}$

### AC active current

Use three-phase 230 kV and unity receiving power factor. Convert kA to A and neglect the small extra current for terminal losses.

$$
I_p=\frac{1000\cdot P}{\sqrt{3}\cdot 230}
$$

$$
I_p\approx \frac{1000\times 300}{\sqrt{3}\times 230}
$$

$$
I_p\approx 753.06557\,\text{A}
$$

### Source-end charging current

Residual charging current rises linearly with distance from the receiving end in the constant-voltage approximation.

$$
I_c=k\cdot L
$$

$$
I_c\approx 0.05\times 100
$$

$$
I_c\approx 5\,\text{A}
$$

### AC sending current

The charging and active components are in quadrature. Compare the magnitude with the illustrative 1,000 A rating.

$$
I_s=\sqrt{{I_p}^{2}+{I_c}^{2}}
$$

$$
I_s\approx \sqrt{{753.06557}^{2}+{5}^{2}}
$$

$$
I_s\approx 753.08217\,\text{A}
$$

### AC conductor loss

Integrating squared charging current along the route gives one third of its source-end square. Each phase has 0.035 ohm per km.

$$
W_a=\frac{3\cdot 0.035\cdot L\cdot \left({I_p}^{2}+\frac{{I_c}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx \frac{3\times 0.035\times 100\times \left({753.06557}^{2}+\frac{{5}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx 5.9547189\,\text{MW}
$$

### DC pole current

Use 400 kV pole to pole with two balanced conductors. Convert kA to A.

$$
I_d=\frac{1000\cdot P}{400}
$$

$$
I_d\approx \frac{1000\times 300}{400}
$$

$$
I_d\approx 750\,\text{A}
$$

### DC conductor loss

Sum both current paths. The resistance per conductor is 0.035 ohm per km. Divide watts by one million.

$$
W_d=\frac{2\cdot 0.035\cdot L\cdot {I_d}^{2}}{1000000}
$$

$$
W_d\approx \frac{2\times 0.035\times 100\times {750}^{2}}{1000000}
$$

$$
W_d\approx 3.9375\,\text{MW}
$$

### Total AC losses

The AC terminal pair consumes an assumed 0.4% of delivered MW at this operating point.

$$
F_a=W_a+0.004\cdot P
$$

$$
F_a\approx 5.9547189+0.004\times 300
$$

$$
F_a\approx 7.1547189\,\text{MW}
$$

### Total DC losses

Both DC converters together consume an assumed 1.8% of delivered MW.

$$
F_d=W_d+0.018\cdot P
$$

$$
F_d\approx 3.9375+0.018\times 300
$$

$$
F_d\approx 9.3375\,\text{MW}
$$

### AC minus DC total loss

A positive value means DC loses fewer MW for this service. Disqualify infeasible currents before ranking.

$$
\Delta W=F_a-F_d
$$

$$
\Delta W\approx 7.1547189-9.3375
$$

$$
\Delta W\approx -2.1827811\,\text{MW}
$$

### Annual loss benefit of DC

Assume full delivery when energized and zero losses otherwise. One MCAD is one million Canadian dollars.

$$
B_e=\frac{\Delta W\cdot t\cdot c}{1000000}
$$

$$
B_e\approx \frac{(-2.1827811)\times 5000\times 80}{1000000}
$$

$$
B_e\approx -0.87311245\,\text{MCAD/y}
$$

### AC minus DC capital

Route savings scale with distance while the terminal premium occurs once at the two ends combined.

$$
\Delta K=s\cdot L-K
$$

$$
\Delta K\approx 0.15\times 100-130
$$

$$
\Delta K\approx -115\,\text{MCAD}
$$

### Annualized DC advantage

Apply a synthetic annual capital charge of 8% to the installed difference and add the loss benefit. Positive favours DC.

$$
B_d=B_e+0.08\cdot \Delta K
$$

$$
B_d\approx (-0.87311245)+0.08\times (-115)
$$

$$
B_d\approx -10.073112\,\text{MCAD/y}
$$

AC loses 7.15 MW and DC loses 9.34 MW. The DC annual advantage is negative by about 10.07 million CAD per year. On these assumptions the overhead corridor favours AC.

## Subsea corridor

Compare a 120 km route with 5 A per km residual AC charging and a larger DC route saving. Hold delivered power and duty hours fixed.

- Route length  $L=120\,\text{km}$
- Residual AC charging current slope  $k=5\,\text{A/km}$
- Delivered real power  $P=300\,\text{MW}$
- Annual full-load hours  $t=5000\,\text{h}$
- Loss energy value  $c=80\,\text{CAD/MWh}$
- AC minus DC route cost  $s=1.2\,\text{MCAD/km}$
- DC terminal pair premium  $K=130\,\text{MCAD}$

### AC active current

Use three-phase 230 kV and unity receiving power factor. Convert kA to A and neglect the small extra current for terminal losses.

$$
I_p=\frac{1000\cdot P}{\sqrt{3}\cdot 230}
$$

$$
I_p\approx \frac{1000\times 300}{\sqrt{3}\times 230}
$$

$$
I_p\approx 753.06557\,\text{A}
$$

### Source-end charging current

Residual charging current rises linearly with distance from the receiving end in the constant-voltage approximation.

$$
I_c=k\cdot L
$$

$$
I_c\approx 5\times 120
$$

$$
I_c\approx 600\,\text{A}
$$

### AC sending current

The charging and active components are in quadrature. Compare the magnitude with the illustrative 1,000 A rating.

$$
I_s=\sqrt{{I_p}^{2}+{I_c}^{2}}
$$

$$
I_s\approx \sqrt{{753.06557}^{2}+{600}^{2}}
$$

$$
I_s\approx 962.86435\,\text{A}
$$

### AC conductor loss

Integrating squared charging current along the route gives one third of its source-end square. Each phase has 0.035 ohm per km.

$$
W_a=\frac{3\cdot 0.035\cdot L\cdot \left({I_p}^{2}+\frac{{I_c}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx \frac{3\times 0.035\times 120\times \left({753.06557}^{2}+\frac{{600}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx 8.6575577\,\text{MW}
$$

### DC pole current

Use 400 kV pole to pole with two balanced conductors. Convert kA to A.

$$
I_d=\frac{1000\cdot P}{400}
$$

$$
I_d\approx \frac{1000\times 300}{400}
$$

$$
I_d\approx 750\,\text{A}
$$

### DC conductor loss

Sum both current paths. The resistance per conductor is 0.035 ohm per km. Divide watts by one million.

$$
W_d=\frac{2\cdot 0.035\cdot L\cdot {I_d}^{2}}{1000000}
$$

$$
W_d\approx \frac{2\times 0.035\times 120\times {750}^{2}}{1000000}
$$

$$
W_d\approx 4.725\,\text{MW}
$$

### Total AC losses

The AC terminal pair consumes an assumed 0.4% of delivered MW at this operating point.

$$
F_a=W_a+0.004\cdot P
$$

$$
F_a\approx 8.6575577+0.004\times 300
$$

$$
F_a\approx 9.8575577\,\text{MW}
$$

### Total DC losses

Both DC converters together consume an assumed 1.8% of delivered MW.

$$
F_d=W_d+0.018\cdot P
$$

$$
F_d\approx 4.725+0.018\times 300
$$

$$
F_d\approx 10.125\,\text{MW}
$$

### AC minus DC total loss

A positive value means DC loses fewer MW for this service. Disqualify infeasible currents before ranking.

$$
\Delta W=F_a-F_d
$$

$$
\Delta W\approx 9.8575577-10.125
$$

$$
\Delta W\approx -0.26744234\,\text{MW}
$$

### Annual loss benefit of DC

Assume full delivery when energized and zero losses otherwise. One MCAD is one million Canadian dollars.

$$
B_e=\frac{\Delta W\cdot t\cdot c}{1000000}
$$

$$
B_e\approx \frac{(-0.26744234)\times 5000\times 80}{1000000}
$$

$$
B_e\approx -0.10697694\,\text{MCAD/y}
$$

### AC minus DC capital

Route savings scale with distance while the terminal premium occurs once at the two ends combined.

$$
\Delta K=s\cdot L-K
$$

$$
\Delta K\approx 1.2\times 120-130
$$

$$
\Delta K\approx 14\,\text{MCAD}
$$

### Annualized DC advantage

Apply a synthetic annual capital charge of 8% to the installed difference and add the loss benefit. Positive favours DC.

$$
B_d=B_e+0.08\cdot \Delta K
$$

$$
B_d\approx (-0.10697694)+0.08\times 14
$$

$$
B_d\approx 1.0130231\,\text{MCAD/y}
$$

AC still loses 0.267 MW less, yet DC saves about 1.013 million CAD per year after capital charges. Its assumed 14 million CAD installed advantage dominates the loss penalty. Both line currents pass the screen.

## Lab

Separate converter-station losses and cost from line terms. Compare overhead and subsea cases at equal delivered power. Include AC cable charging and annual utilization.

Apply both 1,000 A ratings before ranking corridors by losses or cost.

Separate loss and cost crossover estimates, with sensitivities to utilization and terminal cost.

## Plant Reality

### A lightly loaded AC cable still carries current

A long submarine link shows substantial current during a period of low delivered MW. The cable insulation separates conductors at different potentials and behaves as distributed capacitance. Each AC cycle moves charge even when the customer takes little real power. The resulting current occupies thermal capacity.

### Physical mechanism

Active and capacitive currents are approximately in quadrature in this screening case. Add their squares when estimating RMS current. Charging accumulates along the cable, so a source-end measurement cannot be applied unchanged to every kilometre when calculating losses.

### Screen a 120 km route at 230 kV

#### 1. Estimate residual charging from the stated slope

$$I_c=i_c L$$

$$5(120)$$

$$I_c=600\ \mathrm A$$

#### 2. Combine with 753.07 A carrying 300 MW

$$I_s=\sqrt{I_P^2+I_c^2}$$

$$\sqrt{753.07^2+600^2}$$

$$I_s=962.9\ \mathrm A$$

#### 3. Find active-current capacity at a hypothetical 1,000 A limit

$$I_{P,\max}=\sqrt{I_{\max}^2-I_c^2}$$

$$\sqrt{1000^2-600^2}$$

$$I_{P,\max}=800\ \mathrm A$$

### What to measure

Compare synchronized active and reactive power at both ends with reactor breaker status. A source-side reactor can reduce reactive exchange at the grid meter while charging current still flows in the cable. Establish exactly where each current transformer sits relative to the reactor.

### Operating decision

The active margin is about 47 A at this operating point. Require a distributed cable study over light and heavy load, terminal voltages and compensation states. For the DC alternative include converter losses at both terminals and the annual utilization profile before making a cost recommendation.

## Check your reasoning

### Does adding current magnitudes give the source current?

A 120 km cable has a residual slope of 5 A per km and 753.07 A active current.

The residual is 600 A. The vector magnitude is the square root of 753.07² + 600², about 962.87 A. Arithmetic addition gives 1,353.07 A and wrongly rejects the route under the 1,000 A screen.

### How much does this overstate charging loss?

A planner applies 600 A charging current along all 120 km of the three-phase route.

Each phase has 4.2 Ω resistance. A uniform estimate gives 3 × 4.2 × 600² = 4.536 MW. The linear profile gives 1.512 MW. The 3.024 MW difference exceeds the loss difference between technologies, so the choice could reverse.

### What annual result follows at 5,000 hours and 80 CAD per MWh?

The DC route in case B loses 0.26744 MW more but saves 14 million CAD installed.

Extra energy costs about 0.26744 × 5,000 × 80 = 106,976 CAD per year. Annual capital savings are 1,120,000 CAD. Net DC advantage is about 1.013 million CAD per year before omitted costs.

### Does annual cost justify this DC terminal premium?

Start from case A. Set Route length = 160 km, Residual AC charging current slope = 0.4 A/km. Apply both 1,000 A ratings before ranking corridors by losses or cost.

### AC active current

Use three-phase 230 kV and unity receiving power factor. Convert kA to A and neglect the small extra current for terminal losses.

$$
I_p=\frac{1000\cdot P}{\sqrt{3}\cdot 230}
$$

$$
I_p\approx \frac{1000\times 300}{\sqrt{3}\times 230}
$$

$$
I_p\approx 753.06557\,\text{A}
$$

### Source-end charging current

Residual charging current rises linearly with distance from the receiving end in the constant-voltage approximation.

$$
I_c=k\cdot L
$$

$$
I_c\approx 0.4\times 160
$$

$$
I_c\approx 64\,\text{A}
$$

### AC sending current

The charging and active components are in quadrature. Compare the magnitude with the illustrative 1,000 A rating.

$$
I_s=\sqrt{{I_p}^{2}+{I_c}^{2}}
$$

$$
I_s\approx \sqrt{{753.06557}^{2}+{64}^{2}}
$$

$$
I_s\approx 755.78023\,\text{A}
$$

### AC conductor loss

Integrating squared charging current along the route gives one third of its source-end square. Each phase has 0.035 ohm per km.

$$
W_a=\frac{3\cdot 0.035\cdot L\cdot \left({I_p}^{2}+\frac{{I_c}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx \frac{3\times 0.035\times 160\times \left({753.06557}^{2}+\frac{{64}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx 9.5503478\,\text{MW}
$$

### DC pole current

Use 400 kV pole to pole with two balanced conductors. Convert kA to A.

$$
I_d=\frac{1000\cdot P}{400}
$$

$$
I_d\approx \frac{1000\times 300}{400}
$$

$$
I_d\approx 750\,\text{A}
$$

### DC conductor loss

Sum both current paths. The resistance per conductor is 0.035 ohm per km. Divide watts by one million.

$$
W_d=\frac{2\cdot 0.035\cdot L\cdot {I_d}^{2}}{1000000}
$$

$$
W_d\approx \frac{2\times 0.035\times 160\times {750}^{2}}{1000000}
$$

$$
W_d\approx 6.3\,\text{MW}
$$

### Total AC losses

The AC terminal pair consumes an assumed 0.4% of delivered MW at this operating point.

$$
F_a=W_a+0.004\cdot P
$$

$$
F_a\approx 9.5503478+0.004\times 300
$$

$$
F_a\approx 10.750348\,\text{MW}
$$

### Total DC losses

Both DC converters together consume an assumed 1.8% of delivered MW.

$$
F_d=W_d+0.018\cdot P
$$

$$
F_d\approx 6.3+0.018\times 300
$$

$$
F_d\approx 11.7\,\text{MW}
$$

### AC minus DC total loss

A positive value means DC loses fewer MW for this service. Disqualify infeasible currents before ranking.

$$
\Delta W=F_a-F_d
$$

$$
\Delta W\approx 10.750348-11.7
$$

$$
\Delta W\approx -0.94965219\,\text{MW}
$$

### Annual loss benefit of DC

Assume full delivery when energized and zero losses otherwise. One MCAD is one million Canadian dollars.

$$
B_e=\frac{\Delta W\cdot t\cdot c}{1000000}
$$

$$
B_e\approx \frac{(-0.94965219)\times 5000\times 80}{1000000}
$$

$$
B_e\approx -0.37986088\,\text{MCAD/y}
$$

### AC minus DC capital

Route savings scale with distance while the terminal premium occurs once at the two ends combined.

$$
\Delta K=s\cdot L-K
$$

$$
\Delta K\approx 0.15\times 160-130
$$

$$
\Delta K\approx -106\,\text{MCAD}
$$

### Annualized DC advantage

Apply a synthetic annual capital charge of 8% to the installed difference and add the loss benefit. Positive favours DC.

$$
B_d=B_e+0.08\cdot \Delta K
$$

$$
B_d\approx (-0.37986088)+0.08\times (-106)
$$

$$
B_d\approx -8.8598609\,\text{MCAD/y}
$$

AC sending current = 755.78 A. DC pole current = 750 A. Annualized DC advantage = -8.85986 MCAD/y. The selected test passes. Both current limits pass. The negative annual DC advantage means AC costs less on the stated basis.

### Can the lower-cost route be selected without a current check?

Start from case B. Set Route length = 140 km, Residual AC charging current slope = 5.5 A/km. Apply both 1,000 A ratings before ranking corridors by losses or cost.

### AC active current

Use three-phase 230 kV and unity receiving power factor. Convert kA to A and neglect the small extra current for terminal losses.

$$
I_p=\frac{1000\cdot P}{\sqrt{3}\cdot 230}
$$

$$
I_p\approx \frac{1000\times 300}{\sqrt{3}\times 230}
$$

$$
I_p\approx 753.06557\,\text{A}
$$

### Source-end charging current

Residual charging current rises linearly with distance from the receiving end in the constant-voltage approximation.

$$
I_c=k\cdot L
$$

$$
I_c\approx 5.5\times 140
$$

$$
I_c\approx 770\,\text{A}
$$

### AC sending current

The charging and active components are in quadrature. Compare the magnitude with the illustrative 1,000 A rating.

$$
I_s=\sqrt{{I_p}^{2}+{I_c}^{2}}
$$

$$
I_s\approx \sqrt{{753.06557}^{2}+{770}^{2}}
$$

$$
I_s\approx 1077.0366\,\text{A}
$$

### AC conductor loss

Integrating squared charging current along the route gives one third of its source-end square. Each phase has 0.035 ohm per km.

$$
W_a=\frac{3\cdot 0.035\cdot L\cdot \left({I_p}^{2}+\frac{{I_c}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx \frac{3\times 0.035\times 140\times \left({753.06557}^{2}+\frac{{770}^{2}}{3}\right)}{1000000}
$$

$$
W_a\approx 11.241694\,\text{MW}
$$

### DC pole current

Use 400 kV pole to pole with two balanced conductors. Convert kA to A.

$$
I_d=\frac{1000\cdot P}{400}
$$

$$
I_d\approx \frac{1000\times 300}{400}
$$

$$
I_d\approx 750\,\text{A}
$$

### DC conductor loss

Sum both current paths. The resistance per conductor is 0.035 ohm per km. Divide watts by one million.

$$
W_d=\frac{2\cdot 0.035\cdot L\cdot {I_d}^{2}}{1000000}
$$

$$
W_d\approx \frac{2\times 0.035\times 140\times {750}^{2}}{1000000}
$$

$$
W_d\approx 5.5125\,\text{MW}
$$

### Total AC losses

The AC terminal pair consumes an assumed 0.4% of delivered MW at this operating point.

$$
F_a=W_a+0.004\cdot P
$$

$$
F_a\approx 11.241694+0.004\times 300
$$

$$
F_a\approx 12.441694\,\text{MW}
$$

### Total DC losses

Both DC converters together consume an assumed 1.8% of delivered MW.

$$
F_d=W_d+0.018\cdot P
$$

$$
F_d\approx 5.5125+0.018\times 300
$$

$$
F_d\approx 10.9125\,\text{MW}
$$

### AC minus DC total loss

A positive value means DC loses fewer MW for this service. Disqualify infeasible currents before ranking.

$$
\Delta W=F_a-F_d
$$

$$
\Delta W\approx 12.441694-10.9125
$$

$$
\Delta W\approx 1.5291939\,\text{MW}
$$

### Annual loss benefit of DC

Assume full delivery when energized and zero losses otherwise. One MCAD is one million Canadian dollars.

$$
B_e=\frac{\Delta W\cdot t\cdot c}{1000000}
$$

$$
B_e\approx \frac{1.5291939\times 5000\times 80}{1000000}
$$

$$
B_e\approx 0.61167757\,\text{MCAD/y}
$$

### AC minus DC capital

Route savings scale with distance while the terminal premium occurs once at the two ends combined.

$$
\Delta K=s\cdot L-K
$$

$$
\Delta K\approx 1.2\times 140-130
$$

$$
\Delta K\approx 38\,\text{MCAD}
$$

### Annualized DC advantage

Apply a synthetic annual capital charge of 8% to the installed difference and add the loss benefit. Positive favours DC.

$$
B_d=B_e+0.08\cdot \Delta K
$$

$$
B_d\approx 0.61167757+0.08\times 38
$$

$$
B_d\approx 3.6516776\,\text{MCAD/y}
$$

AC sending current = 1077.04 A. DC pole current = 750 A. Annualized DC advantage = 3.65168 MCAD/y. The selected test fails. AC exceeds its rating. Reconfigure or resize that alternative and reprice it before relying on the apparent DC saving.

**Pitfall** · Treating pole-to-ground voltage as pole-to-pole voltage

Use the full potential difference between balanced poles. Halving voltage at fixed power doubles current and quadruples resistive loss.

**Pitfall** · Applying a published crossover to every route

Recompute the two loss and cost balances using a feasible electrical configuration, local route prices and the proposed duty cycle.

## Practice 1

1.1 · Use case A with Route length set to 20 km. Keep the other inputs fixed. Find AC minus DC total loss (MW).

1.2 · Use case A with Route length set to 120 km. Keep the other inputs fixed. Find AC minus DC total loss (MW).

1.3 · Use case A with Route length set to 215 km. Keep the other inputs fixed. Find AC minus DC total loss (MW).

1.4 · Use case A with Route length set to 305 km. Keep the other inputs fixed. Find AC minus DC total loss (MW).

1.5 · Use case A with Route length set to 400 km. Keep the other inputs fixed. Find AC minus DC total loss (MW).

## Practice 2

2.1 · Use case B with Residual AC charging current slope set to 0 A/km. Keep the other inputs fixed. Find AC sending current (A).

2.2 · Use case B with Residual AC charging current slope set to 1.5 A/km. Keep the other inputs fixed. Find AC sending current (A).

2.3 · Use case B with Residual AC charging current slope set to 3 A/km. Keep the other inputs fixed. Find AC sending current (A).

2.4 · Use case B with Residual AC charging current slope set to 4.45 A/km. Keep the other inputs fixed. Find AC sending current (A).

2.5 · Use case B with Residual AC charging current slope set to 6 A/km. Keep the other inputs fixed. Find AC sending current (A).

## Knowledge check

1. How does the charging part of AC conductor loss scale with distance for a fixed nonzero slope?

- A. With the square root of length
- B. With the cube of route length
- C. It varies inversely with length
- D. It stays constant

2. What does a negative AC minus DC total loss indicate at equal delivered power?

- A. AC exceeds its current rating
- B. DC has lower capital cost
- C. The two technologies have equal annual cost
- D. AC needs less input power for losses

3. Which assumption justifies multiplying full-load loss by full-load hours here?

- A. The route is off otherwise
- B. Charging current is always zero
- C. Capital recovery varies with hourly power
- D. Loss is independent of loading at all times

4. What must be verified before adopting an annualized cost crossover?

- A. Both alternatives have identical terminal technology
- B. The line carries no real current
- C. Both routes can meet electrical constraints there
- D. Both alternatives have the same purchase price

5. Given AC active current = 677.75901166 A, Source-end charging current = 2117 A, find AC sending current.

- A. 1283.361 A
- B. 2117 A
- C. 2222.846 A
- D. 677.7597 A

6. Given AC conductor loss = 21.057307118 MW, Delivered real power = 235 MW, find Total AC losses.

- A. 20.11731 MW
- B. 21.99731 MW
- C. 1.94 MW
- D. 21.05732 MW

7. Given AC minus DC total loss = 17.240741247 MW, Annual full-load hours = 1500 h, Loss energy value = 110 CAD/MWh, find Annual loss benefit of DC.

- A. 1.642401 MCAD/y
- B. 0.165 MCAD/y
- C. 4.927204 MCAD/y
- D. 2.844722 MCAD/y

8. Given Annual loss benefit of DC = -0.33997336078 MCAD/y, AC minus DC capital = -92.5 MCAD, find Annualized DC advantage.

- A. -7.739973 MCAD/y
- B. -0.3408382 MCAD/y
- C. 7.060027 MCAD/y
- D. -6.4 MCAD/y

## Research extension

Compare a distributed AC cable model with the residual-slope approximation over a range of lengths and compensation placements. Keep delivered real power constant. Report terminal reactive demand, peak section current, annual losses and the first distance at which the simplified model changes the investment ranking. State whether that distance remains electrically feasible.

## References

- [U.S. EIA · HVDC transmission assessment](https://www.eia.gov/analysis/studies/electricity/hvdctransmission/pdf/transmission.pdf)
- [U.S. DOE · Advanced transmission technologies](https://www.energy.gov/sites/default/files/2021/01/f82/AdvancedTransmissionTechnologiesReport508.pdf)

# EST14 · Distribution and distributed generation

## Why can adding local generation create a voltage problem?

- Predict real power direction and the competing voltage effects of generation and reactive absorption.
- Calculate exact balanced connection voltage and compare it with a linear estimate.
- Distinguish voltage-only hosting from the first limit across voltage, feeder current and inverter rating.
- Validate a proposed operating point by independently iterating the complex AC equations.

## A generator changes the current seen upstream

Consider a source, a passive intermediate bus and a plant bus. At the plant, a user absorbs power and an inverter injects real power. Voltage depends on the difference seen through the connecting impedance. If generation and use coincide locally, the real current contribution through the feeder shrinks. If generation exceeds use, real power flows back toward the source after supplying line losses.

Mark the generator meter, local load meter and branch meter separately. At 4 MW generation and 1 MW local demand the inverter carries the full generation while the connection exports 3 MW before feeder losses. Each piece of equipment sees its own duty.

![EST14 · Distribution and distributed generation](EST14_equipment.svg)

The upstream tap fixes the sending voltage for this snapshot. Higher taps leave less rise margin. The midpoint has no net injection. Current direction depends on generation minus local demand. An inverter exports surplus power. Absorbing reactive power can reduce the voltage rise.

## Why an exporting bus can rise in voltage

For a resistive path, the end supplying real power generally needs a higher voltage magnitude to drive the current. Use positive downstream demand as the sign convention. During export the resistance term in the longitudinal voltage difference becomes negative, while an inductive demand still contributes positively.

The voltage rise depends on both resistance and reactance. Reactive absorption can offset part of the export-induced rise. The angle difference also matters. A negative longitudinal product alone cannot give the exact rise because the perpendicular component contributes to the magnitude of the source voltage.

![EST14 · Distribution and distributed generation](EST14_detail.svg)

A pass near the source does not establish hosting capacity at the remote bus.

## Distance is an electrical property

Move the combined generator and user to a more distant connection while keeping their powers identical. Extra conductor length increases both resistance and reactance. The same export can now produce a larger terminal voltage excursion even when the branch current is lower. Measuring current alone does not identify the most stressed voltage location.

In this experiment the intermediate bus has no shunt demand or generation and any unused tail beyond the connection is open with line charging omitted. The series section therefore carries identical current throughout. Moving only the generator while leaving a large load elsewhere is a different network problem and needs separate branch balances.

![EST14 · Distribution and distributed generation](EST14_study.svg)

Vary Distance to connection with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. Longer connections raise the remote voltage and reduce the linear estimate of generation capacity. The 3 km case stays below 1.05 pu and the 10 km case exceeds it.

## The inverter has one capacity circle

Reactive absorption draws on the same current capability as real injection. Under the illustrative fixed apparent-power limit, a converter delivering its rated real output has no remaining reactive headroom. Curtailed real output can free capacity for voltage support. The actual inverter capability may also depend on terminal voltage, DC voltage and temperature.

Absorbing vars can relieve a voltage constraint while increasing conductor heating. A successful voltage-control test must therefore record current and converter utilization at the same time. Compare the operating point before and after compensation at equal delivered service, including any curtailment.

![How much reactive capability remains?](EST14_principle.svg)

**Figure 4 · How much reactive capability remains?** These two operating points share a 5 MVA inverter. At 4 MW, up to 3 MVAr can be absorbed within the rating. Raising real injection to 4.8 MW leaves only 1.4 MVAr. This triangle checks the converter before the feeder voltage is solved.

## Hosting capacity belongs to a scenario

A voltage-only calculation gives an upper bound within its own approximation. The first actual failure as generation rises may instead be inverter rating, feeder current, a voltage excursion elsewhere or another system requirement. Start from a feasible baseline. If the feeder already violates a lower voltage bound at zero generation, report that condition separately.

For a planning study, replay coincident demand and generation with tap settings and controller actions. Low demand and high generation can create the critical export case. A no-generation interval can establish the critical import case. Record the time and location of each violation before choosing a remedy.

Loss of the utility supply is a separate safety question. If the utility opens the feeder and the generator keeps running, the generator can energize a line that workers believe is dead. Interconnection protection must detect this condition and disconnect the generator. The utility must approve this protection before the generator is connected. Passing the voltage, current and inverter-rating tests does not replace it.

![Moving the same export changes its voltage](EST14_decision.svg)

**Figure 5 · Moving the same export changes its voltage.** With 4 MW generation and 1 MW local demand, the line exports 3 MW. Moving the combined load and generator farther from the source increases voltage rise. Both cases satisfy the inverter and line-current ratings, but the longer route exceeds 1.05 per unit.

![Operating map · Connection voltage](EST14_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Distance to connection and vertically for Generator output. Apply the 0.95–1.05 pu band, 180 A line limit and 5 MVA inverter rating together. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Balanced radial feeder with a passive midpoint, a co-located generator and load at the connection, and an unloaded tail if connected upstream. This layout isolates electrical distance. Teaching screens are 0.95 to 1.05 pu, 180 A and 5 MVA. The reported linear capacity tests upper voltage alone. Sweep generation on the exact branch and test every limit before claiming hosting capacity.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $L$ | Distance to connection | km | length |
| $G$ | Generator output | MW | gen |
| $D$ | Coincident local load | MW | demand |
| $Q_a$ | Inverter reactive absorption | Mvar | absorb |
| $v_s$ | Source voltage | pu | tap |
| $r$ | Phase resistance per km | Ω/km | res |
| $x$ | Phase reactance per km | Ω/km | react |
| $P$ | Net downstream load | MW | net |
| $Q$ | Total reactive demand | Mvar | vars |
| $V_s$ | Source line voltage | kV | sending |
| $A$ | Longitudinal product | kV² | along |
| $B$ | Quadrature product | kV² | cross |
| $v_l$ | Linear bus voltage | pu | simple |
| $\Delta$ | Power-flow discriminant | kV⁴ | disc |
| $v_b$ | Connection voltage | pu | bus |
| $I$ | Feeder current | A | current |
| $G_l$ | Linear voltage hosting estimate | MW | linearcap |
| $S_g$ | Required inverter rating | MVA | inverter |
| $M_v$ | Upper voltage margin | % | excess |

Normalize the line voltage by the 13.8 kV base to report per unit. Always convert back to kV before evaluating amperes from MVA.

$$
P=D-G
$$

Net load is positive for import. Use negative real load when local generation exceeds demand.

$$
Q=0.2+Q_a
$$

The coincident load draws a fixed 0.20 Mvar. Positive inverter absorption increases this demand.

$$
V_s=13.8\cdot v_s
$$

Multiply the source setting in per unit by the 13.8 kV line-to-line base.

$$
A=L\cdot \left(r\cdot P+x\cdot Q\right)
$$

Net export makes the resistive contribution negative. Positive reactive demand counters the rise.

$$
B=L\cdot \left(x\cdot P-r\cdot Q\right)
$$

The quadrature term enters the exact voltage magnitude through its square.

$$
v_l=\frac{V_s-\frac{A}{V_s}}{13.8}
$$

Estimate the voltage using source-based current. Normalize by 13.8 kV.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

Solving the series-branch AC equation requires a nonnegative discriminant. The defined input range meets this condition.

$$
v_b=\frac{\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}}{13.8}
$$

Choose the high-voltage branch connected continuously to no load. The intermediate passive node can be reconstructed by complex interpolation.

$$
I=\frac{1000\cdot \sqrt{{P}^{2}+{Q}^{2}}}{\sqrt{3}\cdot 13.8\cdot v_b}
$$

Use the magnitude of net apparent demand at the actual connection voltage. Current still heats the feeder during export.

$$
G_l=D+\frac{\frac{V_s\cdot \left(1.05\cdot 13.8-V_s\right)}{L}+x\cdot Q}{r}
$$

Solve the first-order voltage formula at 1.05 per unit. Do not extrapolate beyond inverter capability or feeder limits.

$$
S_g=\sqrt{{G}^{2}+{Q_a}^{2}}
$$

Reactive absorption consumes inverter headroom even when it reduces bus voltage.

$$
M_v=100\cdot \left(1.05-v_b\right)
$$

Express remaining margin as percent of base voltage. A negative value fails the upper screen.

## Derivation

### Build the signed network injection

Let $P=D-G$ and $Q=0.20+Q_a$ in MW and Mvar. For impedance $R+jX$, current has the conjugate sign on reactive power. Multiplication gives $(R+jX)(P-jQ)=A+jB$. The products are $A=RP+XQ$ and $B=XP-RQ$. Export reverses the real term without reversing a local inductive load.

### Isolate a voltage-only threshold

Use $V_b\approx V_s-[R(D-G)+XQ]/V_s$. Set $V_b$ equal to $V_{max}$ and solve for $G$. This gives $G_l=D+[V_s(V_{max}-V_s)+XQ]/R$. Substitute the route length times each impedance per km. The result requires positive resistance and a fixed reactive setting. Near zero resistance the approximation loses its usefulness for this inversion.

### Validate the high-voltage solution

Let $u$ be squared connection voltage in kV squared. The exact balanced equation is $u^2+(2A-V_s^2)u+A^2+B^2=0$. Select the larger root and convert its square root to per unit. Check both voltage limits, $I=\sqrt{P^2+Q^2}/(\sqrt3 V_b)$ in kA for kV and MVA, and $S_g=\sqrt{G^2+Q_a^2}$ in MVA.

## Go deeper

### Run an independent three-bus sweep

Set the source line-scaled complex voltage to its real magnitude. Initialize the plant phasor at the source. At each iteration calculate $J=(P-jQ)/V_b^*$, then $V_m=V_s-ZJ/2$ and $V_b^{new}=V_m-ZJ/2$, where $Z$ is the total series impedance and $J$ equals line current times the square root of three. Stop when the phasor change is below one microvolt or flag nonconvergence. In B the converged plant magnitude should be about 1.05799 pu.

### Find the first active constraint

At 10 km and zero inverter absorption, the linear upper-voltage estimate is 3.36965 MW. Bracket the exact 1.05 pu crossing between 3.5 and 3.6 MW. Bisection gives approximately 3.50445 MW and both current and inverter rating still pass. At 3 km even 5 MW gives only about 1.0303 pu and 162.63 A. Here the assumed converter rating binds first.

### Test voltage support against current headroom

At B’s 4 MW output, the required absorption for 1.05 pu is about 0.524 Mvar. Select 0.60 Mvar as a trial. The connection then reaches 1.04882 pu and current rises from 118.90 to 123.85 A. Required inverter capacity rises from 4 to 4.045 MVA. Count the extra loss and the small remaining voltage margin before recommending this setting.

## Near connection

A generator and a coincident user share a bus 3 km from the source. Supply 4 MW to a local 1 MW load and export the balance.

- Distance to connection  $L=3\,\text{km}$
- Generator output  $G=4\,\text{MW}$
- Coincident local load  $D=1\,\text{MW}$
- Inverter reactive absorption  $Q_a=0\,\text{Mvar}$
- Source voltage  $v_s=1.01\,\text{pu}$
- Phase resistance per km  $r=0.35\,\text{Ω/km}$
- Phase reactance per km  $x=0.3\,\text{Ω/km}$

### Net downstream load

Net load is positive for import. Use negative real load when local generation exceeds demand.

$$
P=D-G
$$

$$
P\approx 1-4
$$

$$
P\approx -3\,\text{MW}
$$

### Total reactive demand

The coincident load draws a fixed 0.20 Mvar. Positive inverter absorption increases this demand.

$$
Q=0.2+Q_a
$$

$$
Q\approx 0.2+0
$$

$$
Q\approx 0.2\,\text{Mvar}
$$

### Source line voltage

Multiply the source setting in per unit by the 13.8 kV line-to-line base.

$$
V_s=13.8\cdot v_s
$$

$$
V_s\approx 13.8\times 1.01
$$

$$
V_s\approx 13.938\,\text{kV}
$$

### Longitudinal product

Net export makes the resistive contribution negative. Positive reactive demand counters the rise.

$$
A=L\cdot \left(r\cdot P+x\cdot Q\right)
$$

$$
A\approx 3\times \left(0.35\times (-3)+0.3\times 0.2\right)
$$

$$
A\approx -2.97\,\text{kV²}
$$

### Quadrature product

The quadrature term enters the exact voltage magnitude through its square.

$$
B=L\cdot \left(x\cdot P-r\cdot Q\right)
$$

$$
B\approx 3\times \left(0.3\times (-3)-0.35\times 0.2\right)
$$

$$
B\approx -2.91\,\text{kV²}
$$

### Linear bus voltage

Estimate the voltage using source-based current. Normalize by 13.8 kV.

$$
v_l=\frac{V_s-\frac{A}{V_s}}{13.8}
$$

$$
v_l\approx \frac{13.938-\frac{(-2.97)}{13.938}}{13.8}
$$

$$
v_l\approx 1.0254411\,\text{pu}
$$

### Power-flow discriminant

Solving the series-branch AC equation requires a nonnegative discriminant. The defined input range meets this condition.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.938}^{4}-4\times {13.938}^{2}\times (-2.97)-4\times {(-2.91)}^{2}
$$

$$
\Delta\approx 40014.025\,\text{kV⁴}
$$

### Connection voltage

Choose the high-voltage branch connected continuously to no load. The intermediate passive node can be reconstructed by complex interpolation.

$$
v_b=\frac{\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}}{13.8}
$$

$$
v_b\approx \frac{\sqrt{\frac{{13.938}^{2}-2\times (-2.97)+\sqrt{40014.025}}{2}}}{13.8}
$$

$$
v_b\approx 1.0251035\,\text{pu}
$$

### Feeder current

Use the magnitude of net apparent demand at the actual connection voltage. Current still heats the feeder during export.

$$
I=\frac{1000\cdot \sqrt{{P}^{2}+{Q}^{2}}}{\sqrt{3}\cdot 13.8\cdot v_b}
$$

$$
I\approx \frac{1000\times \sqrt{{(-3)}^{2}+{0.2}^{2}}}{\sqrt{3}\times 13.8\times 1.0251035}
$$

$$
I\approx 122.7091\,\text{A}
$$

### Linear voltage hosting estimate

Solve the first-order voltage formula at 1.05 per unit. Do not extrapolate beyond inverter capability or feeder limits.

$$
G_l=D+\frac{\frac{V_s\cdot \left(1.05\cdot 13.8-V_s\right)}{L}+x\cdot Q}{r}
$$

$$
G_l\approx 1+\frac{\frac{13.938\times \left(1.05\times 13.8-13.938\right)}{3}+0.3\times 0.2}{0.35}
$$

$$
G_l\approx 8.4988343\,\text{MW}
$$

### Required inverter rating

Reactive absorption consumes inverter headroom even when it reduces bus voltage.

$$
S_g=\sqrt{{G}^{2}+{Q_a}^{2}}
$$

$$
S_g\approx \sqrt{{4}^{2}+{0}^{2}}
$$

$$
S_g\approx 4\,\text{MVA}
$$

### Upper voltage margin

Express remaining margin as percent of base voltage. A negative value fails the upper screen.

$$
M_v=100\cdot \left(1.05-v_b\right)
$$

$$
M_v\approx 100\times \left(1.05-1.0251035\right)
$$

$$
M_v\approx 2.4896454\,\text{\%}
$$

Connection voltage is 1.0251 pu and current is 122.71 A. The 8.50 MW linear voltage estimate lies beyond the assumed 5 MVA inverter. Check converter capacity before quoting a hosting limit.

## Remote connection

Move the same local generator and user to a connection 10 km from the source. Keep reactive absorption at zero.

- Distance to connection  $L=10\,\text{km}$
- Generator output  $G=4\,\text{MW}$
- Coincident local load  $D=1\,\text{MW}$
- Inverter reactive absorption  $Q_a=0\,\text{Mvar}$
- Source voltage  $v_s=1.01\,\text{pu}$
- Phase resistance per km  $r=0.35\,\text{Ω/km}$
- Phase reactance per km  $x=0.3\,\text{Ω/km}$

### Net downstream load

Net load is positive for import. Use negative real load when local generation exceeds demand.

$$
P=D-G
$$

$$
P\approx 1-4
$$

$$
P\approx -3\,\text{MW}
$$

### Total reactive demand

The coincident load draws a fixed 0.20 Mvar. Positive inverter absorption increases this demand.

$$
Q=0.2+Q_a
$$

$$
Q\approx 0.2+0
$$

$$
Q\approx 0.2\,\text{Mvar}
$$

### Source line voltage

Multiply the source setting in per unit by the 13.8 kV line-to-line base.

$$
V_s=13.8\cdot v_s
$$

$$
V_s\approx 13.8\times 1.01
$$

$$
V_s\approx 13.938\,\text{kV}
$$

### Longitudinal product

Net export makes the resistive contribution negative. Positive reactive demand counters the rise.

$$
A=L\cdot \left(r\cdot P+x\cdot Q\right)
$$

$$
A\approx 10\times \left(0.35\times (-3)+0.3\times 0.2\right)
$$

$$
A\approx -9.9\,\text{kV²}
$$

### Quadrature product

The quadrature term enters the exact voltage magnitude through its square.

$$
B=L\cdot \left(x\cdot P-r\cdot Q\right)
$$

$$
B\approx 10\times \left(0.3\times (-3)-0.35\times 0.2\right)
$$

$$
B\approx -9.7\,\text{kV²}
$$

### Linear bus voltage

Estimate the voltage using source-based current. Normalize by 13.8 kV.

$$
v_l=\frac{V_s-\frac{A}{V_s}}{13.8}
$$

$$
v_l\approx \frac{13.938-\frac{(-9.9)}{13.938}}{13.8}
$$

$$
v_l\approx 1.0614702\,\text{pu}
$$

### Power-flow discriminant

Solving the series-branch AC equation requires a nonnegative discriminant. The defined input range meets this condition.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.938}^{4}-4\times {13.938}^{2}\times (-9.9)-4\times {(-9.7)}^{2}
$$

$$
\Delta\approx 45056.642\,\text{kV⁴}
$$

### Connection voltage

Choose the high-voltage branch connected continuously to no load. The intermediate passive node can be reconstructed by complex interpolation.

$$
v_b=\frac{\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}}{13.8}
$$

$$
v_b\approx \frac{\sqrt{\frac{{13.938}^{2}-2\times (-9.9)+\sqrt{45056.642}}{2}}}{13.8}
$$

$$
v_b\approx 1.0579876\,\text{pu}
$$

### Feeder current

Use the magnitude of net apparent demand at the actual connection voltage. Current still heats the feeder during export.

$$
I=\frac{1000\cdot \sqrt{{P}^{2}+{Q}^{2}}}{\sqrt{3}\cdot 13.8\cdot v_b}
$$

$$
I\approx \frac{1000\times \sqrt{{(-3)}^{2}+{0.2}^{2}}}{\sqrt{3}\times 13.8\times 1.0579876}
$$

$$
I\approx 118.89509\,\text{A}
$$

### Linear voltage hosting estimate

Solve the first-order voltage formula at 1.05 per unit. Do not extrapolate beyond inverter capability or feeder limits.

$$
G_l=D+\frac{\frac{V_s\cdot \left(1.05\cdot 13.8-V_s\right)}{L}+x\cdot Q}{r}
$$

$$
G_l\approx 1+\frac{\frac{13.938\times \left(1.05\times 13.8-13.938\right)}{10}+0.3\times 0.2}{0.35}
$$

$$
G_l\approx 3.3696503\,\text{MW}
$$

### Required inverter rating

Reactive absorption consumes inverter headroom even when it reduces bus voltage.

$$
S_g=\sqrt{{G}^{2}+{Q_a}^{2}}
$$

$$
S_g\approx \sqrt{{4}^{2}+{0}^{2}}
$$

$$
S_g\approx 4\,\text{MVA}
$$

### Upper voltage margin

Express remaining margin as percent of base voltage. A negative value fails the upper screen.

$$
M_v=100\cdot \left(1.05-v_b\right)
$$

$$
M_v\approx 100\times \left(1.05-1.0579876\right)
$$

$$
M_v\approx -0.79875699\,\text{\%}
$$

Voltage rises to 1.0580 pu although current falls to 118.90 A. At the same 4 MW output, test absorbing 0.60 Mvar. This brings the model below 1.05 pu and requires 4.045 MVA of inverter capacity.

## Lab

Vary generator location, output, reactive absorption and tap setting. Check current, voltage and inverter rating together. Use the independent phasor calculation in the notebook to test the solution.

Apply the 0.95–1.05 pu band, 180 A line limit and 5 MVA inverter rating together.

Hosting capacity by bus, first violated constraint and discrepancy from the screening model.

## Plant Reality

### Why midday export raises the remote voltage

At noon a 4 MW generator serves 1 MW locally. The remote inverter begins curtailing on high voltage even though the feeder current remains moderate. Under the load-positive convention, the feeder now carries negative real power. Its resistive voltage drop changes sign.

### Physical mechanism

Local reactive demand still contributes a positive drop. On a resistive distribution feeder the real-power term can dominate. Raising the source tap to help evening demand may consume the voltage headroom needed for midday export. Compare both extremes on the same voltage base.

### Explain the sign before using the full load-flow result

#### 1. Calculate net real demand

$$P=P_{\rm load}-P_{\rm gen}$$

$$1-4$$

$$P=-3\ \mathrm{MW}$$

#### 2. Combine total phase impedance and 0.2 Mvar demand

$$A=RP+XQ$$

$$3.5(-3)+3(0.2)$$

$$A=-9.9\ \mathrm{kV^2}$$

#### 3. Check the solved voltage against the study ceiling

$$m=100(V_{\rm lim}-V_r)$$

$$100(1.050-1.058)$$

$$m=-0.80\%$$

### What to measure

The margin is expressed on nominal voltage. Log inverter terminal voltage, feeder-head voltage, local load and tap position before curtailment begins. A positive voltage difference that grows with export supports feeder rise. A simultaneous step at both ends suggests an upstream tap change.

### Operating decision

Reactive absorption may reduce voltage, but it uses inverter capacity. At 4 MW generation, absorbing 0.60 Mvar needs 4.045 MVA. The 5 MVA inverter in this study can supply it. A 4 MVA inverter would have no spare apparent-power capacity. Quantify any required real-power reduction and verify phase voltages with the utility’s operating limits before crediting the control strategy. The connection also needs interconnection protection and utility approval.

## Check your reasoning

### Can the difference be physical?

The plant reports 4 MW generation and 1 MW demand. The utility sees less than 3 MW of export.

At B the current is about 118.90 A and phase resistance is 3.5 Ω. Loss is 3 × 118.90² × 3.5/1,000,000 = 0.1484 MW. The source therefore receives about 2.852 MW. Compare synchronized real-power readings before concluding that a meter is biased.

### Can it comply under the assumed capacity circle?

An inverter rated 5 MVA is already producing 5 MW. A model requests another 0.6 Mvar of absorption.

The required apparent output is the square root of 25 + 0.36, about 5.036 MVA. At 0.6 Mvar the maximum real output is the square root of 25 − 0.36, about 4.964 MW. Curtail about 36 kW or revise the support arrangement.

### Does the exporting voltage remain the governing condition?

A 10 km connection loses all generation while local load remains at 1 MW and 0.20 Mvar.

Set generator power and inverter absorption to zero. Net load changes from −3 to +1 MW. The exact voltage falls from about 1.0580 to 0.9881 pu. This passes the lower teaching limit, but the previous export condition still needs correction.

### Do voltage and current allow this export?

Start from case A. Set Distance to connection = 6 km, Generator output = 4.5 MW. Apply the 0.95–1.05 pu band, 180 A line limit and 5 MVA inverter rating together.

### Net downstream load

Net load is positive for import. Use negative real load when local generation exceeds demand.

$$
P=D-G
$$

$$
P\approx 1-4.5
$$

$$
P\approx -3.5\,\text{MW}
$$

### Total reactive demand

The coincident load draws a fixed 0.20 Mvar. Positive inverter absorption increases this demand.

$$
Q=0.2+Q_a
$$

$$
Q\approx 0.2+0
$$

$$
Q\approx 0.2\,\text{Mvar}
$$

### Source line voltage

Multiply the source setting in per unit by the 13.8 kV line-to-line base.

$$
V_s=13.8\cdot v_s
$$

$$
V_s\approx 13.8\times 1.01
$$

$$
V_s\approx 13.938\,\text{kV}
$$

### Longitudinal product

Net export makes the resistive contribution negative. Positive reactive demand counters the rise.

$$
A=L\cdot \left(r\cdot P+x\cdot Q\right)
$$

$$
A\approx 6\times \left(0.35\times (-3.5)+0.3\times 0.2\right)
$$

$$
A\approx -6.99\,\text{kV²}
$$

### Quadrature product

The quadrature term enters the exact voltage magnitude through its square.

$$
B=L\cdot \left(x\cdot P-r\cdot Q\right)
$$

$$
B\approx 6\times \left(0.3\times (-3.5)-0.35\times 0.2\right)
$$

$$
B\approx -6.72\,\text{kV²}
$$

### Power-flow discriminant

Solving the series-branch AC equation requires a nonnegative discriminant. The defined input range meets this condition.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.938}^{4}-4\times {13.938}^{2}\times (-6.99)-4\times {(-6.72)}^{2}
$$

$$
\Delta\approx 42991.091\,\text{kV⁴}
$$

### Connection voltage

Choose the high-voltage branch connected continuously to no load. The intermediate passive node can be reconstructed by complex interpolation.

$$
v_b=\frac{\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}}{13.8}
$$

$$
v_b\approx \frac{\sqrt{\frac{{13.938}^{2}-2\times (-6.99)+\sqrt{42991.091}}{2}}}{13.8}
$$

$$
v_b\approx 1.0445732\,\text{pu}
$$

### Feeder current

Use the magnitude of net apparent demand at the actual connection voltage. Current still heats the feeder during export.

$$
I=\frac{1000\cdot \sqrt{{P}^{2}+{Q}^{2}}}{\sqrt{3}\cdot 13.8\cdot v_b}
$$

$$
I\approx \frac{1000\times \sqrt{{(-3.5)}^{2}+{0.2}^{2}}}{\sqrt{3}\times 13.8\times 1.0445732}
$$

$$
I\approx 140.40978\,\text{A}
$$

### Required inverter rating

Reactive absorption consumes inverter headroom even when it reduces bus voltage.

$$
S_g=\sqrt{{G}^{2}+{Q_a}^{2}}
$$

$$
S_g\approx \sqrt{{4.5}^{2}+{0}^{2}}
$$

$$
S_g\approx 4.5\,\text{MVA}
$$

Connection voltage = 1.04457 pu. Feeder current = 140.41 A. Required inverter rating = 4.5 MVA. The selected test passes. All three conditions hold at this point. Additional generation still requires a new voltage and current solution.

### Would passing the inverter test guarantee acceptable voltage?

Start from case B. Set Distance to connection = 10.5 km, Generator output = 3.5 MW. Apply the 0.95–1.05 pu band, 180 A line limit and 5 MVA inverter rating together.

### Net downstream load

Net load is positive for import. Use negative real load when local generation exceeds demand.

$$
P=D-G
$$

$$
P\approx 1-3.5
$$

$$
P\approx -2.5\,\text{MW}
$$

### Total reactive demand

The coincident load draws a fixed 0.20 Mvar. Positive inverter absorption increases this demand.

$$
Q=0.2+Q_a
$$

$$
Q\approx 0.2+0
$$

$$
Q\approx 0.2\,\text{Mvar}
$$

### Source line voltage

Multiply the source setting in per unit by the 13.8 kV line-to-line base.

$$
V_s=13.8\cdot v_s
$$

$$
V_s\approx 13.8\times 1.01
$$

$$
V_s\approx 13.938\,\text{kV}
$$

### Longitudinal product

Net export makes the resistive contribution negative. Positive reactive demand counters the rise.

$$
A=L\cdot \left(r\cdot P+x\cdot Q\right)
$$

$$
A\approx 10.5\times \left(0.35\times (-2.5)+0.3\times 0.2\right)
$$

$$
A\approx -8.5575\,\text{kV²}
$$

### Quadrature product

The quadrature term enters the exact voltage magnitude through its square.

$$
B=L\cdot \left(x\cdot P-r\cdot Q\right)
$$

$$
B\approx 10.5\times \left(0.3\times (-2.5)-0.35\times 0.2\right)
$$

$$
B\approx -8.61\,\text{kV²}
$$

### Power-flow discriminant

Solving the series-branch AC equation requires a nonnegative discriminant. The defined input range meets this condition.

$$
\Delta={V_s}^{4}-4\cdot {V_s}^{2}\cdot A-4\cdot {B}^{2}
$$

$$
\Delta\approx {13.938}^{4}-4\times {13.938}^{2}\times (-8.5575)-4\times {(-8.61)}^{2}
$$

$$
\Delta\approx 44093.255\,\text{kV⁴}
$$

### Connection voltage

Choose the high-voltage branch connected continuously to no load. The intermediate passive node can be reconstructed by complex interpolation.

$$
v_b=\frac{\sqrt{\frac{{V_s}^{2}-2\cdot A+\sqrt{\Delta}}{2}}}{13.8}
$$

$$
v_b\approx \frac{\sqrt{\frac{{13.938}^{2}-2\times (-8.5575)+\sqrt{44093.255}}{2}}}{13.8}
$$

$$
v_b\approx 1.051807\,\text{pu}
$$

### Feeder current

Use the magnitude of net apparent demand at the actual connection voltage. Current still heats the feeder during export.

$$
I=\frac{1000\cdot \sqrt{{P}^{2}+{Q}^{2}}}{\sqrt{3}\cdot 13.8\cdot v_b}
$$

$$
I\approx \frac{1000\times \sqrt{{(-2.5)}^{2}+{0.2}^{2}}}{\sqrt{3}\times 13.8\times 1.051807}
$$

$$
I\approx 99.758416\,\text{A}
$$

### Required inverter rating

Reactive absorption consumes inverter headroom even when it reduces bus voltage.

$$
S_g=\sqrt{{G}^{2}+{Q_a}^{2}}
$$

$$
S_g\approx \sqrt{{3.5}^{2}+{0}^{2}}
$$

$$
S_g\approx 3.5\,\text{MVA}
$$

Connection voltage = 1.05181 pu. Feeder current = 99.7584 A. Required inverter rating = 3.5 MVA. The selected test fails. The inverter test alone cannot prove feasibility. The inverter passes while the remote bus exceeds 1.05 pu. Recheck a new tap or reactive set point against both current limits.

**Pitfall** · Using total generation as the real power exported by the feeder

Subtract coincident local demand and account for conductor loss between the plant and source meters.

**Pitfall** · Crediting voltage support without charging it against inverter capacity

Combine reactive absorption and real power as a vector and check the resulting apparent power and feeder current together.

## Practice 1

1.1 · Use case A with Distance to connection set to 1 km. Keep the other inputs fixed. Find Connection voltage (pu).

1.2 · Use case A with Distance to connection set to 3.75 km. Keep the other inputs fixed. Find Connection voltage (pu).

1.3 · Use case A with Distance to connection set to 6.5 km. Keep the other inputs fixed. Find Connection voltage (pu).

1.4 · Use case A with Distance to connection set to 9.25 km. Keep the other inputs fixed. Find Connection voltage (pu).

1.5 · Use case A with Distance to connection set to 12 km. Keep the other inputs fixed. Find Connection voltage (pu).

## Practice 2

2.1 · Use case B with Generator output set to 0 MW. Keep the other inputs fixed. Find Feeder current (A).

2.2 · Use case B with Generator output set to 1.2 MW. Keep the other inputs fixed. Find Feeder current (A).

2.3 · Use case B with Generator output set to 2.4 MW. Keep the other inputs fixed. Find Feeder current (A).

2.4 · Use case B with Generator output set to 3.7 MW. Keep the other inputs fixed. Find Feeder current (A).

2.5 · Use case B with Generator output set to 5 MW. Keep the other inputs fixed. Find Feeder current (A).

## Knowledge check

1. What directly determines the real demand used in the connection voltage calculation?

- A. Coincident local consumption minus generation
- B. Gross generation plus annual consumption
- C. Transformer nameplate minus generator rating
- D. Feeder losses alone

2. Why can absorbing reactive power reduce an export-related voltage rise?

- A. It removes all line resistance
- B. It adds a positive reactance term to the longitudinal drop
- C. It increases the source tap automatically
- D. It eliminates every conductor loss

3. When can the two series sections be replaced exactly by one in this model?

- A. The intermediate node has no injection or shunt path
- B. When the branch current changes at the midpoint
- C. Only when the generator is off
- D. Whenever both conductors have equal length

4. What does an upper-voltage hosting estimate above inverter nameplate establish?

- A. All contingency states pass
- B. The inverter can ignore its nameplate
- C. Another limit may bind before the predicted voltage threshold
- D. The feeder impedance must be zero

5. Given Source voltage = 0.99 pu, find Source line voltage.

- A. 12.42 kV
- B. 23.66328 kV
- C. 7.887759 kV
- D. 13.662 kV

6. Given Source line voltage = 13.938 kV, Longitudinal product = -1.407 kV², Quadrature product = -5.334 kV², find Power-flow discriminant.

- A. 36532.85 kV⁴
- B. 22354.73 kV⁴
- C. 37626.22 kV⁴
- D. 38719.53 kV⁴

7. Given Coincident local load = 2.3 MW, Source line voltage = 14.214 kV, Distance to connection = 4.75 km, Phase reactance per km = 0.16 Ω/km, Total reactive demand = 0.95 Mvar, Phase resistance per km = 0.33 Ω/km, find Linear voltage hosting estimate.

- A. 35.61547 MW
- B. 5.263358 MW
- C. -0.6633582 MW
- D. -125.4412 MW

8. Given Connection voltage = 0.98064916719 pu, find Upper voltage margin.

- A. 4.003972 %
- B. 203.0649 %
- C. 6.935083 %
- D. 5 %

## Research extension

Move only the generator to the midpoint and retain the user at the remote end. Implement a three-bus complex sweep with separate branch currents and verify real and reactive closure. Compare both placements across high-generation and high-load periods. Report the first binding limit and the smallest curtailment that restores all modeled criteria.

## References

- [MATPOWER manual · Radial distribution power flow](https://matpower.app/manual/matpower/DistributionPowerFlow.html)
- [U.S. DOE · Flexible distributed energy resource connections](https://www.energy.gov/sites/default/files/2024-08/Flexible%20DER%20%20EV%20Connections%20July%202024.pdf)

# EST15 · District heating and cooling networks

## Does a larger temperature difference always save pumping energy?

- Close the plant and user enthalpy balances on separate meter boundaries.
- Derive the axial temperature profile from cylindrical insulation resistance.
- Explain how pipe diameter changes the electrical cost of a thermal service.
- Reject a design that satisfies heat quantity but misses the exchanger approach.

## Follow one kilogram through the loop

Imagine a hot-water store beside a factory and a wash line across an industrial park. The pump circulates the same water repeatedly. A supply meter at the store sees every kilowatt removed from the store, including heat that will never reach the wash line. Put a second meter across the remote exchanger and a third measurement on the pump drive.

Use four temperature stations. The hot supply cools on its way to the user. The user then removes heat at a rate set by the inlet and return temperatures and the mass flow. The return line continues to lose heat on the way back. Even a perfect heat meter gives the wrong service quantity if its temperature pair spans the wrong equipment.

![EST15 · District heating and cooling networks](EST15_equipment.svg)

Pumping work depends on the full supply and return pressure drop and motor efficiency. Heat crosses the insulation along both pipes. The return stream also changes temperature. Measure duty at the user from arriving supply and departing return. Check temperature approach.

## Why the hottest section loses heat fastest

A longer pipe creates more surface for heat loss, but each successive metre has a different driving temperature. Draw a differential control volume and ask where the energy goes. In steady flow the loss through the insulation equals the reduction in stream enthalpy. Cooling reduces the next section’s driving force.

The resistance of a cylindrical layer includes a logarithm because successive rings have larger areas. Doubling thickness cannot simply halve the conductance. Here the outer jacket temperature is prescribed. A buried route with adjacent pipes can exchange heat between the two legs and soil. That situation calls for coupled thermal resistances or measured line coefficients.

![EST15 · District heating and cooling networks](EST15_detail.svg)

Compare pumping electricity and delivered heat together before reducing pipe diameter.

## A warm pipe may still fail the process

An exchanger supplying an outlet at 75 °C with a required 5 K hot-end approach needs at least 80 °C at its hot inlet. A large water flow at 79 °C still fails that condition. Check the cold end too. If incoming process water is at 48 °C, a 50 °C network return gives only 2 K of approach.

The simulator imposes a return temperature to expose a target. A real exchanger achieves that target only with suitable area, fouling resistance and secondary flow. Use its conductance and terminal temperature differences to test the target before crediting the duty.

![EST15 · District heating and cooling networks](EST15_study.svg)

Vary Water mass flow with the remaining inputs fixed at A or B. Markers show the two specified cases. More flow raises user duty along nearly identical curves. Network heat loss rises slightly with flow and stays lower for the 100 mm pipe than for the 120 mm pipe.

## The pump pays for velocity twice

Reducing the bore at fixed flow raises speed with the inverse square of diameter. Friction then rises with velocity squared and the ratio of length to diameter. Both legs impose resistance, even though a liquid climbing one leg returns to its original elevation in a closed loop.

At fixed geometry a higher flow reduces temperature drop per kilogram, yet pumping electricity grows approximately with the cube of flow. Heat lost per kilogram and heat lost per second answer different questions. Follow the capacity rate multiplying each temperature difference before declaring a saving.

![The pump sees velocity as well as flow](EST15_principle.svg)

**Figure 4 · The pump sees velocity as well as flow.** The two cases change both bore and flow. At fixed friction factor and length, pressure drop scales with the square of flow divided by diameter to the fifth power. The smaller line also carries 50% more water. The cross sections share a diameter scale.

## Compare designs at a common delivery point

A district cooling main gains heat from its surroundings when the supply is colder than ambient. The same exponential relation applies, but the useful cooling rate is positive when the user return exceeds the arrival temperature. A warmer return can reduce mass flow for a fixed cooling load if the terminals can achieve it.

For either service, fix the remote load, temperature requirement and operating schedule first. Then vary the diameter, solve for flow, check exchanger and pump limits, and integrate heat and electricity separately. Convert both to operating cost only after choosing their respective tariffs and operating hours.

![Close the heat balance at both ends](EST15_decision.svg)

**Figure 5 · Close the heat balance at both ends.** The red-orange supply pipe cools before delivery. The blue return cools again before reaching the plant. Add both pipe losses to the heat extracted at the user to recover the plant heating duty. The user requires at least 80 °C on arrival.

![Operating map · User duty](EST15_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Water mass flow and vertically for Hydraulic diameter. Require at least 80 °C at the remote user and nonnegative heat delivery. All sampled points pass this test.

## Scope

Steady single-phase hot water in an idealized two-pipe closed loop. Neglect pump heating, buried-soil resistance, fittings, exchanger drop, elevation imbalance and distribution branches. Reject points outside actual pump curves, velocity limits or temperature requirements. The illustrative 80 °C criterion applies only to this heating case. A negative duty would require heat from the user. Reject it for heating service.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $\dot m$ | Water mass flow | kg/s | flow |
| $D$ | Hydraulic diameter | m | bore |
| $L$ | One-way length | m | length |
| $b$ | Insulation thickness | m | insul |
| $T_s$ | Plant supply | °C | supply |
| $T_r$ | User return | °C | back |
| $T_a$ | Ambient temperature | °C | ground |
| $U_L$ | Linear conductance | W/(m K) | cond |
| $N$ | Line transfer number | 1 | number |
| $T_u$ | Arrival temperature | °C | endtemp |
| $T_p$ | Plant return | °C | plantret |
| $Q_u$ | User duty | kW | delivered |
| $Q_l$ | Network heat loss | kW | loss |
| $v$ | Water speed | m/s | speed |
| $\Delta p$ | Loop pressure drop | kPa | drop |
| $P_p$ | Pump electricity | kW | electric |
| $M_T$ | Supply margin above 80 °C | K | target |

Linear conductance times length gives W/K. Divide by mass flow times heat capacity in W/K so the exponential argument is dimensionless.

$$
U_L=\frac{2\cdot 3.1415927\cdot 0.04}{\ln\left(1+\frac{2\cdot b}{D}\right)}
$$

Treat the thin pipe wall as isothermal. Insulation conductivity is 0.04 W/(m K) and the outer jacket is at ambient.

$$
N=\frac{U_L\cdot L}{4180\cdot \dot m}
$$

Divide integrated conductance by heat capacity rate. Water specific heat is 4,180 J/(kg K).

$$
T_u=T_a+\left(T_s-T_a\right)\cdot \exp\left((-N)\right)
$$

The excess above ambient decays exponentially along an unbranched pipe.

$$
T_p=T_a+\left(T_r-T_a\right)\cdot \exp\left((-N)\right)
$$

Apply the same model independently to the return pipe, starting at the user.

$$
Q_u=\dot m\cdot 4.18\cdot \left(T_u-T_r\right)
$$

Water releases 4.18 kJ per kg per kelvin of cooling between the two user connections.

$$
Q_l=\dot m\cdot 4.18\cdot \left(T_s-T_p\right)-Q_u
$$

Subtract useful duty from plant heat input to count losses in both pipes.

$$
v=\frac{4\cdot \dot m}{1000\cdot 3.1415927\cdot {D}^{2}}
$$

Use a constant water density of 1,000 kg/m³. Divide volumetric flow by the inside area.

$$
\Delta p=\frac{0.02\cdot \frac{2\cdot L}{D}\cdot {v}^{2}}{2}
$$

Use a Darcy factor of 0.02 for two equal legs. Density in kg/m³ cancels the factor of 1,000 for Pa to kPa.

$$
P_p=\frac{\Delta p\cdot \dot m}{1000\cdot 0.72}
$$

The volumetric flow is mass flow divided by density. Take combined pump and motor efficiency as 0.72.

$$
M_T=T_u-80
$$

An 80 °C hot-side inlet is the specified minimum for this illustrative process. A negative value fails the service.

## Derivation

### Integrate resistance across the cylindrical wall

At radius $r$ the heat loss per metre is $q'=-2\pi r k\,dT/dr$. Integrate from the inside radius $D/2$ to $D/2+b$. The temperature difference is $q'\ln(1+2b/D)/(2\pi k)$, so conductance per metre is $2\pi k/\ln(1+2b/D)$. Here $k$ is insulation conductivity in W/(m K). This expression omits fluid-film and wall resistances.

### Recover both terminal temperatures

Let $x$ measure distance in the local flow direction. A slice gives $\dot m c_p\,dT=-U_L(T-T_a)\,dx$. Divide by excess temperature and integrate. The ratio of outlet to inlet excess temperature becomes $\exp[-U_LL/(\dot m c_p)]$. The exponent has no units. Reverse the coordinate on the return leg and restart from the user return temperature.

### Expose the diameter exponent

Substitute $v=4\dot m/(\rho\pi D^2)$ into $\Delta p=f(2L/D)\rho v^2/2$. Multiply the pressure in Pa by $\dot m/\rho$ and divide by combined efficiency $\eta$ to obtain watts. Thus $P_p=16 f L\dot m^3/(\eta\rho^2\pi^2D^5)$. Reducing diameter by 10% at constant flow raises power by a factor of $1/0.9^5=1.69$ for fixed friction factor $f$.

## Go deeper

### Infer conductance from field data

Given simultaneous inlet and arrival readings in steady operation, solve $U_L=(\dot m c_p/L)\ln[(T_s-T_a)/(T_u-T_a)]$. A measured drop of 1.3 K with a 0.2 K differential bias implies a first-order error near 15% in the drop. Use matched sensors and repeat measurements over several flows. A constant fitted coefficient should predict a withheld flow before it is used for insulation selection.

### Allow for travel time

At 0.884 m/s a temperature change takes roughly 1,697 s, or 28.3 min, to traverse 1,500 m. Multiplying temperatures observed simultaneously at opposite ends during a start-up confuses stored energy with loss. Add fluid and wall inventory to the transient balance. A first check shifts inlet records by the measured tracer travel time and tests whether the unexplained heat decreases.

### Find the flow that gives the same service

For a 1,400 kW demand, solve $\dot m c_p[T_u(\dot m)-T_r]-1400=0$ with specific heat in kJ/(kg K). Bracket the root between positive flows. Reject the solution if either exchanger approach fails. At the accepted flow, recompute Reynolds number and roughness-dependent friction. Compare the annualized pipe cost with both purchases of heat and pumping energy.

## Wide water main

A remote exchanger receives water through a 120 mm main at 10 kg/s. Determine the source heat and circulation penalty.

- Water mass flow  $\dot m=10\,\text{kg/s}$
- Hydraulic diameter  $D=0.12\,\text{m}$
- One-way length  $L=1500\,\text{m}$
- Insulation thickness  $b=0.04\,\text{m}$
- Plant supply  $T_s=85\,\text{°C}$
- User return  $T_r=50\,\text{°C}$
- Ambient temperature  $T_a=10\,\text{°C}$

### Linear conductance

Treat the thin pipe wall as isothermal. Insulation conductivity is 0.04 W/(m K) and the outer jacket is at ambient.

$$
U_L=\frac{2\cdot 3.1415927\cdot 0.04}{\ln\left(1+\frac{2\cdot b}{D}\right)}
$$

$$
U_L\approx \frac{2\times 3.1415927\times 0.04}{\ln\left(1+\frac{2\times 0.04}{0.12}\right)}
$$

$$
U_L\approx 0.49200236\,\text{W/(m K)}
$$

### Line transfer number

Divide integrated conductance by heat capacity rate. Water specific heat is 4,180 J/(kg K).

$$
N=\frac{U_L\cdot L}{4180\cdot \dot m}
$$

$$
N\approx \frac{0.49200236\times 1500}{4180\times 10}
$$

$$
N\approx 0.017655587
$$

### Arrival temperature

The excess above ambient decays exponentially along an unbranched pipe.

$$
T_u=T_a+\left(T_s-T_a\right)\cdot \exp\left((-N)\right)
$$

$$
T_u\approx 10+\left(85-10\right)\times \exp\left((-0.017655587)\right)
$$

$$
T_u\approx 83.687452\,\text{°C}
$$

### Plant return

Apply the same model independently to the return pipe, starting at the user.

$$
T_p=T_a+\left(T_r-T_a\right)\cdot \exp\left((-N)\right)
$$

$$
T_p\approx 10+\left(50-10\right)\times \exp\left((-0.017655587)\right)
$$

$$
T_p\approx 49.299974\,\text{°C}
$$

### User duty

Water releases 4.18 kJ per kg per kelvin of cooling between the two user connections.

$$
Q_u=\dot m\cdot 4.18\cdot \left(T_u-T_r\right)
$$

$$
Q_u\approx 10\times 4.18\times \left(83.687452-50\right)
$$

$$
Q_u\approx 1408.1355\,\text{kW}
$$

### Network heat loss

Subtract useful duty from plant heat input to count losses in both pipes.

$$
Q_l=\dot m\cdot 4.18\cdot \left(T_s-T_p\right)-Q_u
$$

$$
Q_l\approx 10\times 4.18\times \left(85-49.299974\right)-1408.1355
$$

$$
Q_l\approx 84.125578\,\text{kW}
$$

### Water speed

Use a constant water density of 1,000 kg/m³. Divide volumetric flow by the inside area.

$$
v=\frac{4\cdot \dot m}{1000\cdot 3.1415927\cdot {D}^{2}}
$$

$$
v\approx \frac{4\times 10}{1000\times 3.1415927\times {0.12}^{2}}
$$

$$
v\approx 0.88419413\,\text{m/s}
$$

### Loop pressure drop

Use a Darcy factor of 0.02 for two equal legs. Density in kg/m³ cancels the factor of 1,000 for Pa to kPa.

$$
\Delta p=\frac{0.02\cdot \frac{2\cdot L}{D}\cdot {v}^{2}}{2}
$$

$$
\Delta p\approx \frac{0.02\times \frac{2\times 1500}{0.12}\times {0.88419413}^{2}}{2}
$$

$$
\Delta p\approx 195.44981\,\text{kPa}
$$

### Pump electricity

The volumetric flow is mass flow divided by density. Take combined pump and motor efficiency as 0.72.

$$
P_p=\frac{\Delta p\cdot \dot m}{1000\cdot 0.72}
$$

$$
P_p\approx \frac{195.44981\times 10}{1000\times 0.72}
$$

$$
P_p\approx 2.7145808\,\text{kW}
$$

### Supply margin above 80 °C

An 80 °C hot-side inlet is the specified minimum for this illustrative process. A negative value fails the service.

$$
M_T=T_u-80
$$

$$
M_T\approx 83.687452-80
$$

$$
M_T\approx 3.687452\,\text{K}
$$

The user gets 1,408.14 kW at 83.69 °C. Both legs lose 84.13 kW together. Budget about 1,492.26 kW of source heat plus 2.71 kW of pumping before adding local pressure losses.

## Greater flow through a smaller main

The route stays fixed. Test a 100 mm main at 15 kg/s and check the claim that less heat leakage always means lower utility use.

- Water mass flow  $\dot m=15\,\text{kg/s}$
- Hydraulic diameter  $D=0.1\,\text{m}$
- One-way length  $L=1500\,\text{m}$
- Insulation thickness  $b=0.04\,\text{m}$
- Plant supply  $T_s=85\,\text{°C}$
- User return  $T_r=50\,\text{°C}$
- Ambient temperature  $T_a=10\,\text{°C}$

### Linear conductance

Treat the thin pipe wall as isothermal. Insulation conductivity is 0.04 W/(m K) and the outer jacket is at ambient.

$$
U_L=\frac{2\cdot 3.1415927\cdot 0.04}{\ln\left(1+\frac{2\cdot b}{D}\right)}
$$

$$
U_L\approx \frac{2\times 3.1415927\times 0.04}{\ln\left(1+\frac{2\times 0.04}{0.1}\right)}
$$

$$
U_L\approx 0.4275827\,\text{W/(m K)}
$$

### Line transfer number

Divide integrated conductance by heat capacity rate. Water specific heat is 4,180 J/(kg K).

$$
N=\frac{U_L\cdot L}{4180\cdot \dot m}
$$

$$
N\approx \frac{0.4275827\times 1500}{4180\times 15}
$$

$$
N\approx 0.010229251
$$

### Arrival temperature

The excess above ambient decays exponentially along an unbranched pipe.

$$
T_u=T_a+\left(T_s-T_a\right)\cdot \exp\left((-N)\right)
$$

$$
T_u\approx 10+\left(85-10\right)\times \exp\left((-0.010229251)\right)
$$

$$
T_u\approx 84.236717\,\text{°C}
$$

### Plant return

Apply the same model independently to the return pipe, starting at the user.

$$
T_p=T_a+\left(T_r-T_a\right)\cdot \exp\left((-N)\right)
$$

$$
T_p\approx 10+\left(50-10\right)\times \exp\left((-0.010229251)\right)
$$

$$
T_p\approx 49.592916\,\text{°C}
$$

### User duty

Water releases 4.18 kJ per kg per kelvin of cooling between the two user connections.

$$
Q_u=\dot m\cdot 4.18\cdot \left(T_u-T_r\right)
$$

$$
Q_u\approx 15\times 4.18\times \left(84.236717-50\right)
$$

$$
Q_u\approx 2146.6421\,\text{kW}
$$

### Network heat loss

Subtract useful duty from plant heat input to count losses in both pipes.

$$
Q_l=\dot m\cdot 4.18\cdot \left(T_s-T_p\right)-Q_u
$$

$$
Q_l\approx 15\times 4.18\times \left(85-49.592916\right)-2146.6421
$$

$$
Q_l\approx 73.382055\,\text{kW}
$$

### Water speed

Use a constant water density of 1,000 kg/m³. Divide volumetric flow by the inside area.

$$
v=\frac{4\cdot \dot m}{1000\cdot 3.1415927\cdot {D}^{2}}
$$

$$
v\approx \frac{4\times 15}{1000\times 3.1415927\times {0.1}^{2}}
$$

$$
v\approx 1.9098593\,\text{m/s}
$$

### Loop pressure drop

Use a Darcy factor of 0.02 for two equal legs. Density in kg/m³ cancels the factor of 1,000 for Pa to kPa.

$$
\Delta p=\frac{0.02\cdot \frac{2\cdot L}{D}\cdot {v}^{2}}{2}
$$

$$
\Delta p\approx \frac{0.02\times \frac{2\times 1500}{0.1}\times {1.9098593}^{2}}{2}
$$

$$
\Delta p\approx 1094.2688\,\text{kPa}
$$

### Pump electricity

The volumetric flow is mass flow divided by density. Take combined pump and motor efficiency as 0.72.

$$
P_p=\frac{\Delta p\cdot \dot m}{1000\cdot 0.72}
$$

$$
P_p\approx \frac{1094.2688\times 15}{1000\times 0.72}
$$

$$
P_p\approx 22.797266\,\text{kW}
$$

### Supply margin above 80 °C

An 80 °C hot-side inlet is the specified minimum for this illustrative process. A negative value fails the service.

$$
M_T=T_u-80
$$

$$
M_T\approx 84.236717-80
$$

$$
M_T\approx 4.2367167\,\text{K}
$$

Heat leakage falls to 73.38 kW, yet the pump needs 22.80 kW for the pipe alone and the user gets 2,146.64 kW. The pump input per MW delivered rises from 1.93 to 10.62 kW. Match duty and check pump head before selecting the smaller main.

## Lab

Evaluate heat delivery, insulation loss, pressure drop and pumping power in heating mode. Use the notebook to reverse the temperature gradient for chilled water.

Require at least 80 °C at the remote user and nonnegative heat delivery.

Remote duty, pumping electricity and a diameter choice at fixed end-user service.

## Plant Reality

### Hot water arrives on temperature, yet pump power is excessive

A district loop sends water at 85 °C and delivers 84.24 °C to the user. An operator sees little temperature drop and concludes the network is efficient. At 15 kg/s through a 100 mm bore, however, the supply and return impose a substantial friction penalty.

### Physical mechanism

A higher flow reduces cooling per kilogram because the heat-capacity rate increases. For a fixed bore and roughly constant friction factor, pressure loss grows approximately with flow squared. Pump electricity then grows with flow cubed. A small improvement in arrival temperature can require disproportionately more electricity.

### Reconcile heat delivery with pumping duty

#### 1. Use the user’s return of 50 °C and water heat capacity

$${\dot Q}_u=\dot m c_p(T_u-T_r)$$

$$15(4.18)(84.237-50)$$

$${\dot Q}_u\approx 2147\ \mathrm{kW}$$

#### 2. Convert mass flow using 1,000 kilograms per cubic metre

$$\dot V=\dot m/\rho$$

$$15/1000$$

$$\dot V=0.015\ \mathrm{m^3/s}$$

#### 3. Apply the full loop pressure drop and 72% efficiency

$$P_e=\Delta p\,\dot V/\eta$$

$$1094.3(0.015)/0.72$$

$$P_e=22.80\ \mathrm{kW}$$

### What to measure

Measure differential pressure across the pump, distribution lines and customer valve separately. A throttled valve can consume pressure that the straight-pipe model never included. Compare supply and return sensors after accounting for travel time when loads are changing.

### Operating decision

The user has 4.24 K of margin over the 80 °C criterion. Test lower flow in the model while holding required user duty fixed. Check the necessary return temperature and exchanger approach. Simply reducing flow at a fixed return would also reduce service.

## Check your reasoning

### Does this prove a leak?

The plant meter indicates 1,490 kW and the remote exchanger reads 1,410 kW.

First calculate the 80 kW difference. Case A predicts about 84.13 kW of ordinary loss. The residual is −4.13 kW before uncertainty. Check matched times, makeup flow and meter calibration before attributing a mass leak to an energy discrepancy.

### What increase would fixed-friction theory predict?

The pump draw rises as the operator increases flow by 20%.

Velocity scales by 1.2 and pressure drop by 1.44. Multiplying by the flow ratio gives 1.728 times the original power. A 2.71 kW pump input becomes about 4.68 kW. Check valve position and efficiency if the measured change departs materially.

### How much cooling is missing at fixed return?

A chilled-water user returns 12 °C water at 10 kg/s. Supply arrives at 7 °C instead of 6 °C.

The original 6 K rise would deliver 250.8 kW. The actual rise is 5 K and delivers 209 kW. The shortfall is 41.8 kW. Increasing flow would affect pumping and terminal approach, so test both before crediting recovery.

### What does the remote user gain for the pumping power?

Start from case A. Set Water mass flow = 8 kg/s, Hydraulic diameter = 0.15 m. Require at least 80 °C at the remote user and nonnegative heat delivery.

### Linear conductance

Treat the thin pipe wall as isothermal. Insulation conductivity is 0.04 W/(m K) and the outer jacket is at ambient.

$$
U_L=\frac{2\cdot 3.1415927\cdot 0.04}{\ln\left(1+\frac{2\cdot b}{D}\right)}
$$

$$
U_L\approx \frac{2\times 3.1415927\times 0.04}{\ln\left(1+\frac{2\times 0.04}{0.15}\right)}
$$

$$
U_L\approx 0.58797738\,\text{W/(m K)}
$$

### Line transfer number

Divide integrated conductance by heat capacity rate. Water specific heat is 4,180 J/(kg K).

$$
N=\frac{U_L\cdot L}{4180\cdot \dot m}
$$

$$
N\approx \frac{0.58797738\times 1500}{4180\times 8}
$$

$$
N\approx 0.026374583
$$

### Arrival temperature

The excess above ambient decays exponentially along an unbranched pipe.

$$
T_u=T_a+\left(T_s-T_a\right)\cdot \exp\left((-N)\right)
$$

$$
T_u\approx 10+\left(85-10\right)\times \exp\left((-0.026374583)\right)
$$

$$
T_u\approx 83.047764\,\text{°C}
$$

### User duty

Water releases 4.18 kJ per kg per kelvin of cooling between the two user connections.

$$
Q_u=\dot m\cdot 4.18\cdot \left(T_u-T_r\right)
$$

$$
Q_u\approx 8\times 4.18\times \left(83.047764-50\right)
$$

$$
Q_u\approx 1105.1172\,\text{kW}
$$

### Water speed

Use a constant water density of 1,000 kg/m³. Divide volumetric flow by the inside area.

$$
v=\frac{4\cdot \dot m}{1000\cdot 3.1415927\cdot {D}^{2}}
$$

$$
v\approx \frac{4\times 8}{1000\times 3.1415927\times {0.15}^{2}}
$$

$$
v\approx 0.45270739\,\text{m/s}
$$

### Loop pressure drop

Use a Darcy factor of 0.02 for two equal legs. Density in kg/m³ cancels the factor of 1,000 for Pa to kPa.

$$
\Delta p=\frac{0.02\cdot \frac{2\cdot L}{D}\cdot {v}^{2}}{2}
$$

$$
\Delta p\approx \frac{0.02\times \frac{2\times 1500}{0.15}\times {0.45270739}^{2}}{2}
$$

$$
\Delta p\approx 40.988797\,\text{kPa}
$$

### Pump electricity

The volumetric flow is mass flow divided by density. Take combined pump and motor efficiency as 0.72.

$$
P_p=\frac{\Delta p\cdot \dot m}{1000\cdot 0.72}
$$

$$
P_p\approx \frac{40.988797\times 8}{1000\times 0.72}
$$

$$
P_p\approx 0.45543108\,\text{kW}
$$

Arrival temperature = 83.0478 °C. User duty = 1105.12 kW. Pump electricity = 0.455431 kW. The selected test passes. The larger bore limits friction. The user receives qualified heat at a comparatively low pump demand.

### Is positive heat transfer enough to meet the temperature requirement?

Start from case B. Set Water mass flow = 12 kg/s, Hydraulic diameter = 0.13 m, Plant supply = 81 °C. Require at least 80 °C at the remote user and nonnegative heat delivery.

### Linear conductance

Treat the thin pipe wall as isothermal. Insulation conductivity is 0.04 W/(m K) and the outer jacket is at ambient.

$$
U_L=\frac{2\cdot 3.1415927\cdot 0.04}{\ln\left(1+\frac{2\cdot b}{D}\right)}
$$

$$
U_L\approx \frac{2\times 3.1415927\times 0.04}{\ln\left(1+\frac{2\times 0.04}{0.13}\right)}
$$

$$
U_L\approx 0.52406489\,\text{W/(m K)}
$$

### Line transfer number

Divide integrated conductance by heat capacity rate. Water specific heat is 4,180 J/(kg K).

$$
N=\frac{U_L\cdot L}{4180\cdot \dot m}
$$

$$
N\approx \frac{0.52406489\times 1500}{4180\times 12}
$$

$$
N\approx 0.015671797
$$

### Arrival temperature

The excess above ambient decays exponentially along an unbranched pipe.

$$
T_u=T_a+\left(T_s-T_a\right)\cdot \exp\left((-N)\right)
$$

$$
T_u\approx 10+\left(81-10\right)\times \exp\left((-0.015671797)\right)
$$

$$
T_u\approx 79.895976\,\text{°C}
$$

### User duty

Water releases 4.18 kJ per kg per kelvin of cooling between the two user connections.

$$
Q_u=\dot m\cdot 4.18\cdot \left(T_u-T_r\right)
$$

$$
Q_u\approx 12\times 4.18\times \left(79.895976-50\right)
$$

$$
Q_u\approx 1499.5822\,\text{kW}
$$

### Water speed

Use a constant water density of 1,000 kg/m³. Divide volumetric flow by the inside area.

$$
v=\frac{4\cdot \dot m}{1000\cdot 3.1415927\cdot {D}^{2}}
$$

$$
v\approx \frac{4\times 12}{1000\times 3.1415927\times {0.13}^{2}}
$$

$$
v\approx 0.90407542\,\text{m/s}
$$

### Loop pressure drop

Use a Darcy factor of 0.02 for two equal legs. Density in kg/m³ cancels the factor of 1,000 for Pa to kPa.

$$
\Delta p=\frac{0.02\cdot \frac{2\cdot L}{D}\cdot {v}^{2}}{2}
$$

$$
\Delta p\approx \frac{0.02\times \frac{2\times 1500}{0.13}\times {0.90407542}^{2}}{2}
$$

$$
\Delta p\approx 188.61978\,\text{kPa}
$$

### Pump electricity

The volumetric flow is mass flow divided by density. Take combined pump and motor efficiency as 0.72.

$$
P_p=\frac{\Delta p\cdot \dot m}{1000\cdot 0.72}
$$

$$
P_p\approx \frac{188.61978\times 12}{1000\times 0.72}
$$

$$
P_p\approx 3.1436629\,\text{kW}
$$

Arrival temperature = 79.896 °C. User duty = 1499.58 kW. Pump electricity = 3.14366 kW. The selected test fails. Heat still flows, but arrival falls below 80 °C. Even a small temperature miss invalidates the specified service.

**Pitfall** · Use plant return temperature in the user balance.

This credits the remote user with heat lost on the way home. Match each pair of temperatures to a physical boundary.

**Pitfall** · Select the pipe using a single pressure drop for the supply run.

The circulation path includes the return, exchanger, valves and fittings. Sum the drops at a common flow.

## Practice 1

1.1 · Use case A with Water mass flow set to 6 kg/s. Keep the other inputs fixed. Find User duty (kW).

1.2 · Use case A with Water mass flow set to 9.5 kg/s. Keep the other inputs fixed. Find User duty (kW).

1.3 · Use case A with Water mass flow set to 13.5 kg/s. Keep the other inputs fixed. Find User duty (kW).

1.4 · Use case A with Water mass flow set to 17.5 kg/s. Keep the other inputs fixed. Find User duty (kW).

1.5 · Use case A with Water mass flow set to 21 kg/s. Keep the other inputs fixed. Find User duty (kW).

## Practice 2

2.1 · Use case B with Hydraulic diameter set to 0.105 m. Keep the other inputs fixed. Find Pump electricity (kW).

2.2 · Use case B with Hydraulic diameter set to 0.13 m. Keep the other inputs fixed. Find Pump electricity (kW).

2.3 · Use case B with Hydraulic diameter set to 0.155 m. Keep the other inputs fixed. Find Pump electricity (kW).

2.4 · Use case B with Hydraulic diameter set to 0.175 m. Keep the other inputs fixed. Find Pump electricity (kW).

2.5 · Use case B with Hydraulic diameter set to 0.2 m. Keep the other inputs fixed. Find Pump electricity (kW).

## Knowledge check

1. What makes the temperature profile exponential in this model?

- A. Friction factor varies exponentially.
- B. The return temperature equals ground temperature.
- C. Heat capacity vanishes downstream.
- D. Heat leakage per metre follows the local excess temperature.

2. Which change lowers pumping power at fixed flow and friction factor?

- A. Decrease diameter.
- B. Increase bore.
- C. Increase length.
- D. Reduce pump efficiency.

3. What should be checked after verifying an 80 °C hot inlet?

- A. The average ambient temperature alone.
- B. Only the source meter.
- C. Both terminal approaches and exchanger conductance.
- D. Only the annual electricity bill.

4. Why can a short start-up test overstate line loss?

- A. Some input heats the pipe and its contents.
- B. The thermal mass disappears during startup.
- C. All input heat crosses the user exchanger immediately.
- D. Liquid pressure always cancels heat loss.

5. Given Linear conductance = 0.41679775184 W/(m K), One-way length = 900 m, Water mass flow = 19 kg/s, find Line transfer number.

- A. 0.002726951
- B. 0.01133216
- C. 0.08974114
- D. 0.004723218

6. Given Water mass flow = 8.5 kg/s, Plant supply = 89 °C, Plant return = 54.405160555 °C, User duty = 1168.9209058 kW, find Network heat loss.

- A. 60.23374 kW
- B. -1167.894 kW
- C. -1098.573 kW
- D. -1024.314 kW

7. Given One-way length = 2100 m, Hydraulic diameter = 0.145 m, Water speed = 0.87809623875 m/s, find Loop pressure drop.

- A. 375.6618 kPa
- B. 893.358 kPa
- C. 223.3395 kPa
- D. 32.38423 kPa

8. Given Arrival temperature = 86.3865182 °C, find Supply margin above 80 °C.

- A. -79 K
- B. 6.386518 K
- C. 166.3865 K
- D. 3.687258 K

## Research extension

Fit one conductance to several steady operating points, then compare a plug-flow delay model with a wall-capacitance model on a temperature step excluded from fitting. Report arrival-time error, cumulative heat residual and the change in selected diameter when pump efficiency varies.

## References

- [EnergyPlus engineering reference on pipe heat transfer](https://energyplus.readthedocs.io/en/latest/guides/engineering-reference/pipes.html)
- [IEA District Heating and Cooling connection handbook](https://www.iea-dhc.org/fileadmin/documents/Annex_VI/DHC_Connection_Handbook.pdf)

# EST16 · Storage location and network congestion

## Which side of the constrained feeder needs the battery?

- Trace power through a source meter and a constrained branch separately.
- Calculate the local discharge fraction needed to restore branch margin.
- Estimate how reactive demand changes current, losses and receiving voltage.
- Specify when an AC power-flow study can reverse a siting decision.

## Mark the constrained element first

A plant expansion study begins with a troubling observation. The grid meter has stayed below its agreed import threshold while a downstream feeder has exceeded its rating. Both observations can be correct. A meter measures power crossing its own terminals, and a source behind that meter can inject power on either side of the constrained element.

Draw two nested boundaries. The outer one encloses both buses and the battery fleet. The inner one encloses the load bus and any discharge connected there. For each boundary, label real and reactive power separately. A change in electrical location can leave the outer balance unchanged while changing every current inside.

![EST16 · Storage location and network congestion](EST16_equipment.svg)

The import meter sees the net purchase from the grid. It cannot resolve internal branch loading. A sending-side battery still delivers through this branch. Check the local apparent-power rating. A battery connected at the plant supplies local real power. Reactive demand remains on the branch.

## Move discharge across a network boundary

In a radial system there is a single path from the source to a downstream load. At the plant bus the incoming feeder and the local inverter must together satisfy demand. Every kilowatt of local AC injection displaces a kilowatt of receiving-end feeder power until the direction reverses. Upstream discharge only changes the composition of the supply entering that branch.

The siting fraction represents separately connected units or alternative allocations of an installation. A single installed battery cannot change its bus by adjusting a software slider. Keep the fleet’s total AC output fixed during the comparison. A different rating would mix two causes and obscure the value of location.

![EST16 · Storage location and network congestion](EST16_detail.svg)

Equal grid imports conceal an overloaded branch when the battery is upstream.

## Why the current can remain high

A motor draws magnetizing current as well as real power. A unity-power-factor battery reduces the in-phase component that the branch must supply. The reactive component still crosses the branch. Use the vector magnitude of the two components to estimate total current.

An inverter that can supply reactive support may reduce that current further. Its semiconductor and thermal constraints couple active and reactive output. A converter operating near maximum real power can have little remaining reactive capability. Verify the capability curve at the expected bus voltage and temperature before counting either service twice.

![EST16 · Storage location and network congestion](EST16_study.svg)

Vary Plant real demand with the remaining inputs fixed at A or B. Markers show the two specified cases. Higher plant demand increases branch loading and reduces headroom. Moving the battery to the plant adds 150 kVA of branch headroom at the assumed unity power factor.

## Redistribute losses and voltage drop

At the same nominal voltage, lower branch current reduces the conductor loss in proportion to current squared. Thus moving the store also changes measured grid import when line resistance is appreciable. The ideal comparison on the drawing deliberately suppresses this smaller effect to isolate topology.

A receiving bus that falls below nominal voltage draws more current for the same complex power. The increased current causes further drop and loss. A nominal-voltage estimate misses this feedback. When the predicted operating point approaches any limit, resolve the actual receiving voltage before ranking alternatives.

![Branch relief changes conductor heating](EST16_principle.svg)

**Figure 4 · Branch relief changes conductor heating.** The same 150 kW injection can occur before or after the constrained branch. This sensitivity adds 0.10 Ω per phase to the 4.16 kV case at unity power factor. Compare the line currents, then calculate three-phase heating as three times resistance times current squared.

## Test charging at the proposed location

An upstream store can recharge without drawing additional current through the plant branch in this arrangement. A plant-side store must recharge across that branch unless local generation supplies the energy. The same connection that relieves afternoon congestion can create a second overload overnight.

Review each candidate bus over an entire duty cycle. Compare the largest current, lowest and highest bus voltages, signed energy crossing the grid meter, and ending state of charge. A load-transfer proposal should identify which constraints it relieves and which constraints it transfers to a different hour or bus.

A battery location also needs a fire-safety review. A failing lithium-ion cell can go into thermal runaway. It then heats nearby cells and releases toxic and flammable gas, which can burn or explode. Fire-safety specialists must review the site before it is chosen. Their review must include gas detection and venting, fire protection, and separation from people, buildings and process equipment. The review can rule out the bus that is best electrically.

![Test the reverse journey at night](EST16_decision.svg)

**Figure 5 · Test the reverse journey at night.** For this separate charging test the plant draws 1,000 kW at unity power factor. The grid must deliver 1,150 kW in both lossless arrangements. Only the downstream battery draws charging power through the 1,100 kVA branch.

![Operating map · Branch loading](EST16_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Plant real demand and vertically for Fraction of battery power at plant. Branch loading must stay at or below 100% on the local apparent power base. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

One balanced radial branch with 4.16 kV at the source, no taps and unity power factor battery inverters. Fractional siting represents a split fleet. Use the receiving-end kVA rating only as a screening constraint. Resolve losses, voltage, ampacity and source limits with a full power flow before choosing equipment.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $P_L$ | Plant real demand | kW | demand |
| $f$ | Fraction of battery power at plant | 1 | share |
| $P_b$ | Total AC discharge | kW | power |
| $S_r$ | Branch apparent power limit | kVA | rating |
| $Q_L$ | Plant reactive demand | kvar | reactive |
| $R$ | Per-phase resistance | Ω | resist |
| $X$ | Per-phase reactance | Ω | react |
| $P_d$ | Plant-side injection | kW | localp |
| $P_f$ | Receiving real power | kW | branch |
| $S_f$ | Receiving apparent power | kVA | apparent |
| $I$ | Nominal-voltage line current | A | amps |
| $P_l$ | Estimated conductor loss | kW | loss |
| $P_g$ | Grid real import | kW | grid |
| $V_u$ | Estimated plant voltage | kV | volt |
| $u$ | Branch loading | % | util |
| $M$ | Branch headroom | kVA | margin |

The ratio of kVA to kVA is dimensionless. Multiply by 100 only once when reporting the percentage of branch rating.

$$
P_d=f\cdot P_b
$$

A fleet can split the discharge. Zero places all power at the source bus and unity puts it at the user.

$$
P_f=P_L-P_d
$$

Power delivered through the constrained line must meet the plant load remaining after local discharge.

$$
S_f=\sqrt{{P_f}^{2}+{Q_L}^{2}}
$$

The inverter operates at unity power factor, so the branch still carries all load vars.

$$
I=\frac{S_f}{\sqrt{3}\cdot 4.16}
$$

Use balanced three-phase loading and 4.16 kV line-to-line as the first current estimate.

$$
P_l=\frac{3\cdot {I}^{2}\cdot R}{1000}
$$

Add the ohmic loss of all three phases and convert W to kW.

$$
P_g=P_L-P_b+P_l
$$

Both storage locations offset imports at the upstream meter. Include losses once.

$$
V_u=4.16-\frac{R\cdot P_f+X\cdot Q_L}{1000\cdot 4.16}
$$

Use the in-phase voltage drop at nominal voltage. Convert branch powers in kW and kvar to MW and Mvar.

$$
u=\frac{100\cdot S_f}{S_r}
$$

Compare load-side apparent power with the illustrative limit defined at that bus.

$$
M=S_r-S_f
$$

Positive means spare receiving-end capacity. A negative margin requires a change in network loading.

## Derivation

### Write the two real-power balances

At the plant, $P_f+fP_b=P_L$. At the source, $P_g+(1-f)P_b=P_f+P_l$. Substituting the first relation into the second gives $P_g=P_L-P_b+P_l$. The allocation cancels explicitly at the grid meter but persists in the losses. For a lossless branch the import therefore has zero sensitivity to the allocation.

### Find the minimum plant-side fraction

For importing operation, require $(P_L-fP_b)^2+Q_L^2\le S_r^2$. Taking the nonnegative root gives $f\ge(P_L-\sqrt{S_r^2-Q_L^2})/P_b$ for positive discharge. If reactive demand alone exceeds the rating there is no real solution at unity inverter power factor. If the bound exceeds one, even the entire battery is insufficient.

### Estimate the change in losses

For balanced phases, $I=S_f/(\sqrt{3}V)$ using line-to-line kV and kVA. Conductor losses in kW are $3I^2R/1000$. With fixed reactive load, changing the allocation from zero to one saves $R(2P_LP_b-P_b^2)/(1000V^2)$ kW at fixed voltage. At 4.16 kV and 0.2 Ω this is about 3.90 kW for the two examples.

## Go deeper

### Recover the nonlinear voltage equation

Use MW, Mvar, line-to-line kV and per-phase ohms. Let $w$ be receiving voltage squared. With branch real and reactive powers $P,Q$, expansion of the series-impedance phasor relation gives $V_s^2=w+2(RP+XQ)+(R^2+X^2)(P^2+Q^2)/w$. Multiply by $w$ and solve the quadratic. Track the higher-voltage root connected to the no-load state. A negative discriminant rules out this two-bus steady solution.

### Allocate real and reactive support jointly

At 1,050 kW branch demand and 1,100 kVA rating, reactive headroom is $\sqrt{1100^2-1050^2}=327.87$ kvar. A 400 kvar load would need at least 72.13 kvar of local compensation. A 160 kVA inverter delivering 150 kW has at most 55.68 kvar on a circular capability curve. Increasing converter kVA or reducing reactive demand elsewhere becomes necessary under these assumptions.

### Test a different network topology

Close a parallel route in a power-flow model and repeat the experiment. Parallel impedances now determine the split, so a 150 kW downstream injection need not relieve the targeted branch by 150 kW. Record the finite difference in each line flow per kW injected at the chosen bus, then repeat after an outage changes the topology. A location robust to both cases may differ from the best normal-state bus.

## Battery beside the source

The utility meter is upstream of both connections. A 150 kW store discharges at the source bus while 1,200 kW crosses a branch rated at 1,100 kVA. Use unity power factor and neglect line impedance.

- Plant real demand  $P_L=1200\,\text{kW}$
- Fraction of battery power at plant  $f=0$
- Total AC discharge  $P_b=150\,\text{kW}$
- Branch apparent power limit  $S_r=1100\,\text{kVA}$
- Plant reactive demand  $Q_L=0\,\text{kvar}$
- Per-phase resistance  $R=0\,\text{Ω}$
- Per-phase reactance  $X=0\,\text{Ω}$

### Plant-side injection

A fleet can split the discharge. Zero places all power at the source bus and unity puts it at the user.

$$
P_d=f\cdot P_b
$$

$$
P_d\approx 0\times 150
$$

$$
P_d\approx 0\,\text{kW}
$$

### Receiving real power

Power delivered through the constrained line must meet the plant load remaining after local discharge.

$$
P_f=P_L-P_d
$$

$$
P_f\approx 1200-0
$$

$$
P_f\approx 1200\,\text{kW}
$$

### Receiving apparent power

The inverter operates at unity power factor, so the branch still carries all load vars.

$$
S_f=\sqrt{{P_f}^{2}+{Q_L}^{2}}
$$

$$
S_f\approx \sqrt{{1200}^{2}+{0}^{2}}
$$

$$
S_f\approx 1200\,\text{kVA}
$$

### Nominal-voltage line current

Use balanced three-phase loading and 4.16 kV line-to-line as the first current estimate.

$$
I=\frac{S_f}{\sqrt{3}\cdot 4.16}
$$

$$
I\approx \frac{1200}{\sqrt{3}\times 4.16}
$$

$$
I\approx 166.54335\,\text{A}
$$

### Estimated conductor loss

Add the ohmic loss of all three phases and convert W to kW.

$$
P_l=\frac{3\cdot {I}^{2}\cdot R}{1000}
$$

$$
P_l\approx \frac{3\times {166.54335}^{2}\times 0}{1000}
$$

$$
P_l\approx 0\,\text{kW}
$$

### Grid real import

Both storage locations offset imports at the upstream meter. Include losses once.

$$
P_g=P_L-P_b+P_l
$$

$$
P_g\approx 1200-150+0
$$

$$
P_g\approx 1050\,\text{kW}
$$

### Estimated plant voltage

Use the in-phase voltage drop at nominal voltage. Convert branch powers in kW and kvar to MW and Mvar.

$$
V_u=4.16-\frac{R\cdot P_f+X\cdot Q_L}{1000\cdot 4.16}
$$

$$
V_u\approx 4.16-\frac{0\times 1200+0\times 0}{1000\times 4.16}
$$

$$
V_u\approx 4.16\,\text{kV}
$$

### Branch loading

Compare load-side apparent power with the illustrative limit defined at that bus.

$$
u=\frac{100\cdot S_f}{S_r}
$$

$$
u\approx \frac{100\times 1200}{1100}
$$

$$
u\approx 109.09091\,\text{\%}
$$

### Branch headroom

Positive means spare receiving-end capacity. A negative margin requires a change in network loading.

$$
M=S_r-S_f
$$

$$
M\approx 1100-1200
$$

$$
M\approx -100\,\text{kVA}
$$

The grid meter reads 1,050 kW but branch loading reaches 109.09%. The entire process demand still crosses the line. Reject this placement as a solution to the branch constraint.

## Battery beside the load

Move the same discharge to the plant bus. Keep the plant load, grid-meter position and branch capacity unchanged.

- Plant real demand  $P_L=1200\,\text{kW}$
- Fraction of battery power at plant  $f=1$
- Total AC discharge  $P_b=150\,\text{kW}$
- Branch apparent power limit  $S_r=1100\,\text{kVA}$
- Plant reactive demand  $Q_L=0\,\text{kvar}$
- Per-phase resistance  $R=0\,\text{Ω}$
- Per-phase reactance  $X=0\,\text{Ω}$

### Plant-side injection

A fleet can split the discharge. Zero places all power at the source bus and unity puts it at the user.

$$
P_d=f\cdot P_b
$$

$$
P_d\approx 1\times 150
$$

$$
P_d\approx 150\,\text{kW}
$$

### Receiving real power

Power delivered through the constrained line must meet the plant load remaining after local discharge.

$$
P_f=P_L-P_d
$$

$$
P_f\approx 1200-150
$$

$$
P_f\approx 1050\,\text{kW}
$$

### Receiving apparent power

The inverter operates at unity power factor, so the branch still carries all load vars.

$$
S_f=\sqrt{{P_f}^{2}+{Q_L}^{2}}
$$

$$
S_f\approx \sqrt{{1050}^{2}+{0}^{2}}
$$

$$
S_f\approx 1050\,\text{kVA}
$$

### Nominal-voltage line current

Use balanced three-phase loading and 4.16 kV line-to-line as the first current estimate.

$$
I=\frac{S_f}{\sqrt{3}\cdot 4.16}
$$

$$
I\approx \frac{1050}{\sqrt{3}\times 4.16}
$$

$$
I\approx 145.72543\,\text{A}
$$

### Estimated conductor loss

Add the ohmic loss of all three phases and convert W to kW.

$$
P_l=\frac{3\cdot {I}^{2}\cdot R}{1000}
$$

$$
P_l\approx \frac{3\times {145.72543}^{2}\times 0}{1000}
$$

$$
P_l\approx 0\,\text{kW}
$$

### Grid real import

Both storage locations offset imports at the upstream meter. Include losses once.

$$
P_g=P_L-P_b+P_l
$$

$$
P_g\approx 1200-150+0
$$

$$
P_g\approx 1050\,\text{kW}
$$

### Estimated plant voltage

Use the in-phase voltage drop at nominal voltage. Convert branch powers in kW and kvar to MW and Mvar.

$$
V_u=4.16-\frac{R\cdot P_f+X\cdot Q_L}{1000\cdot 4.16}
$$

$$
V_u\approx 4.16-\frac{0\times 1050+0\times 0}{1000\times 4.16}
$$

$$
V_u\approx 4.16\,\text{kV}
$$

### Branch loading

Compare load-side apparent power with the illustrative limit defined at that bus.

$$
u=\frac{100\cdot S_f}{S_r}
$$

$$
u\approx \frac{100\times 1050}{1100}
$$

$$
u\approx 95.454545\,\text{\%}
$$

### Branch headroom

Positive means spare receiving-end capacity. A negative margin requires a change in network loading.

$$
M=S_r-S_f
$$

$$
M\approx 1100-1050
$$

$$
M\approx 50\,\text{kVA}
$$

Grid import remains 1,050 kW while branch loading falls to 95.45%. The 50 kVA margin passes this simplified test. Before selecting the bus, check reactive demand, voltage, the charging interval and battery fire safety at that location.

## Lab

Move an identical battery across a bottleneck. Trace grid import, branch flow and receiving voltage, then repeat with a reactive load and line losses.

Branch loading must stay at or below 100% on the local apparent power base.

A siting recommendation that identifies the binding branch and the cost of additional losses.

## Plant Reality

### The grid meter falls, but the branch stays overloaded

A plant draws 1,200 kW through a 1,100 kVA branch. A battery discharges 150 kW and the utility meter drops to 1,050 kW. Has the branch been relieved? On the one-line diagram, draw a boundary across the constrained branch. Only a source on the load side supplies part of the plant demand without using that branch.

### Physical mechanism

With the battery upstream, all 1,200 kW still crosses the branch. With it downstream, 1,050 kW crosses. Both arrangements give the same grid import if losses are neglected. Now extend the worked cases by holding plant demand at 400 kvar and the battery at unity power factor. The battery offsets real power while the branch continues to carry the full reactive component.

### How much relief is actually required?

#### 1. Check the downstream case against the apparent-power limit

$$S_b=\sqrt{P_b^2+Q_b^2}$$

$$\sqrt{1050^2+400^2}$$

$$S_b=1123.61\ \mathrm{kVA}$$

#### 2. Find the real-power ceiling at the measured reactive load

$$P_{\max}=\sqrt{S_{\rm lim}^2-Q_b^2}$$

$$\sqrt{1100^2-400^2}$$

$$P_{\max}=1024.70\ \mathrm{kW}$$

#### 3. Calculate the minimum local discharge at unchanged load

$$P_{\rm local,min}=P_L-P_{\max}$$

$$1200-1024.70$$

$$P_{\rm local,min}=175.30\ \mathrm{kW}$$

#### 4. Translate the downstream case into balanced line current

$$I_b=\frac{S_b}{\sqrt3 V_{LL}}$$

$$\frac{1123.61}{\sqrt3(4.16)}$$

$$I_b=155.94\ \mathrm A$$

### What to measure

Align branch and utility kW, branch kvar, line voltage, each phase current and the battery’s measured AC output over the same interval. Check breaker positions and meter direction. If grid import falls by 150 kW while branch kW barely changes at steady load, trace the tie point. If both fall yet current remains high, examine reactive flow, low voltage and phase imbalance.

### Operating decision

The downstream installation still needs about 25.3 kW more relief at fixed kvar, before operating margin. Alternatively, at 1,050 kW the magnitude of branch reactive flow must fall to 327.87 kvar or less. That requires about 72.1 kvar of local support. Check the inverter’s simultaneous kW and kvar rating, voltage limits and feeder losses before taking credit. A 150 kVA inverter at 150 kW has no such headroom. Do not recommend a location until its battery fire-safety review is complete.

## Check your reasoning

### How much of a 150 kW fleet must be downstream?

The plant uses 1,200 kW at unity power factor and the branch permits 1,100 kVA.

Reduce receiving power by at least 100 kW. Divide by the available 150 kW to get two thirds of total output. If the controller allows only 5% increments, round up to 70%. The resulting 1,095 kW leaves just 5 kVA of headroom.

### Does the branch still pass?

Case B gains a 400 kvar inductive load with real demand unchanged.

Calculate the apparent demand as the square root of 1,050² + 400², or 1,123.61 kVA. This exceeds the limit by 23.61 kVA even before voltage effects. Retest with a reactive-capable inverter or separate compensation.

### Can one hour of charging restore the store?

At night the plant draws 980 kW at unity power factor. The store needs 180 kWh of AC input.

The remaining branch capability is 1,100 − 980 = 120 kW. One hour supplies at most 120 kWh, leaving 60 kWh. Reserve at least 1.5 hours at that rate, subject to charger and voltage constraints.

### Does a half split keep the branch inside its rating?

Start from case A. Set Plant real demand = 1180 kW, Fraction of battery power at plant = 0.5. Branch loading must stay at or below 100% on the local apparent power base.

### Plant-side injection

A fleet can split the discharge. Zero places all power at the source bus and unity puts it at the user.

$$
P_d=f\cdot P_b
$$

$$
P_d\approx 0.5\times 150
$$

$$
P_d\approx 75\,\text{kW}
$$

### Receiving real power

Power delivered through the constrained line must meet the plant load remaining after local discharge.

$$
P_f=P_L-P_d
$$

$$
P_f\approx 1180-75
$$

$$
P_f\approx 1105\,\text{kW}
$$

### Receiving apparent power

The inverter operates at unity power factor, so the branch still carries all load vars.

$$
S_f=\sqrt{{P_f}^{2}+{Q_L}^{2}}
$$

$$
S_f\approx \sqrt{{1105}^{2}+{0}^{2}}
$$

$$
S_f\approx 1105\,\text{kVA}
$$

### Nominal-voltage line current

Use balanced three-phase loading and 4.16 kV line-to-line as the first current estimate.

$$
I=\frac{S_f}{\sqrt{3}\cdot 4.16}
$$

$$
I\approx \frac{1105}{\sqrt{3}\times 4.16}
$$

$$
I\approx 153.35867\,\text{A}
$$

### Estimated conductor loss

Add the ohmic loss of all three phases and convert W to kW.

$$
P_l=\frac{3\cdot {I}^{2}\cdot R}{1000}
$$

$$
P_l\approx \frac{3\times {153.35867}^{2}\times 0}{1000}
$$

$$
P_l\approx 0\,\text{kW}
$$

### Grid real import

Both storage locations offset imports at the upstream meter. Include losses once.

$$
P_g=P_L-P_b+P_l
$$

$$
P_g\approx 1180-150+0
$$

$$
P_g\approx 1030\,\text{kW}
$$

### Branch loading

Compare load-side apparent power with the illustrative limit defined at that bus.

$$
u=\frac{100\cdot S_f}{S_r}
$$

$$
u\approx \frac{100\times 1105}{1100}
$$

$$
u\approx 100.45455\,\text{\%}
$$

### Branch headroom

Positive means spare receiving-end capacity. A negative margin requires a change in network loading.

$$
M=S_r-S_f
$$

$$
M\approx 1100-1105
$$

$$
M\approx -5\,\text{kVA}
$$

Branch loading = 100.455 %. Branch headroom = -5 kVA. Grid real import = 1030 kW. The selected test fails. A half split puts only 75 kW at the load. Another 5 kW must move downstream to remove the unity-power-factor excess.

### Can the battery remove the reactive burden from the feeder?

Start from case B. Set Plant real demand = 1220 kW, Fraction of battery power at plant = 0.9, Plant reactive demand = 250 kvar. Branch loading must stay at or below 100% on the local apparent power base.

### Plant-side injection

A fleet can split the discharge. Zero places all power at the source bus and unity puts it at the user.

$$
P_d=f\cdot P_b
$$

$$
P_d\approx 0.9\times 150
$$

$$
P_d\approx 135\,\text{kW}
$$

### Receiving real power

Power delivered through the constrained line must meet the plant load remaining after local discharge.

$$
P_f=P_L-P_d
$$

$$
P_f\approx 1220-135
$$

$$
P_f\approx 1085\,\text{kW}
$$

### Receiving apparent power

The inverter operates at unity power factor, so the branch still carries all load vars.

$$
S_f=\sqrt{{P_f}^{2}+{Q_L}^{2}}
$$

$$
S_f\approx \sqrt{{1085}^{2}+{250}^{2}}
$$

$$
S_f\approx 1113.4294\,\text{kVA}
$$

### Nominal-voltage line current

Use balanced three-phase loading and 4.16 kV line-to-line as the first current estimate.

$$
I=\frac{S_f}{\sqrt{3}\cdot 4.16}
$$

$$
I\approx \frac{1113.4294}{\sqrt{3}\times 4.16}
$$

$$
I\approx 154.52855\,\text{A}
$$

### Estimated conductor loss

Add the ohmic loss of all three phases and convert W to kW.

$$
P_l=\frac{3\cdot {I}^{2}\cdot R}{1000}
$$

$$
P_l\approx \frac{3\times {154.52855}^{2}\times 0}{1000}
$$

$$
P_l\approx 0\,\text{kW}
$$

### Grid real import

Both storage locations offset imports at the upstream meter. Include losses once.

$$
P_g=P_L-P_b+P_l
$$

$$
P_g\approx 1220-150+0
$$

$$
P_g\approx 1070\,\text{kW}
$$

### Branch loading

Compare load-side apparent power with the illustrative limit defined at that bus.

$$
u=\frac{100\cdot S_f}{S_r}
$$

$$
u\approx \frac{100\times 1113.4294}{1100}
$$

$$
u\approx 101.22085\,\text{\%}
$$

### Branch headroom

Positive means spare receiving-end capacity. A negative margin requires a change in network loading.

$$
M=S_r-S_f
$$

$$
M\approx 1100-1113.4294
$$

$$
M\approx -13.429387\,\text{kVA}
$$

Branch loading = 101.221 %. Branch headroom = -13.4294 kVA. Grid real import = 1070 kW. The selected test fails. Real import stays below 1,100 kW while reactive demand lifts the local apparent load above its rating.

**Pitfall** · Subtract every behind-meter discharge from every downstream flow.

Only injections behind the specific branch reduce its receiving demand in the radial model.

**Pitfall** · Equate 1,100 kVA with a fixed 1,100 kW allowance.

Real capacity depends on reactive demand. Check current at actual voltage separately.

## Practice 1

1.1 · Use case A with Plant real demand set to 900 kW. Keep the other inputs fixed. Find Branch loading (%).

1.2 · Use case A with Plant real demand set to 1040 kW. Keep the other inputs fixed. Find Branch loading (%).

1.3 · Use case A with Plant real demand set to 1210 kW. Keep the other inputs fixed. Find Branch loading (%).

1.4 · Use case A with Plant real demand set to 1360 kW. Keep the other inputs fixed. Find Branch loading (%).

1.5 · Use case A with Plant real demand set to 1500 kW. Keep the other inputs fixed. Find Branch loading (%).

## Practice 2

2.1 · Use case B with Fraction of battery power at plant set to 0.05. Keep the other inputs fixed. Find Receiving real power (kW).

2.2 · Use case B with Fraction of battery power at plant set to 0.25. Keep the other inputs fixed. Find Receiving real power (kW).

2.3 · Use case B with Fraction of battery power at plant set to 0.5. Keep the other inputs fixed. Find Receiving real power (kW).

2.4 · Use case B with Fraction of battery power at plant set to 0.75. Keep the other inputs fixed. Find Receiving real power (kW).

2.5 · Use case B with Fraction of battery power at plant set to 0.95. Keep the other inputs fixed. Find Receiving real power (kW).

## Knowledge check

1. What explains equal grid import in the lossless two-case comparison?

- A. The feeder has unlimited capacity.
- B. The branch current is identical.
- C. Both inverters export reactive power.
- D. Both sites lie downstream of the same grid meter.

2. What remains unchanged when a unity-power-factor inverter offsets motor demand?

- A. Reactive demand at the load bus.
- B. Branch current under all loads.
- C. Receiving real power.
- D. The current-squared losses.

3. Which measurement best confirms relief of the constrained branch?

- A. Site energy purchased last year.
- B. Battery inverter DC voltage alone.
- C. Monthly production volume.
- D. Three-phase current and voltage on the branch.

4. When is the radial one-for-one displacement assumption least reliable?

- A. The inverter injects real power downstream on one radial path.
- B. The source meter is accurate.
- C. Two parallel paths feed the plant bus.
- D. The line is lossless and radial.

5. Given Plant real demand = 1190 kW, Plant-side injection = 35 kW, find Receiving real power.

- A. 1225 kW
- B. 1155 kW
- C. 1189 kW
- D. -34 kW

6. Given Plant real demand = 1080 kW, Total AC discharge = 90 kW, Estimated conductor loss = 0 kW, find Grid real import.

- A. 990 kW
- B. 1170 kW
- C. 1079 kW
- D. -89 kW

7. Given Receiving apparent power = 1117.742032 kVA, Branch apparent power limit = 1400 kVA, find Branch loading.

- A. 72.58065 %
- B. 46.0949 %
- C. 79.83872 %
- D. 138.2847 %

8. Given Branch apparent power limit = 975 kVA, Receiving apparent power = 941 kVA, find Branch headroom.

- A. 974 kVA
- B. 34 kVA
- C. 19.62991 kVA
- D. -940 kVA

## Research extension

Recreate the radial branch in an AC power-flow program. Sweep demand, reactive load and allocation. Map every point where the nominal-voltage screen passes but the AC current limit fails. Repeat with one alternate supply path and explain the changed ranking.

## References

- [EPRI OpenDSS power-flow models](https://opendss.epri.com/PowerFlow.html)
- [USAID Energy Storage Decision Guide for Policymakers](https://docs.nlr.gov/docs/fy21osti/78815.pdf)

# EST17 · Microgrids and outage resilience

## What happens when an outage begins before scheduled recharge?

- Distinguish energy availability, AC power and island-forming capability.
- Compute critical energy unserved from two chronological net-load blocks.
- Identify the minimum recharge opportunity needed before separation.
- Challenge a resilience claim against outage timing, solar uncertainty and auxiliary demand.

## Draw the island around the loads that must survive

A refrigeration compressor keeps product within specification, but it depends on a condenser fan, lubricant pump, controller and instrumentation. A list of compressor nameplates leaves several necessary loads outside the boundary. Trace each service from incoming supply through the switching point to the last device required for useful operation.

Separate electrical continuity from process continuity. A cold room may tolerate a short compressor interruption because its thermal inventory buffers the load. A control system may tolerate almost none. Record load, permitted interruption, minimum restart power and recovery sequence for each service before combining them into a critical bus.

![EST17 · Microgrids and outage resilience](EST17_equipment.svg)

Only the interval before isolation can recharge the battery from the grid. Confirm island capability. Maintain voltage and frequency in the assumed island. Check instantaneous output as well as energy. Supply priority loads after isolation. Count solar production only during the specified hours.

## A source must establish voltage and frequency

A grid-following inverter normally controls its injection relative to an existing voltage waveform. Isolated operation requires a source capable of establishing the island’s voltage and frequency and managing power imbalance. A grid-forming converter can be part of that design, subject to current limits, controls and the rest of the electrical system.

A seamless transition begins on an energized bus. Black start begins with a dead bus and requires an available power path for controls and auxiliaries before large loads return. This calculation assumes the transition succeeds. Separate engineering studies must establish whether the plant can actually support the proposed mode.

The microgrid must be disconnected from the utility before it runs as an island. An energized island that is still connected can feed power back into a line that utility workers believe is dead. The isolating device must be open, and qualified electrical staff must verify that it is open. Reconnection must follow a procedure approved by the utility. This energy calculation does not check any of these steps.

![EST17 · Microgrids and outage resilience](EST17_detail.svg)

A shorter warning can exhaust the energy above reserve before the critical service interval ends.

## Treat precharge as a physical process

The beginning of an outage is an operating state rather than a convenient starting percentage. A plant using the battery for peak shaving may reach the evening with little reserve. A scheduled recharge needs time, available feeder capacity and a working converter. A failure halfway through the schedule leaves the remainder of that purchase unavailable.

The teaching case starts with 300 kWh and charges at a constant rate for a variable lead time. Charging losses reduce the gain in internal inventory. A protected energy floor is then withheld before conversion to useful AC energy. Keeping the reserve inside the storage boundary prevents a second deduction of conversion losses.

![EST17 · Microgrids and outage resilience](EST17_study.svg)

Vary Recharge before outage with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. Longer warning increases the energy margin and reduces unserved energy. Four hours of charging leave only 3.2 kWh above the requirement.

## Reduce the load before integrating the deficit

During the first hour, available solar reduces the battery’s real-power obligation. Once that support disappears the converter must meet the entire critical load. The outage therefore has two distinct tests. The discharge path must carry the largest instantaneous requirement, and the inventory must support the integral of every requirement.

An oversized energy store cannot force more current through a limited converter. An oversized converter can drain a small energy store quickly. The reduced calculation counts the power-limited opportunity in each interval before comparing its sum with available energy. This works because there is no in-island charging and every retained kilowatt-hour serves the same priority.

![Why four hours of service require 620 kWh](EST17_principle.svg)

**Figure 4 · Why four hours of service require 620 kWh.** Solar supplies 100 kW of the 180 kW critical load during hour one. The battery supplies 80 kWh then 540 kWh over the next three hours. The 220 kW converter has 40 kW to spare after solar disappears.

## Report when the first service fails

Two outages with equal missing energy can affect production very differently. One may create a short deficiency at the start of a batch and another may remove the last hour of refrigeration. Keep a chronological event log that locates the first interval of shedding, the affected service and the recovery state.

Repeat the analysis over possible outage start times using the corresponding solar and battery histories. Here only the precharge duration changes between the two examples. A real change in clock time usually changes solar availability too. Separate those influences before assigning a cause to the result.

![Locate the first loss of service](EST17_decision.svg)

**Figure 5 · Locate the first loss of service.** Start with usable AC energy after preserving the 100 kWh internal reserve. In case B the battery still has 164.15 kWh after the solar hour. At 180 kW that lasts another 0.912 h. A larger inverter alone would not extend service.

![Operating map · Energy margin](EST17_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Recharge before outage and vertically for Critical load. Both energy above reserve and post-sunset power must cover the critical load. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

A prepared microgrid separates seamlessly, supports grid-forming operation and supplies stable net solar for exactly one hour. All critical auxiliaries are in the demand. The outage uses a fixed solar profile relative to separation to isolate precharge timing. Analyze isolation from the utility, transition, black start, reactive support and protection separately.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $t_c$ | Recharge before outage | h | lead |
| $P_c$ | Critical load | kW | critical |
| $T$ | Outage duration | h | hours |
| $P_s$ | First-hour solar power | kW | solar |
| $P_i$ | AC charger draw | kW | charger |
| $P_m$ | AC discharge limit | kW | ceiling |
| $E_r$ | Protected reserve | kWh | floor |
| $E_0$ | Inventory at separation | kWh | initial |
| $E_a$ | AC energy above reserve | kWh | usable |
| $P_1$ | First-hour net load | kW | first |
| $E_d$ | Required battery delivery | kWh | required |
| $M_E$ | Energy margin | kWh | margin |
| $M_P$ | Power margin after sunset | kW | powergap |
| $E_p$ | Power-limited opportunity | kWh | possible |
| $E_u$ | Critical energy unserved | kWh | unmet |
| $E_n$ | Required initial inventory | kWh | startneed |

The outage starts with an energy inventory in kWh. Convert the first hour of net demand to kWh before adding the remaining load-hours.

$$
E_0=300+0.95\cdot P_i\cdot t_c
$$

The store starts with 300 kWh. Charge efficiency is 95%. Even the largest charging schedule remains within a 900 kWh installed energy rating.

$$
E_a=0.95\cdot \left(E_0-E_r\right)
$$

Keep the specified internal reserve untouched and apply discharge efficiency once.

$$
P_1=P_c-P_s
$$

Solar contributes for one hour after isolation. The permitted solar range stays below critical load.

$$
E_d=P_1\cdot 1+P_c\cdot \left(T-1\right)
$$

Take full demand after the first hour. Both time blocks are measured in hours.

$$
M_E=E_a-E_d
$$

A positive result clears only the energy test. The converter may still fail the power test.

$$
M_P=P_m-P_c
$$

The solar-free block sets the highest net demand. Negative headroom means a power shortfall.

$$
E_p=\min\left(P_1,P_m\right)\cdot 1+\min\left(P_c,P_m\right)\cdot \left(T-1\right)
$$

Cap each hourly discharge separately before summing energy the inverter could pass.

$$
E_u=E_d-\min\left(E_a,E_p\right)
$$

Serve the load in time order up to inverter and energy limits. No recharge occurs while islanded.

$$
E_n=E_r+\frac{E_d}{0.95}
$$

This is the internal inventory needed at separation if inverter power is adequate. Check against the 900 kWh rating.

## Derivation

### Invert the charging balance

For a constant AC charge $P_i$ over $t_c$, inventory is $E_0=300+0.95P_i t_c$. To supply AC energy $E_d$, the inventory requirement is $E_r+E_d/0.95$. Equating them gives $t_c=(E_r+E_d/0.95-300)/(0.95P_i)$. Floor negative times at zero. The example requires 3.9705 h, so half an hour cannot suffice.

### Separate converter and inventory penalties

Let $E_p$ be the sum of each net load capped by converter power and integrated over the interval. Then $E_u=E_d-\min(E_p,E_a)=(E_d-E_p)+\max(0,E_p-E_a)$. The first penalty occurs even with infinite inventory. The second measures additional shortfall after the power constraint. Adding the raw energy deficit to the raw converter deficit would double count some losses.

### Locate exhaustion within a block

If both power tests pass, the first hour needs $P_1$ times one hour. When $E_a$ exceeds that energy, available full-service time in hours is $1+(E_a-P_1\times1)/P_c$, capped at the outage length. Case B supplies 80 kWh in the first hour and 164.15 kWh thereafter. Full service ends at about 1.912 h. If the battery cannot finish the first block, use $E_a/P_1$ instead.

## Go deeper

### Quantify sensitivity to the weather

The four-hour AC demand is 720 kWh before solar. Case A has 623.2 kWh of AC inventory, so the first hour must supply at least 96.8 kWh of solar. A 20% error against the assumed 100 kW leaves only 80 kWh and creates 16.8 kWh of unmet energy. Use measured solar and outage start times jointly when weather also affects outage risk.

### Prioritize loads explicitly

Split the 180 kW demand into a continuous 120 kW priority load and a 60 kW deferrable load. Over four hours the priority service needs 480 kWh less 100 kWh of solar. Even if the whole deferrable load is shed, case B lacks 135.85 kWh. Record this residual before assigning economic value to load shedding.

### Recover the state after restoration

If the store ends at its reserve, restoring 756 kWh from 100 kWh requires 656 kWh internally and 690.53 kWh of AC purchases. At 120 kW the charger needs 5.75 hours, longer if grid headroom is restricted. A second outage after two hours would find only 328 kWh internally. Simulating independent outages from a full store misses that dependency.

## Outage after recharge

A 120 kW charger operates for four hours before isolation. Serve a 180 kW critical bus over the next four hours, with 100 kW of solar during the first hour.

- Recharge before outage  $t_c=4\,\text{h}$
- Critical load  $P_c=180\,\text{kW}$
- Outage duration  $T=4\,\text{h}$
- First-hour solar power  $P_s=100\,\text{kW}$
- AC charger draw  $P_i=120\,\text{kW}$
- AC discharge limit  $P_m=220\,\text{kW}$
- Protected reserve  $E_r=100\,\text{kWh}$

### Inventory at separation

The store starts with 300 kWh. Charge efficiency is 95%. Even the largest charging schedule remains within a 900 kWh installed energy rating.

$$
E_0=300+0.95\cdot P_i\cdot t_c
$$

$$
E_0\approx 300+0.95\times 120\times 4
$$

$$
E_0\approx 756\,\text{kWh}
$$

### AC energy above reserve

Keep the specified internal reserve untouched and apply discharge efficiency once.

$$
E_a=0.95\cdot \left(E_0-E_r\right)
$$

$$
E_a\approx 0.95\times \left(756-100\right)
$$

$$
E_a\approx 623.2\,\text{kWh}
$$

### First-hour net load

Solar contributes for one hour after isolation. The permitted solar range stays below critical load.

$$
P_1=P_c-P_s
$$

$$
P_1\approx 180-100
$$

$$
P_1\approx 80\,\text{kW}
$$

### Required battery delivery

Take full demand after the first hour. Both time blocks are measured in hours.

$$
E_d=P_1\cdot 1+P_c\cdot \left(T-1\right)
$$

$$
E_d\approx 80\times 1+180\times \left(4-1\right)
$$

$$
E_d\approx 620\,\text{kWh}
$$

### Energy margin

A positive result clears only the energy test. The converter may still fail the power test.

$$
M_E=E_a-E_d
$$

$$
M_E\approx 623.2-620
$$

$$
M_E\approx 3.2\,\text{kWh}
$$

### Power margin after sunset

The solar-free block sets the highest net demand. Negative headroom means a power shortfall.

$$
M_P=P_m-P_c
$$

$$
M_P\approx 220-180
$$

$$
M_P\approx 40\,\text{kW}
$$

### Power-limited opportunity

Cap each hourly discharge separately before summing energy the inverter could pass.

$$
E_p=\min\left(P_1,P_m\right)\cdot 1+\min\left(P_c,P_m\right)\cdot \left(T-1\right)
$$

$$
E_p\approx \min\left(80,220\right)\times 1+\min\left(180,220\right)\times \left(4-1\right)
$$

$$
E_p\approx 620\,\text{kWh}
$$

### Critical energy unserved

Serve the load in time order up to inverter and energy limits. No recharge occurs while islanded.

$$
E_u=E_d-\min\left(E_a,E_p\right)
$$

$$
E_u\approx 620-\min\left(623.2,620\right)
$$

$$
E_u\approx 0\,\text{kWh}
$$

### Required initial inventory

This is the internal inventory needed at separation if inverter power is adequate. Check against the 900 kWh rating.

$$
E_n=E_r+\frac{E_d}{0.95}
$$

$$
E_n\approx 100+\frac{620}{0.95}
$$

$$
E_n\approx 752.63158\,\text{kWh}
$$

The store reaches 756 kWh internally. After holding 100 kWh in reserve, 623.2 kWh AC is available. The bus receives the required 620 kWh, leaving 103.37 kWh internally. The 3.2 kWh surplus passes narrowly, provided island operation is available.

## Early separation

The same outage now interrupts charging after half an hour. Keep the same solar profile relative to separation to isolate the effect of stored inventory.

- Recharge before outage  $t_c=0.5\,\text{h}$
- Critical load  $P_c=180\,\text{kW}$
- Outage duration  $T=4\,\text{h}$
- First-hour solar power  $P_s=100\,\text{kW}$
- AC charger draw  $P_i=120\,\text{kW}$
- AC discharge limit  $P_m=220\,\text{kW}$
- Protected reserve  $E_r=100\,\text{kWh}$

### Inventory at separation

The store starts with 300 kWh. Charge efficiency is 95%. Even the largest charging schedule remains within a 900 kWh installed energy rating.

$$
E_0=300+0.95\cdot P_i\cdot t_c
$$

$$
E_0\approx 300+0.95\times 120\times 0.5
$$

$$
E_0\approx 357\,\text{kWh}
$$

### AC energy above reserve

Keep the specified internal reserve untouched and apply discharge efficiency once.

$$
E_a=0.95\cdot \left(E_0-E_r\right)
$$

$$
E_a\approx 0.95\times \left(357-100\right)
$$

$$
E_a\approx 244.15\,\text{kWh}
$$

### First-hour net load

Solar contributes for one hour after isolation. The permitted solar range stays below critical load.

$$
P_1=P_c-P_s
$$

$$
P_1\approx 180-100
$$

$$
P_1\approx 80\,\text{kW}
$$

### Required battery delivery

Take full demand after the first hour. Both time blocks are measured in hours.

$$
E_d=P_1\cdot 1+P_c\cdot \left(T-1\right)
$$

$$
E_d\approx 80\times 1+180\times \left(4-1\right)
$$

$$
E_d\approx 620\,\text{kWh}
$$

### Energy margin

A positive result clears only the energy test. The converter may still fail the power test.

$$
M_E=E_a-E_d
$$

$$
M_E\approx 244.15-620
$$

$$
M_E\approx -375.85\,\text{kWh}
$$

### Power margin after sunset

The solar-free block sets the highest net demand. Negative headroom means a power shortfall.

$$
M_P=P_m-P_c
$$

$$
M_P\approx 220-180
$$

$$
M_P\approx 40\,\text{kW}
$$

### Power-limited opportunity

Cap each hourly discharge separately before summing energy the inverter could pass.

$$
E_p=\min\left(P_1,P_m\right)\cdot 1+\min\left(P_c,P_m\right)\cdot \left(T-1\right)
$$

$$
E_p\approx \min\left(80,220\right)\times 1+\min\left(180,220\right)\times \left(4-1\right)
$$

$$
E_p\approx 620\,\text{kWh}
$$

### Critical energy unserved

Serve the load in time order up to inverter and energy limits. No recharge occurs while islanded.

$$
E_u=E_d-\min\left(E_a,E_p\right)
$$

$$
E_u\approx 620-\min\left(244.15,620\right)
$$

$$
E_u\approx 375.85\,\text{kWh}
$$

### Required initial inventory

This is the internal inventory needed at separation if inverter power is adequate. Check against the 900 kWh rating.

$$
E_n=E_r+\frac{E_d}{0.95}
$$

$$
E_n\approx 100+\frac{620}{0.95}
$$

$$
E_n\approx 752.63158\,\text{kWh}
$$

Only 244.15 kWh can reach the bus. The 220 kW converter is adequate, yet 375.85 kWh goes unserved. Changing the reserve policy or adding firm backup deserves evaluation before buying a larger converter.

## Lab

Change the warning time, critical load, solar contribution and outage duration. Check power and energy independently. Explain which additional tests would establish black start and island operation.

Both energy above reserve and post-sunset power must cover the critical load.

Critical-load support time, unserved energy and assumptions requiring specialist confirmation.

## Plant Reality

### The island forms successfully and then goes dark

A microgrid transfers its 180 kW critical load without interruption. Solar generation supplies 100 kW during the first hour and then ends. The battery inverter is rated at 220 kW, yet the island loses supply before the end of hour two. A successful transfer proves only the initial transition.

### Physical mechanism

The usable energy depends on when separation occurs. With half an hour of advance charging at 120 kW and 95% charging efficiency, inventory rises from 300 to 357 kWh. The protected floor stays inside the battery, and inverter losses reduce what reaches the AC load.

### Predict the first loss of critical service

#### 1. Compute AC delivery above a 100 kWh floor

$$E_a=\eta_d(E_0-E_{\min})$$

$$0.95(357-100)$$

$$E_a=244.15\ \mathrm{kWh}$$

#### 2. Deduct the first hour’s net load

$$E_1=E_a-(P_L-P_{\rm PV})t_1$$

$$244.15-(180-100)(1)$$

$$E_1=164.15\ \mathrm{kWh}$$

#### 3. Find elapsed time to the reserve floor

$$t_f=t_1+E_1/P_L$$

$$1+164.15/180$$

$$t_f=1.912\ \mathrm h$$

### What to measure

The four-hour event requires 620 kWh, leaving 375.85 kWh unserved. Compare the first undervoltage or frequency alarm with reserve status, PV output and converter current. A trip during motor pickup at high charge requires transient evidence. Smooth depletion near 1 hour 55 minutes supports an energy shortage.

### Operating decision

Specify the minimum state at separation and the loads permitted to start together. Verify whether solar equipment can actually operate on the island. Without solar the same inventory supports only 1.36 hours. Test the no-warning and low-solar cases separately from planned islanding.

## Check your reasoning

### How long can the bus actually be supported?

The controller displays 756 kWh and the critical load is 180 kW. A report claims 4.2 hours without solar.

Hold 100 kWh in reserve, multiply 656 by 0.95 and divide 623.2 kWh by 180 kW. The result is 3.46 hours. A four-hour claim depends on another source.

### Will additional storage capacity remove the shortfall?

A replacement converter is limited to 150 kW but case A still has 623.2 kWh available.

The first hour draws 80 kW. The next three each lack 30 kW, so the power constraint leaves 90 kWh unserved. The store still has energy at disconnection. Investigate the converter or a 30 kW reduction after sunset.

### Is the original margin adequate?

A previously omitted ventilation system requires 5 kW throughout case A.

Four hours add 20 kWh to the 620 kWh request. The 623.2 kWh available leaves 16.8 kWh missing. Peak demand rises to 185 kW, within 220 kW. The failure is in energy provision.

### Does the stored reserve cover the evening even at adequate power?

Start from case A. Set Recharge before outage = 3.5 h, Critical load = 165 kW. Both energy above reserve and post-sunset power must cover the critical load.

### Inventory at separation

The store starts with 300 kWh. Charge efficiency is 95%. Even the largest charging schedule remains within a 900 kWh installed energy rating.

$$
E_0=300+0.95\cdot P_i\cdot t_c
$$

$$
E_0\approx 300+0.95\times 120\times 3.5
$$

$$
E_0\approx 699\,\text{kWh}
$$

### AC energy above reserve

Keep the specified internal reserve untouched and apply discharge efficiency once.

$$
E_a=0.95\cdot \left(E_0-E_r\right)
$$

$$
E_a\approx 0.95\times \left(699-100\right)
$$

$$
E_a\approx 569.05\,\text{kWh}
$$

### First-hour net load

Solar contributes for one hour after isolation. The permitted solar range stays below critical load.

$$
P_1=P_c-P_s
$$

$$
P_1\approx 165-100
$$

$$
P_1\approx 65\,\text{kW}
$$

### Required battery delivery

Take full demand after the first hour. Both time blocks are measured in hours.

$$
E_d=P_1\cdot 1+P_c\cdot \left(T-1\right)
$$

$$
E_d\approx 65\times 1+165\times \left(4-1\right)
$$

$$
E_d\approx 560\,\text{kWh}
$$

### Energy margin

A positive result clears only the energy test. The converter may still fail the power test.

$$
M_E=E_a-E_d
$$

$$
M_E\approx 569.05-560
$$

$$
M_E\approx 9.05\,\text{kWh}
$$

### Power margin after sunset

The solar-free block sets the highest net demand. Negative headroom means a power shortfall.

$$
M_P=P_m-P_c
$$

$$
M_P\approx 220-165
$$

$$
M_P\approx 55\,\text{kW}
$$

### Power-limited opportunity

Cap each hourly discharge separately before summing energy the inverter could pass.

$$
E_p=\min\left(P_1,P_m\right)\cdot 1+\min\left(P_c,P_m\right)\cdot \left(T-1\right)
$$

$$
E_p\approx \min\left(65,220\right)\times 1+\min\left(165,220\right)\times \left(4-1\right)
$$

$$
E_p\approx 560\,\text{kWh}
$$

### Critical energy unserved

Serve the load in time order up to inverter and energy limits. No recharge occurs while islanded.

$$
E_u=E_d-\min\left(E_a,E_p\right)
$$

$$
E_u\approx 560-\min\left(569.05,560\right)
$$

$$
E_u\approx 0\,\text{kWh}
$$

Energy margin = 9.05 kWh. Power margin after sunset = 55 kW. Critical energy unserved = 0 kWh. The selected test passes. A small positive energy margin remains. A short warning error or additional auxiliary demand could erase it.

### Can a positive energy balance hide a shortfall after sunset?

Start from case B. Set Recharge before outage = 4 h, Critical load = 140 kW, AC discharge limit = 130 kW. Both energy above reserve and post-sunset power must cover the critical load.

### Inventory at separation

The store starts with 300 kWh. Charge efficiency is 95%. Even the largest charging schedule remains within a 900 kWh installed energy rating.

$$
E_0=300+0.95\cdot P_i\cdot t_c
$$

$$
E_0\approx 300+0.95\times 120\times 4
$$

$$
E_0\approx 756\,\text{kWh}
$$

### AC energy above reserve

Keep the specified internal reserve untouched and apply discharge efficiency once.

$$
E_a=0.95\cdot \left(E_0-E_r\right)
$$

$$
E_a\approx 0.95\times \left(756-100\right)
$$

$$
E_a\approx 623.2\,\text{kWh}
$$

### First-hour net load

Solar contributes for one hour after isolation. The permitted solar range stays below critical load.

$$
P_1=P_c-P_s
$$

$$
P_1\approx 140-100
$$

$$
P_1\approx 40\,\text{kW}
$$

### Required battery delivery

Take full demand after the first hour. Both time blocks are measured in hours.

$$
E_d=P_1\cdot 1+P_c\cdot \left(T-1\right)
$$

$$
E_d\approx 40\times 1+140\times \left(4-1\right)
$$

$$
E_d\approx 460\,\text{kWh}
$$

### Energy margin

A positive result clears only the energy test. The converter may still fail the power test.

$$
M_E=E_a-E_d
$$

$$
M_E\approx 623.2-460
$$

$$
M_E\approx 163.2\,\text{kWh}
$$

### Power margin after sunset

The solar-free block sets the highest net demand. Negative headroom means a power shortfall.

$$
M_P=P_m-P_c
$$

$$
M_P\approx 130-140
$$

$$
M_P\approx -10\,\text{kW}
$$

### Power-limited opportunity

Cap each hourly discharge separately before summing energy the inverter could pass.

$$
E_p=\min\left(P_1,P_m\right)\cdot 1+\min\left(P_c,P_m\right)\cdot \left(T-1\right)
$$

$$
E_p\approx \min\left(40,130\right)\times 1+\min\left(140,130\right)\times \left(4-1\right)
$$

$$
E_p\approx 430\,\text{kWh}
$$

### Critical energy unserved

Serve the load in time order up to inverter and energy limits. No recharge occurs while islanded.

$$
E_u=E_d-\min\left(E_a,E_p\right)
$$

$$
E_u\approx 460-\min\left(623.2,430\right)
$$

$$
E_u\approx 30\,\text{kWh}
$$

Energy margin = 163.2 kWh. Power margin after sunset = -10 kW. Critical energy unserved = 30 kWh. The selected test fails. After sunset each of three hours loses 10 kW. More energy capacity cannot increase the converter ceiling.

**Pitfall** · Treat every inverter as a stand-alone source.

Verify grid formation, transition and the support equipment needed for island operation before relying on an energy model.

**Pitfall** · Begin every outage with a full battery.

Replay the preceding dispatch and charging opportunities. Report the state at the instant of separation.

## Practice 1

1.1 · Use case A with Recharge before outage set to 0 h. Keep the other inputs fixed. Find Energy margin (kWh).

1.2 · Use case A with Recharge before outage set to 1.1 h. Keep the other inputs fixed. Find Energy margin (kWh).

1.3 · Use case A with Recharge before outage set to 2 h. Keep the other inputs fixed. Find Energy margin (kWh).

1.4 · Use case A with Recharge before outage set to 2.9 h. Keep the other inputs fixed. Find Energy margin (kWh).

1.5 · Use case A with Recharge before outage set to 3.9 h. Keep the other inputs fixed. Find Energy margin (kWh).

## Practice 2

2.1 · Use case B with Critical load set to 130 kW. Keep the other inputs fixed. Find Required battery delivery (kWh).

2.2 · Use case B with Critical load set to 155 kW. Keep the other inputs fixed. Find Required battery delivery (kWh).

2.3 · Use case B with Critical load set to 185 kW. Keep the other inputs fixed. Find Required battery delivery (kWh).

2.4 · Use case B with Critical load set to 205 kW. Keep the other inputs fixed. Find Required battery delivery (kWh).

2.5 · Use case B with Critical load set to 230 kW. Keep the other inputs fixed. Find Required battery delivery (kWh).

## Knowledge check

1. Which condition is essential for sustained island operation?

- A. The inverter has an export contract.
- B. A source can establish and regulate the island waveform.
- C. The annual solar yield exceeds annual load.
- D. The battery is fully charged.

2. Why subtract the protected reserve before applying discharge efficiency?

- A. It compensates for charging losses twice.
- B. It increases the converter power rating.
- C. Reserve is a second external load.
- D. Reserve is an internal inventory commitment.

3. What can a large residual energy balance coexist with?

- A. Guaranteed black start.
- B. Unserved load from a binding power limit.
- C. Unlimited instantaneous discharge.
- D. A guaranteed seamless transfer.

4. Why is a clock-time simulation stronger than a constant solar assumption?

- A. It eliminates the need to model the inverter.
- B. It makes every start time equally favorable.
- C. It pairs prior dispatch with the solar conditions during each outage.
- D. It makes outage frequency irrelevant.

5. Given Inventory at separation = 433 kWh, Protected reserve = 80 kWh, find AC energy above reserve.

- A. -75.05 kWh
- B. 410.4 kWh
- C. 487.35 kWh
- D. 335.35 kWh

6. Given AC discharge limit = 160 kW, Critical load = 180 kW, find Power margin after sunset.

- A. -20 kW
- B. -179 kW
- C. 340 kW
- D. 159 kW

7. Given Required battery delivery = 1535 kWh, AC energy above reserve = 425.695 kWh, Power-limited opportunity = 870 kWh, find Critical energy unserved.

- A. -424.695 kWh
- B. 1960.695 kWh
- C. 1109.305 kWh
- D. 1534 kWh

8. Given Protected reserve = 200 kWh, Required battery delivery = 1155 kWh, find Required initial inventory.

- A. 1415.789 kWh
- B. 1216.789 kWh
- C. 1297.25 kWh
- D. -1015.789 kWh

## Research extension

Use an hourly critical-load and solar trace. Start a four-hour outage at every feasible hour using the pre-event inventory from normal dispatch. Report the worst full-service duration and the fraction of starts with no shortfall. Repeat with solar unavailable and distinguish equal weighting of starts from a probability forecast.

## References

- [US Department of Energy microgrid controller performance specifications](https://www.energy.gov/sites/default/files/2024-01/28-01-2020_doe-voe-microgrids-for-resiliency-compendium-report-2_0.pdf)
- [REopt Web Tool User Manual on outage and resilience inputs](https://reopt.nlr.gov/tool/reopt-user-manual.pdf)

# EST18 · Reliability and failure scenarios

## Can one failed auxiliary disable both redundant stores?

- Distinguish installed redundancy from independently available service paths.
- Partition an overlapping outage into exclusive operating states.
- Reconcile requested, served and unserved energy over a repair window.
- Identify the evidence needed to turn a stress test into an annual risk metric.

## Start with the service the plant would lose

A large cold store has two battery trains. Each includes cells, a converter and its own disconnecting equipment. A capacity schedule shows enough power in either train to support the essential bus. The refrigeration process, however, receives power only if an entire path works from stored energy to the load.

Begin with a success statement that can be disproved. Here the load must receive 450 kW continuously for six hours. The word continuously matters. Two hours at reduced power followed by four hours at full power fails that statement, even when much of the installed energy remains unused.

![EST18 · Reliability and failure scenarios](EST18_equipment.svg)

Each train has its own conversion path. The surviving train can meet demand only if it remains enabled. A shared loss of controls or cooling can disable both trains during a repair. The bridge covers only its rated power. Record unsupplied energy until service is restored.

## Trace the common services backwards

Follow each discharge path through the converter, controls, communications, switchgear and thermal management. A pump may have a standby motor but still depend on a single supply panel or heat rejection loop. A duplicated train can therefore inherit a failure from equipment that rarely appears on the simplified power diagram.

Model the shared function explicitly. A common support loss is one event affecting both paths. A common cause can also disable physically separate units, as when both rely on the same defective control logic. Separate these mechanisms because installing a second pump addresses only some of them.

![EST18 · Reliability and failure scenarios](EST18_detail.svg)

Two 500 kW paths still lose 700 kWh of service if their common supply fails for two hours.

## Make the timing of overlap explicit

Suppose one converter fails at the same time as the common cooling loop. During the overlap both storage trains are unavailable. A bridge supply independent of that cooling service supports a limited group of loads. Once cooling returns, the surviving train can resume duty even while the first converter remains under repair.

Divide the event whenever the set of available components changes. The teaching case contains two such states and does not count the overlap twice. If the bridge can continue after recovery, the dispatch and energy account must change. Explicit retirement of the bridge here isolates the value of its initial service.

![EST18 · Reliability and failure scenarios](EST18_study.svg)

Vary Common support outage with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. Every hour without shared support adds 350 kWh of unserved energy. The fraction served falls from 100% with no interruption to 48.15% with four hours of lost support.

## Test power, inventory and readiness separately

Check whether the survivor can supply the required instantaneous demand after the support service returns. Then integrate that demand over the available interval and compare it with the survivor’s net AC energy budget. That budget already includes conversion losses and protected reserves. Additional efficiency deductions would understate the remaining capability.

The model assumes complete power restoration as soon as support returns. Real equipment may need diagnostics, a controlled restart or confirmation of stable conditions. Represent verified restoration delays as further intervals. A nominally healthy converter can remain unable to deliver during these intervals.

![One shared service can disable both trains](EST18_principle.svg)

**Figure 4 · One shared service can disable both trains.** Train 1 is under repair throughout. Train 2 has a 500 kW rating and 3,000 kWh of usable inventory. When shared support fails, that inventory is inaccessible. Only the separately supported 100 kW bridge can run.

## Translate conditional consequences into evidence

Energy unserved measures the integral of the missing service. It helps compare contingencies with different durations, but a control system that tolerates no interruption may reject both a brief dropout and a long outage. Keep a separate record of first loss, longest interruption and process restart requirements.

A failure register should name the initiating event, dependent equipment, surviving service, duration basis, unresolved assumptions and the proposed verification test. Historical records or defensible component data are needed before assigning probabilities. Evaluate what happens under each scenario even when those probabilities remain unknown.

![Read the shortfall as a missing area](EST18_decision.svg)

**Figure 5 · Read the shortfall as a missing area.** Each column is one hour of the six-hour repair. The first two columns in B lack 350 kWh each. Later operation meets the current load but cannot retroactively supply the missed service. This is the consequence of one scenario, without a probability weighting.

![Operating map · Unserved energy](EST18_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Common support outage and vertically for Essential demand. Require zero unsupplied energy for the entire repair interval. Only zero hours of shared outage and demand no greater than 500 kW pass. The green line at the left marks these points. All positive shared outage durations miss service.

## Scope

One specified event removes train A for the full horizon. Train B depends on the common service until it returns. The bridge has independent energy for the entire shared outage and retires immediately afterwards. This deterministic stress test gives conditional consequences, not event frequencies or expected annual losses.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $t_s$ | Common support outage | h | shared |
| $P_L$ | Essential demand | kW | demand |
| $T$ | Train repair window | h | repair |
| $P_t$ | Net power per train | kW | train |
| $P_b$ | Independent bridge power | kW | bridge |
| $E_t$ | Surviving train AC budget | kWh | stock |
| $M_n$ | Healthy power margin | kW | normal |
| $M_f$ | Single-train power margin | kW | residual |
| $t_a$ | Survivor operating time | h | window |
| $E_b$ | Bridge delivery | kWh | bridgeuse |
| $E_s$ | Common outage shortfall | kWh | common |
| $E_a$ | Survivor delivery | kWh | served |
| $E_f$ | Later shortfall | kWh | later |
| $E_u$ | Unserved energy | kWh | unmet |
| $E_r$ | Total service requested | kWh | exposure |
| $F$ | Demand served | % | fraction |

Multiply the uncovered kW by the duration of each distinct failure interval in hours. Sum kWh only over non-overlapping periods.

$$
M_n=2\cdot P_t-P_L
$$

Both discharge paths can serve the load in the healthy state. Exclude temporary bridge power.

$$
M_f=P_t-P_L
$$

Compare one converter with the full essential demand after the shared service returns.

$$
t_a=T-t_s
$$

Repair and shared-service downtime start together. One train can recover after the common outage.

$$
E_b=P_b\cdot t_s
$$

An independent supply serves part of the load only while both paths are unavailable.

$$
E_s=\left(P_L-P_b\right)\cdot t_s
$$

The bridge always supplies less than the required power over the stated slider ranges.

$$
E_a=\min\left(E_t,\min\left(P_t,P_L\right)\cdot t_a\right)
$$

Net delivered energy is limited by available AC inventory, load and surviving converter rating.

$$
E_f=t_a\cdot P_L-E_a
$$

After common support returns, residual power or inventory limits can still force shedding.

$$
E_u=E_s+E_f
$$

The two phases do not overlap. Add the missing energy once for each phase.

$$
E_r=T\cdot P_L
$$

Use the same demand and horizon for both the contingency and its reference.

$$
F=\frac{100\cdot \left(E_b+E_a\right)}{E_r}
$$

The served fraction weights energy. It cannot prove continuity for a sensitive load.

## Derivation

### Partition the request

Let the common support interruption last $t_s$ inside a repair window $T$. The load requests $P_Lt_s$ in the first state and $P_L(T-t_s)$ in the second. Their sum is $P_LT$. An independent bridge contributes $P_bt_s$, so the initial shortfall is $(P_L-P_b)t_s$ when bridge power stays below demand.

### Bound the survivor’s contribution

Define the remaining window $t_a=T-t_s$. The survivor cannot deliver more than the demand $P_Lt_a$, its converter limit $P_tt_a$ or its stock $E_t$. Taking the smallest gives $E_a=\min[E_t,\min(P_L,P_t)t_a]$. Subtract this from $P_Lt_a$ to isolate the later shortfall. All three comparisons are in kWh.

### Prove closure across a state transition

Add the state deficits to find $E_u=P_LT-P_bt_s-E_a$. Rearranging gives requested energy equal to bridge delivery plus survivor delivery plus unserved energy. In case B, $2700=200+1800+700$ kWh. A nonzero residual can reveal an overlap counted twice or a bridge retained beyond its assumed availability.

## Go deeper

### Distinguish logical redundancy from service sufficiency

If either path can meet the entire mission, a simple fault tree fails when a common event occurs or both private paths fail. With shared event probability $q$ and conditionally independent private failure probabilities $p_A,p_B$ given that support works, the probability is $q+(1-q)p_Ap_B$. Illustrative values 0.01, 0.02 and 0.02 give 0.010396. Omitting the common term gives only 0.0004. These are hypothetical mission probabilities, not equipment data.

### Find where inventory becomes the limiting factor

With a 2,000 kWh AC budget at 450 kW the survivor can operate for 4.444 h. For a six-hour repair the change of regime is $t_s=6-2000/450=1.556$ h. Below that duration, shortening the support loss can merely shift shedding to later in the mission. The independent bridge retires at restoration, so the model can even predict more total energy served for a longer overlap. Examine the dispatch rule before interpreting that result.

### Move from event losses to annual expectation

For mutually exclusive event classes with annual rates $\lambda_j$ and conditional average deficits $\overline E_j$, expected annual unserved energy is $\sum_j\lambda_j\overline E_j$. A hypothetical 700 kWh event at 0.1 events per year contributes 70 kWh/year. Split coincident failures into their own class or simulate their timing. Adding an overlapping marginal event count would inflate the expectation.

## One converter unavailable

Train A is down for six hours. Its 500 kW partner retains its support services and a 3,000 kWh net AC budget. Test a 450 kW duty.

- Common support outage  $t_s=0\,\text{h}$
- Essential demand  $P_L=450\,\text{kW}$
- Train repair window  $T=6\,\text{h}$
- Net power per train  $P_t=500\,\text{kW}$
- Independent bridge power  $P_b=100\,\text{kW}$
- Surviving train AC budget  $E_t=3000\,\text{kWh}$

### Healthy power margin

Both discharge paths can serve the load in the healthy state. Exclude temporary bridge power.

$$
M_n=2\cdot P_t-P_L
$$

$$
M_n\approx 2\times 500-450
$$

$$
M_n\approx 550\,\text{kW}
$$

### Single-train power margin

Compare one converter with the full essential demand after the shared service returns.

$$
M_f=P_t-P_L
$$

$$
M_f\approx 500-450
$$

$$
M_f\approx 50\,\text{kW}
$$

### Survivor operating time

Repair and shared-service downtime start together. One train can recover after the common outage.

$$
t_a=T-t_s
$$

$$
t_a\approx 6-0
$$

$$
t_a\approx 6\,\text{h}
$$

### Bridge delivery

An independent supply serves part of the load only while both paths are unavailable.

$$
E_b=P_b\cdot t_s
$$

$$
E_b\approx 100\times 0
$$

$$
E_b\approx 0\,\text{kWh}
$$

### Common outage shortfall

The bridge always supplies less than the required power over the stated slider ranges.

$$
E_s=\left(P_L-P_b\right)\cdot t_s
$$

$$
E_s\approx \left(450-100\right)\times 0
$$

$$
E_s\approx 0\,\text{kWh}
$$

### Survivor delivery

Net delivered energy is limited by available AC inventory, load and surviving converter rating.

$$
E_a=\min\left(E_t,\min\left(P_t,P_L\right)\cdot t_a\right)
$$

$$
E_a\approx \min\left(3000,\min\left(500,450\right)\times 6\right)
$$

$$
E_a\approx 2700\,\text{kWh}
$$

### Later shortfall

After common support returns, residual power or inventory limits can still force shedding.

$$
E_f=t_a\cdot P_L-E_a
$$

$$
E_f\approx 6\times 450-2700
$$

$$
E_f\approx 0\,\text{kWh}
$$

### Unserved energy

The two phases do not overlap. Add the missing energy once for each phase.

$$
E_u=E_s+E_f
$$

$$
E_u\approx 0+0
$$

$$
E_u\approx 0\,\text{kWh}
$$

### Total service requested

Use the same demand and horizon for both the contingency and its reference.

$$
E_r=T\cdot P_L
$$

$$
E_r\approx 6\times 450
$$

$$
E_r\approx 2700\,\text{kWh}
$$

### Demand served

The served fraction weights energy. It cannot prove continuity for a sensitive load.

$$
F=\frac{100\cdot \left(E_b+E_a\right)}{E_r}
$$

$$
F\approx \frac{100\times \left(0+2700\right)}{2700}
$$

$$
F\approx 100\,\text{\%}
$$

Train B has 50 kW of spare power and needs 2,700 kWh. It can carry the event on its own, with 300 kWh of AC delivery capability left. Verify that every supporting function is independently available.

## One cooling service lost

At the same instant, the common cooling service becomes unavailable for two hours. An independent 100 kW supply serves priority loads during that interval.

- Common support outage  $t_s=2\,\text{h}$
- Essential demand  $P_L=450\,\text{kW}$
- Train repair window  $T=6\,\text{h}$
- Net power per train  $P_t=500\,\text{kW}$
- Independent bridge power  $P_b=100\,\text{kW}$
- Surviving train AC budget  $E_t=3000\,\text{kWh}$

### Healthy power margin

Both discharge paths can serve the load in the healthy state. Exclude temporary bridge power.

$$
M_n=2\cdot P_t-P_L
$$

$$
M_n\approx 2\times 500-450
$$

$$
M_n\approx 550\,\text{kW}
$$

### Single-train power margin

Compare one converter with the full essential demand after the shared service returns.

$$
M_f=P_t-P_L
$$

$$
M_f\approx 500-450
$$

$$
M_f\approx 50\,\text{kW}
$$

### Survivor operating time

Repair and shared-service downtime start together. One train can recover after the common outage.

$$
t_a=T-t_s
$$

$$
t_a\approx 6-2
$$

$$
t_a\approx 4\,\text{h}
$$

### Bridge delivery

An independent supply serves part of the load only while both paths are unavailable.

$$
E_b=P_b\cdot t_s
$$

$$
E_b\approx 100\times 2
$$

$$
E_b\approx 200\,\text{kWh}
$$

### Common outage shortfall

The bridge always supplies less than the required power over the stated slider ranges.

$$
E_s=\left(P_L-P_b\right)\cdot t_s
$$

$$
E_s\approx \left(450-100\right)\times 2
$$

$$
E_s\approx 700\,\text{kWh}
$$

### Survivor delivery

Net delivered energy is limited by available AC inventory, load and surviving converter rating.

$$
E_a=\min\left(E_t,\min\left(P_t,P_L\right)\cdot t_a\right)
$$

$$
E_a\approx \min\left(3000,\min\left(500,450\right)\times 4\right)
$$

$$
E_a\approx 1800\,\text{kWh}
$$

### Later shortfall

After common support returns, residual power or inventory limits can still force shedding.

$$
E_f=t_a\cdot P_L-E_a
$$

$$
E_f\approx 4\times 450-1800
$$

$$
E_f\approx 0\,\text{kWh}
$$

### Unserved energy

The two phases do not overlap. Add the missing energy once for each phase.

$$
E_u=E_s+E_f
$$

$$
E_u\approx 700+0
$$

$$
E_u\approx 700\,\text{kWh}
$$

### Total service requested

Use the same demand and horizon for both the contingency and its reference.

$$
E_r=T\cdot P_L
$$

$$
E_r\approx 6\times 450
$$

$$
E_r\approx 2700\,\text{kWh}
$$

### Demand served

The served fraction weights energy. It cannot prove continuity for a sensitive load.

$$
F=\frac{100\cdot \left(E_b+E_a\right)}{E_r}
$$

$$
F\approx \frac{100\times \left(200+1800\right)}{2700}
$$

$$
F\approx 74.074074\,\text{\%}
$$

The first two hours lose 700 kWh despite generous converter and inventory capacity. Service resumes at 450 kW for four hours. The overall served fraction is 74.07%. Assess support independence and the first two hours before adding another identical train.

## Lab

Vary the loss of a common service during a converter repair. Account separately for the bridge and surviving train. Draw the dependency graph before extending the analysis to other failures.

Require zero unsupplied energy for the entire repair interval.

Failure register, service consequences, proposed redundancy and a list of unresolved design checks.

## Plant Reality

### Two healthy trains can share one point of failure

Two 500 kW trains serve a 450 kW essential load. The equipment list appears to provide full redundancy. During a six-hour repair, a shared auxiliary supply disables the surviving train for the first two hours. A separate 100 kW bridge remains available only during that interval.

### Physical mechanism

Redundancy depends on the complete path from stored energy to the load. Trace control power, cooling, switchgear and permissives alongside the main conductors. A shared permissive can disable both paths even when neither energy store is empty. Later surplus cannot restore a service that had to be continuous.

### Account for each interval of the repair

#### 1. Find the shortfall while the common support is down

$$P_{\rm miss}=P_L-P_b$$

$$450-100$$

$$P_{\rm miss}=350\ \mathrm{kW}$$

#### 2. Integrate only over the common outage

$$E_{\rm miss}=P_{\rm miss}t_c$$

$$350(2)$$

$$E_{\rm miss}=700\ \mathrm{kWh}$$

#### 3. Check the remaining duty against 3,000 kWh available

$$E_{\rm later}=P_L(t_r-t_c)$$

$$450(6-2)$$

$$E_{\rm later}=1800\ \mathrm{kWh}$$

### What to measure

Read the sequence-of-events log with relay timestamps, bridge output and the surviving train’s ready signal. Identify the first lost permissive and the delay after its restoration. If restart takes another 15 minutes with no bridge, add 112.5 kWh to the missed service.

### Operating decision

The nominal event serves 2,000 of 2,700 kWh, or 74.1%. That percentage describes this event alone. Annual reliability requires frequencies, repair distributions and common-cause evidence. Compare independent support with a larger bridge on both required power and duration.

## Check your reasoning

### How much service is lost at 450 kW before recovery?

Two nominally independent converters share one 100 kW auxiliary bridge. Cooling recovery takes 90 minutes.

The bridge leaves 350 kW unsupported. Multiply by 1.5 hours to obtain 525 kWh unserved. The bridge itself must supply 150 kWh. Check its independent energy source and its power path.

### What is the complete event deficit?

The survivor has 500 kW of power but only 1,600 kWh of AC inventory for the last four hours of case B.

Four hours at 450 kW require 1,800 kWh. The inventory adds 200 kWh of later shedding to the initial 700 kWh. Total unserved energy becomes 900 kWh. Restoring only converter capacity would leave both losses unchanged.

### Can the proposal claim uninterrupted service?

A proposed backup eliminates all but a ten-minute transfer delay. No bridge covers that interval.

The missing energy is 450 × 10/60 = 75 kWh. Over a six-hour duty this gives 97.22% served. Ten minutes of complete interruption still fails a continuous-load requirement. Check process tolerance independently.

### Does the temporary bridge prevent loss of service?

Start from case A. Set Common support outage = 0.75 h, Essential demand = 420 kW. Require zero unsupplied energy for the entire repair interval.

### Survivor operating time

Repair and shared-service downtime start together. One train can recover after the common outage.

$$
t_a=T-t_s
$$

$$
t_a\approx 6-0.75
$$

$$
t_a\approx 5.25\,\text{h}
$$

### Bridge delivery

An independent supply serves part of the load only while both paths are unavailable.

$$
E_b=P_b\cdot t_s
$$

$$
E_b\approx 100\times 0.75
$$

$$
E_b\approx 75\,\text{kWh}
$$

### Common outage shortfall

The bridge always supplies less than the required power over the stated slider ranges.

$$
E_s=\left(P_L-P_b\right)\cdot t_s
$$

$$
E_s\approx \left(420-100\right)\times 0.75
$$

$$
E_s\approx 240\,\text{kWh}
$$

### Survivor delivery

Net delivered energy is limited by available AC inventory, load and surviving converter rating.

$$
E_a=\min\left(E_t,\min\left(P_t,P_L\right)\cdot t_a\right)
$$

$$
E_a\approx \min\left(3000,\min\left(500,420\right)\times 5.25\right)
$$

$$
E_a\approx 2205\,\text{kWh}
$$

### Later shortfall

After common support returns, residual power or inventory limits can still force shedding.

$$
E_f=t_a\cdot P_L-E_a
$$

$$
E_f\approx 5.25\times 420-2205
$$

$$
E_f\approx 0\,\text{kWh}
$$

### Unserved energy

The two phases do not overlap. Add the missing energy once for each phase.

$$
E_u=E_s+E_f
$$

$$
E_u\approx 240+0
$$

$$
E_u\approx 240\,\text{kWh}
$$

### Total service requested

Use the same demand and horizon for both the contingency and its reference.

$$
E_r=T\cdot P_L
$$

$$
E_r\approx 6\times 420
$$

$$
E_r\approx 2520\,\text{kWh}
$$

### Demand served

The served fraction weights energy. It cannot prove continuity for a sensitive load.

$$
F=\frac{100\cdot \left(E_b+E_a\right)}{E_r}
$$

$$
F\approx \frac{100\times \left(75+2205\right)}{2520}
$$

$$
F\approx 90.47619\,\text{\%}
$$

Unserved energy = 240 kWh. Demand served = 90.4762 %. The selected test fails. The temporary supply covers only 100 kW. The 320 kW deficit lasts three quarters of an hour.

### How much energy is missing across both stages of restoration?

Start from case B. Set Common support outage = 1.25 h, Essential demand = 560 kW. Require zero unsupplied energy for the entire repair interval.

### Survivor operating time

Repair and shared-service downtime start together. One train can recover after the common outage.

$$
t_a=T-t_s
$$

$$
t_a\approx 6-1.25
$$

$$
t_a\approx 4.75\,\text{h}
$$

### Bridge delivery

An independent supply serves part of the load only while both paths are unavailable.

$$
E_b=P_b\cdot t_s
$$

$$
E_b\approx 100\times 1.25
$$

$$
E_b\approx 125\,\text{kWh}
$$

### Common outage shortfall

The bridge always supplies less than the required power over the stated slider ranges.

$$
E_s=\left(P_L-P_b\right)\cdot t_s
$$

$$
E_s\approx \left(560-100\right)\times 1.25
$$

$$
E_s\approx 575\,\text{kWh}
$$

### Survivor delivery

Net delivered energy is limited by available AC inventory, load and surviving converter rating.

$$
E_a=\min\left(E_t,\min\left(P_t,P_L\right)\cdot t_a\right)
$$

$$
E_a\approx \min\left(3000,\min\left(500,560\right)\times 4.75\right)
$$

$$
E_a\approx 2375\,\text{kWh}
$$

### Later shortfall

After common support returns, residual power or inventory limits can still force shedding.

$$
E_f=t_a\cdot P_L-E_a
$$

$$
E_f\approx 4.75\times 560-2375
$$

$$
E_f\approx 285\,\text{kWh}
$$

### Unserved energy

The two phases do not overlap. Add the missing energy once for each phase.

$$
E_u=E_s+E_f
$$

$$
E_u\approx 575+285
$$

$$
E_u\approx 860\,\text{kWh}
$$

### Total service requested

Use the same demand and horizon for both the contingency and its reference.

$$
E_r=T\cdot P_L
$$

$$
E_r\approx 6\times 560
$$

$$
E_r\approx 3360\,\text{kWh}
$$

### Demand served

The served fraction weights energy. It cannot prove continuity for a sensitive load.

$$
F=\frac{100\cdot \left(E_b+E_a\right)}{E_r}
$$

$$
F\approx \frac{100\times \left(125+2375\right)}{3360}
$$

$$
F\approx 74.404762\,\text{\%}
$$

Unserved energy = 860 kWh. Demand served = 74.4048 %. The selected test fails. The common failure costs 575 kWh. The surviving train then lacks 60 kW for 4.75 hours, losing another 285 kWh.

**Pitfall** · Add downtime for components that fail together.

Partition the event into exclusive states. Count the common outage once and assign service to the remaining paths.

**Pitfall** · Treat a served-energy percentage as an availability probability.

The percentage measures one event’s delivered energy. A probability requires a population of events and an explicit service criterion.

## Practice 1

1.1 · Use case A with Common support outage set to 0.25 h. Keep the other inputs fixed. Find Unserved energy (kWh).

1.2 · Use case A with Common support outage set to 1.25 h. Keep the other inputs fixed. Find Unserved energy (kWh).

1.3 · Use case A with Common support outage set to 2.25 h. Keep the other inputs fixed. Find Unserved energy (kWh).

1.4 · Use case A with Common support outage set to 3 h. Keep the other inputs fixed. Find Unserved energy (kWh).

1.5 · Use case A with Common support outage set to 4 h. Keep the other inputs fixed. Find Unserved energy (kWh).

## Practice 2

2.1 · Use case B with Essential demand set to 320 kW. Keep the other inputs fixed. Find Total service requested (kWh).

2.2 · Use case B with Essential demand set to 390 kW. Keep the other inputs fixed. Find Total service requested (kWh).

2.3 · Use case B with Essential demand set to 470 kW. Keep the other inputs fixed. Find Total service requested (kWh).

2.4 · Use case B with Essential demand set to 530 kW. Keep the other inputs fixed. Find Total service requested (kWh).

2.5 · Use case B with Essential demand set to 600 kW. Keep the other inputs fixed. Find Total service requested (kWh).

## Knowledge check

1. What can defeat two otherwise complete storage trains?

- A. A large reserve on the surviving train.
- B. Independent energy for the bridge.
- C. One required cooling loop shared by both.
- D. A shorter repair window at fixed service.

2. Why does the model apply no second discharge efficiency to the survivor?

- A. Its inventory is already expressed at the AC bus.
- B. Every inverter is lossless.
- C. The reserve was converted to real power.
- D. The bridge recharges the main train.

3. What is the correct treatment of simultaneous support and train downtime?

- A. Ignore the shorter outage.
- B. Allocate all losses to the larger converter.
- C. Add every component outage duration.
- D. Divide the event when the available paths change.

4. What additional evidence supports an annual expected-energy estimate?

- A. A count of parallel battery racks.
- B. Event rates and conditional consequence distributions.
- C. The longest hypothetical repair selected by the analyst.
- D. Only total installed kW.

5. Given Net power per train = 380 kW, Essential demand = 560 kW, find Single-train power margin.

- A. 940 kW
- B. 379 kW
- C. -559 kW
- D. -180 kW

6. Given Surviving train AC budget = 1900 kWh, Net power per train = 510 kW, Essential demand = 480 kW, Survivor operating time = 4.25 h, find Survivor delivery.

- A. 480 kWh
- B. 1900 kWh
- C. 1096.966 kWh
- D. 112.9412 kWh

7. Given Train repair window = 5 h, Essential demand = 450 kW, find Total service requested.

- A. 450 kWh
- B. 3897.114 kWh
- C. 2250 kWh
- D. 1299.038 kWh

8. Given Bridge delivery = 280 kWh, Survivor delivery = 1000 kWh, Total service requested = 3200 kWh, find Demand served.

- A. 40 %
- B. 8.78125 %
- C. 31.28125 %
- D. -22.5 %

## Research extension

Build a fault tree for two storage paths sharing a cooling service and a communications bus. Replay one component failure, a shared failure and delayed recovery. Validate the interval energy identity, then rank the value of independent auxiliaries versus additional inventory over a range of restoration times.

## References

- [NASA technical record on common causes and redundancy](https://ntrs.nasa.gov/citations/20240013164)
- [NREL analysis of distributed resource reliability for backup systems](https://docs.nlr.gov/docs/fy23osti/83132.pdf)

# EST19 · Lifetime cost and alternatives

## When is a feeder upgrade cheaper than repeated storage replacement?

- Compare two routes that satisfy the same time-resolved electrical service.
- Discount annual purchases and a discrete replacement on the correct dates.
- Distinguish levelized storage cost from incremental investment value.
- Solve for the reinforcement price and replacement cost that reverse the decision.

## Buy an identical service in both alternatives

An industrial feeder reaches its limit for a few hours on production days. One proposal reinforces the feeder and purchases electricity when needed. Another charges a battery earlier and discharges behind the constrained element. Compare only the electricity reaching the same bus at the required hours, together with any reliability or power-quality obligations.

The model assumes 500 MWh of annual AC delivery in either case. Matching annual totals alone does not establish equivalence. Verify the hourly network, energy and reserve constraints before assigning value to either option. A cheaper design that cannot supply one required production shift belongs in a separate service class.

![EST19 · Lifetime cost and alternatives](EST19_equipment.svg)

Capital is paid before service. Separate it from recurring energy purchases and fixed charges. Discount purchases at charge input and count service at discharge output on the same timeline. A converter change is paid in year eight. Include its present cost before comparing reinforcement.

## Trace each purchased megawatt-hour

A battery must buy more energy than it returns. A feeder also incurs losses, but here its quoted direct price is specified at the delivery bus and includes the effect of the direct path. At 85% AC round-trip efficiency, 500 MWh of output requires 588.24 MWh of charging purchases. The missing 88.24 MWh is already paid for in that quantity.

The tariff spread has to pay for conversion losses before it can support investment. Divide the charging tariff by the AC efficiency to obtain energy cost per delivered MWh. Compare that figure with the direct tariff before adding maintenance. Distinguish costs at the point of purchase from costs at the point of use.

![EST19 · Lifetime cost and alternatives](EST19_detail.svg)

A year-eight expense can eliminate the apparent advantage over reinforcement.

## Put replacement on the year it occurs

A replacement in year eight uses money later than an installation today. Discount the replacement from its actual payment date and leave the initial capital at time zero. Express cash flows in one purchasing-power basis. The examples use real prices and a real discount rate, with payments at year end.

Tie each replacement to a performance test. A battery may retain adequate stored energy but lose sufficient discharge power to miss the peak. Alternatively, adding a small amount of capacity may defer full replacement. The cash-flow model receives those dates and amounts from a physical assessment rather than assuming all components age together.

![EST19 · Lifetime cost and alternatives](EST19_study.svg)

Vary Charge price with the remaining inputs fixed at A or B. Markers show the two specified cases. A higher charging price reduces the present value of storage savings and raises the break-even reinforcement cost. Replacement shifts both comparisons against storage by about 220 thousand CAD.

## Choose a denominator that answers the decision

Levelized storage cost is the constant price per MWh of useful discharge that would recover the discounted storage expenditure. It includes charging here. Comparing it directly with the direct energy tariff omits the reinforcement capital that makes direct purchase possible. Include all comparable feeder expenditures or compare the present costs directly.

Incremental value is positive when avoiding the feeder project and its purchases saves more than storage costs. The avoided feeder capital appears once. A second credit under a different label would change the recommendation without changing the plant. Reconcile every claimed benefit to a cost that actually disappears in the alternative.

![Levelize the delivered service](EST19_principle.svg)

**Figure 4 · Levelize the delivered service.** Both bids deliver 500 MWh each year for 15 years. At a 6% discount rate the denominator is 4,856.1 discounted MWh. Charging purchases exceed delivery because round-trip efficiency is 85%. Using purchases as the denominator understates the unit cost.

## Identify the next measurement worth buying

The supplier may quote a range for future augmentation, while the utility may offer only a preliminary upgrade estimate. Invert the cost equation to determine the price at which the decision changes. An estimate near that threshold deserves more attention than an uncertain input that leaves the ranking unchanged.

A third option can shift production into available capacity. Include extra labour, time-dependent energy cost, restart losses, work-in-process inventory and any quality penalty. Hold final output and delivery dates fixed. This comparison is often more informative than optimizing battery size against a fixed production schedule.

![When does the preferred investment change?](EST19_decision.svg)

**Figure 5 · When does the preferred investment change?** A reinforcement quote above the crossover favours storage. The same 650 kCAD quote lies on opposite sides of the two thresholds. Discounting the 350 kCAD replacement to year zero shifts the threshold by 219.59 kCAD.

![Operating map · Storage incremental value](EST19_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Charge price and vertically for Replacement at year eight. Storage must cost no more in present value than reinforcement at equal service. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

Illustrative constant real prices and fixed annual AC service for 15 years. End-of-year payments, zero terminal values and equal reliability are assumptions. No taxes, capacity charges or subsidies. Both routes must meet the same hourly service first. A zero replacement entry is a counterfactual sensitivity unless lifetime tests justify it.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $c$ | Charge price | CAD/MWh | tariff |
| $K_r$ | Replacement at year eight | kCAD | replacement |
| $K_0$ | Storage installed cost | kCAD | capital |
| $E$ | Annual AC delivery | MWh | annual |
| $\eta$ | Round-trip efficiency | 1 | eff |
| $p$ | Direct supply price | CAD/MWh | direct |
| $r$ | Annual real discount rate | 1 | discount |
| $K_g$ | Reinforcement cost | kCAD | upgrade |
| $a$ | Annuity factor | 1 | factor |
| $E_i$ | Annual AC charging | MWh | energy |
| $C_s$ | Storage annual outlay | kCAD | running |
| $K_p$ | Discounted replacement | kCAD | future |
| $C_b$ | Storage present cost | kCAD | storage |
| $E_p$ | Discounted AC delivery | MWh | service |
| $L_s$ | Levelized storage cost | CAD/MWh | level |
| $C_d$ | Direct energy present cost | kCAD | directpv |
| $K_{eq}$ | Break-even reinforcement | kCAD | breakcost |
| $V$ | Storage incremental value | kCAD | benefit |

Divide present cost in thousands of CAD by discounted MWh, then multiply by 1,000 to express CAD/MWh.

$$
a=\frac{1-{\left(1+r\right)}^{(-15)}}{r}
$$

Sum 15 equal year-end payments at the specified real discount rate. The sum is dimensionless.

$$
E_i=\frac{E}{\eta}
$$

Use AC-to-AC efficiency to restore inventory at the same bus. Do not charge for the losses again.

$$
C_s=12+\frac{E_i\cdot c}{1000}
$$

Add fixed maintenance of 12 kCAD annually to charging purchases converted from CAD.

$$
K_p=\frac{K_r}{{\left(1+r\right)}^{8}}
$$

Discount the single replacement payment from the end of year eight.

$$
C_b=K_0+C_s\cdot a+K_p
$$

Upfront plant, recurring outlays and replacement together meet the same service horizon.

$$
E_p=E\cdot a
$$

Use the same time convention to discount equal annual useful deliveries.

$$
L_s=\frac{1000\cdot C_b}{E_p}
$$

Convert the numerator from kCAD to CAD before dividing by discounted output.

$$
C_d=\frac{E\cdot p\cdot a}{1000}
$$

A larger feeder still buys the required electricity. Account only for the service common to both options.

$$
K_{eq}=C_b-C_d
$$

Subtract energy purchases under the feeder option from the complete storage present cost.

$$
V=K_g-K_{eq}
$$

Positive favours storage over reinforcement for otherwise equal service.

## Derivation

### Sum the discount factors

For a real annual rate $r$, one unit paid each year has present value $a=\sum_{t=1}^{15}(1+r)^{-t}$. Multiply by $1+r$ and subtract the original sum. Only the first and last terms survive, giving $ra=1-(1+r)^{-15}$. At 6%, $a=9.71225$. As the rate tends to zero the factor approaches 15.

### Convert the cost stream to one price

Let $L_s$ be a constant price in CAD/MWh. Annual receipts from the useful output are $L_s E/1000$ kCAD. Discounting gives $L_s E a/1000=C_b$, where $C_b$ includes capital, discounted purchases, maintenance and replacement. Solve for $L_s=1000C_b/(Ea)$. If output degrades, replace $Ea$ with the discounted sum of the actual annual deliveries.

### Isolate the choice of feeder

Direct supply costs $K_g+C_d$ in present kCAD. Subtract storage cost $C_b$ to obtain $V$. Set $V=0$ and rearrange to get $K_{eq}=C_b-C_d$. The quoted feeder is preferred on cost below that threshold. With replacement included the threshold is 746.16 kCAD, above the 650 kCAD quote.

## Go deeper

### Determine the maximum viable replacement bill

With the no-replacement advantage $V_0$, storage remains preferred when $K_r/(1+r)^8<V_0$. At 6% and $V_0=123.43834$ kCAD the maximum year-eight payment in constant purchasing power is about 196.74 kCAD at year eight. A 350 kCAD estimate exceeds that amount. If the first replacement delays a later one, recalculate all affected payments.

### Distinguish gross savings from recurring cost

At 60 CAD/MWh and efficiency 0.85, the charging cost is 70.59 CAD per delivered MWh. The difference from 85 CAD/MWh saves 7.21 kCAD per year on 500 MWh before maintenance. Fixed maintenance costs 12 kCAD per year. The storage option has a recurring disadvantage despite buying at a lower price. Its case A advantage comes from a lower upfront capital cost than reinforcement.

### Correct the terminal boundary

If the reinforced line has a defensible remaining value of 200 kCAD at year 15 and the store has none, subtract $200/(1.06)^{15}=83.45$ kCAD from the feeder present cost. The original storage advantage shrinks to about 39.99 kCAD. Use compatible residual-value methods for both assets or extend the horizon until repeated services can be compared fairly.

## Storage survives the study horizon

Screen a 480 kCAD storage investment against a 650 kCAD reinforcement over 15 years. Assume the original equipment lasts throughout.

- Charge price  $c=60\,\text{CAD/MWh}$
- Replacement at year eight  $K_r=0\,\text{kCAD}$
- Storage installed cost  $K_0=480\,\text{kCAD}$
- Annual AC delivery  $E=500\,\text{MWh}$
- Round-trip efficiency  $\eta=0.85$
- Direct supply price  $p=85\,\text{CAD/MWh}$
- Annual real discount rate  $r=0.06$
- Reinforcement cost  $K_g=650\,\text{kCAD}$

### Annuity factor

Sum 15 equal year-end payments at the specified real discount rate. The sum is dimensionless.

$$
a=\frac{1-{\left(1+r\right)}^{(-15)}}{r}
$$

$$
a\approx \frac{1-{\left(1+0.06\right)}^{(-15)}}{0.06}
$$

$$
a\approx 9.712249
$$

### Annual AC charging

Use AC-to-AC efficiency to restore inventory at the same bus. Do not charge for the losses again.

$$
E_i=\frac{E}{\eta}
$$

$$
E_i\approx \frac{500}{0.85}
$$

$$
E_i\approx 588.23529\,\text{MWh}
$$

### Storage annual outlay

Add fixed maintenance of 12 kCAD annually to charging purchases converted from CAD.

$$
C_s=12+\frac{E_i\cdot c}{1000}
$$

$$
C_s\approx 12+\frac{588.23529\times 60}{1000}
$$

$$
C_s\approx 47.294118\,\text{kCAD}
$$

### Discounted replacement

Discount the single replacement payment from the end of year eight.

$$
K_p=\frac{K_r}{{\left(1+r\right)}^{8}}
$$

$$
K_p\approx \frac{0}{{\left(1+0.06\right)}^{8}}
$$

$$
K_p\approx 0\,\text{kCAD}
$$

### Storage present cost

Upfront plant, recurring outlays and replacement together meet the same service horizon.

$$
C_b=K_0+C_s\cdot a+K_p
$$

$$
C_b\approx 480+47.294118\times 9.712249+0
$$

$$
C_b\approx 939.33225\,\text{kCAD}
$$

### Discounted AC delivery

Use the same time convention to discount equal annual useful deliveries.

$$
E_p=E\cdot a
$$

$$
E_p\approx 500\times 9.712249
$$

$$
E_p\approx 4856.1245\,\text{MWh}
$$

### Levelized storage cost

Convert the numerator from kCAD to CAD before dividing by discounted output.

$$
L_s=\frac{1000\cdot C_b}{E_p}
$$

$$
L_s\approx \frac{1000\times 939.33225}{4856.1245}
$$

$$
L_s\approx 193.43249\,\text{CAD/MWh}
$$

### Direct energy present cost

A larger feeder still buys the required electricity. Account only for the service common to both options.

$$
C_d=\frac{E\cdot p\cdot a}{1000}
$$

$$
C_d\approx \frac{500\times 85\times 9.712249}{1000}
$$

$$
C_d\approx 412.77058\,\text{kCAD}
$$

### Break-even reinforcement

Subtract energy purchases under the feeder option from the complete storage present cost.

$$
K_{eq}=C_b-C_d
$$

$$
K_{eq}\approx 939.33225-412.77058
$$

$$
K_{eq}\approx 526.56166\,\text{kCAD}
$$

### Storage incremental value

Positive favours storage over reinforcement for otherwise equal service.

$$
V=K_g-K_{eq}
$$

$$
V\approx 650-526.56166
$$

$$
V\approx 123.43834\,\text{kCAD}
$$

Storage costs 939.33 kCAD in present terms against 1,062.77 kCAD for reinforcement and direct purchases. The apparent 123.44 kCAD advantage depends on the lifetime assumption.

## Replace equipment at year eight

Keep the same annual delivery and tariffs. Include a 350 kCAD replacement at the end of year eight to preserve operating capability.

- Charge price  $c=60\,\text{CAD/MWh}$
- Replacement at year eight  $K_r=350\,\text{kCAD}$
- Storage installed cost  $K_0=480\,\text{kCAD}$
- Annual AC delivery  $E=500\,\text{MWh}$
- Round-trip efficiency  $\eta=0.85$
- Direct supply price  $p=85\,\text{CAD/MWh}$
- Annual real discount rate  $r=0.06$
- Reinforcement cost  $K_g=650\,\text{kCAD}$

### Annuity factor

Sum 15 equal year-end payments at the specified real discount rate. The sum is dimensionless.

$$
a=\frac{1-{\left(1+r\right)}^{(-15)}}{r}
$$

$$
a\approx \frac{1-{\left(1+0.06\right)}^{(-15)}}{0.06}
$$

$$
a\approx 9.712249
$$

### Annual AC charging

Use AC-to-AC efficiency to restore inventory at the same bus. Do not charge for the losses again.

$$
E_i=\frac{E}{\eta}
$$

$$
E_i\approx \frac{500}{0.85}
$$

$$
E_i\approx 588.23529\,\text{MWh}
$$

### Storage annual outlay

Add fixed maintenance of 12 kCAD annually to charging purchases converted from CAD.

$$
C_s=12+\frac{E_i\cdot c}{1000}
$$

$$
C_s\approx 12+\frac{588.23529\times 60}{1000}
$$

$$
C_s\approx 47.294118\,\text{kCAD}
$$

### Discounted replacement

Discount the single replacement payment from the end of year eight.

$$
K_p=\frac{K_r}{{\left(1+r\right)}^{8}}
$$

$$
K_p\approx \frac{350}{{\left(1+0.06\right)}^{8}}
$$

$$
K_p\approx 219.59433\,\text{kCAD}
$$

### Storage present cost

Upfront plant, recurring outlays and replacement together meet the same service horizon.

$$
C_b=K_0+C_s\cdot a+K_p
$$

$$
C_b\approx 480+47.294118\times 9.712249+219.59433
$$

$$
C_b\approx 1158.9266\,\text{kCAD}
$$

### Discounted AC delivery

Use the same time convention to discount equal annual useful deliveries.

$$
E_p=E\cdot a
$$

$$
E_p\approx 500\times 9.712249
$$

$$
E_p\approx 4856.1245\,\text{MWh}
$$

### Levelized storage cost

Convert the numerator from kCAD to CAD before dividing by discounted output.

$$
L_s=\frac{1000\cdot C_b}{E_p}
$$

$$
L_s\approx \frac{1000\times 1158.9266}{4856.1245}
$$

$$
L_s\approx 238.65257\,\text{CAD/MWh}
$$

### Direct energy present cost

A larger feeder still buys the required electricity. Account only for the service common to both options.

$$
C_d=\frac{E\cdot p\cdot a}{1000}
$$

$$
C_d\approx \frac{500\times 85\times 9.712249}{1000}
$$

$$
C_d\approx 412.77058\,\text{kCAD}
$$

### Break-even reinforcement

Subtract energy purchases under the feeder option from the complete storage present cost.

$$
K_{eq}=C_b-C_d
$$

$$
K_{eq}\approx 1158.9266-412.77058
$$

$$
K_{eq}\approx 746.15599\,\text{kCAD}
$$

### Storage incremental value

Positive favours storage over reinforcement for otherwise equal service.

$$
V=K_g-K_{eq}
$$

$$
V\approx 650-746.15599
$$

$$
V\approx -96.155994\,\text{kCAD}
$$

The discounted payment is 219.59 kCAD. It changes the storage advantage to a 96.16 kCAD disadvantage. At a 650 kCAD feeder quote the reinforcement now wins on equal service.

## Lab

Compare discounted purchase, operating and replacement costs at equal delivery. Explore degradation, residual value and a flexible load in the notebook.

Storage must cost no more in present value than reinforcement at equal service.

Levelized cost of storage, incremental net present value and the break-even upgrade price.

## Plant Reality

### The replacement quotation reverses the investment decision

A storage bid looks cheaper than a 650,000 CAD feeder reinforcement. The supplier later identifies a 350,000 CAD replacement at the end of year eight. A decision based only on installed cost will miss both the renewal and the extra electricity purchased to cover storage losses.

### Physical mechanism

Compare the same 500 MWh of annual AC service for 15 years. In thousands of constant CAD, the store costs 480 initially and 12 each year to operate. Charging costs 60 CAD/MWh and direct supply costs 85 CAD/MWh. Use a 6% real rate and the corresponding annuity factor of 9.71225.

### Calculate the maximum reinforcement price worth paying

#### 1. Buy enough electricity at 85% round-trip efficiency

$$E_{\rm buy}=E_{\rm out}/\eta_{\rm rt}$$

$$500/0.85$$

$$E_{\rm buy}=588.24\ \mathrm{MWh/yr}$$

#### 2. Discount the year-eight replacement to today

$$C_{\rm rep,0}=C_8/(1+r)^8$$

$$350/1.06^8$$

$$C_{\rm rep,0}=219.59\ \mathrm{kCAD}$$

#### 3. Find the break-even upfront reinforcement cost

$$C_*=C_{\rm store,PV}-C_{\rm direct,energy}$$

$$1158.93-412.77$$

$$C_*=746.16\ \mathrm{kCAD}$$

### What to measure

Annual storage spending is 47.294 thousand CAD including charging. Multiplying by the annuity factor and adding initial and discounted replacement costs gives the storage present cost. Direct energy costs 42.5 thousand CAD each year. The reinforcement quote lies about 96.16 thousand CAD below the crossover.

### Operating decision

Request the warranty throughput limit, renewal scope and downtime allowance. Removing the replacement lowers the crossover to about 526.57 thousand CAD and changes the preferred option. Check that both proposals can deliver the same hours and power before treating the lower present cost as decisive.

## Check your reasoning

### Does the tariff spread support arbitrage by itself?

A quote gives a charging tariff of 75 CAD/MWh and a direct purchase price of 85 CAD/MWh.

Divide 75 by 0.85 to obtain 88.24 CAD per delivered MWh. This exceeds 85 by 3.24 before maintenance. Avoided network capital could still create value, but energy purchases alone do not.

### Does the delay restore the original ranking?

The supplier proposes the identical 350 kCAD payment at the end of year ten rather than year eight.

Discount from year ten to obtain 195.44 kCAD. This still exceeds the 123.44 kCAD no-replacement advantage by about 72.00 kCAD. Confirm physical capability through year ten before using the deferred payment.

### Does this justify a closer study?

A flexible production plan can supply the same service without either project for 30 kCAD per year in additional labour and 500 MWh at 60 CAD/MWh.

The relevant annual cost is 30 + 500 × 60/1000 = 60 kCAD. Its present value is 582.73 kCAD at 6% over 15 years. This is below both alternatives. Verify shift capacity, incremental equipment cost and quality impacts before claiming the difference.

### Does replacement change the preferred investment?

Start from case A. Set Charge price = 80 CAD/MWh, Replacement at year eight = 150 kCAD. Storage must cost no more in present value than reinforcement at equal service.

### Annuity factor

Sum 15 equal year-end payments at the specified real discount rate. The sum is dimensionless.

$$
a=\frac{1-{\left(1+r\right)}^{(-15)}}{r}
$$

$$
a\approx \frac{1-{\left(1+0.06\right)}^{(-15)}}{0.06}
$$

$$
a\approx 9.712249
$$

### Annual AC charging

Use AC-to-AC efficiency to restore inventory at the same bus. Do not charge for the losses again.

$$
E_i=\frac{E}{\eta}
$$

$$
E_i\approx \frac{500}{0.85}
$$

$$
E_i\approx 588.23529\,\text{MWh}
$$

### Storage annual outlay

Add fixed maintenance of 12 kCAD annually to charging purchases converted from CAD.

$$
C_s=12+\frac{E_i\cdot c}{1000}
$$

$$
C_s\approx 12+\frac{588.23529\times 80}{1000}
$$

$$
C_s\approx 59.058824\,\text{kCAD}
$$

### Discounted replacement

Discount the single replacement payment from the end of year eight.

$$
K_p=\frac{K_r}{{\left(1+r\right)}^{8}}
$$

$$
K_p\approx \frac{150}{{\left(1+0.06\right)}^{8}}
$$

$$
K_p\approx 94.111856\,\text{kCAD}
$$

### Storage present cost

Upfront plant, recurring outlays and replacement together meet the same service horizon.

$$
C_b=K_0+C_s\cdot a+K_p
$$

$$
C_b\approx 480+59.058824\times 9.712249+94.111856
$$

$$
C_b\approx 1147.7059\,\text{kCAD}
$$

### Direct energy present cost

A larger feeder still buys the required electricity. Account only for the service common to both options.

$$
C_d=\frac{E\cdot p\cdot a}{1000}
$$

$$
C_d\approx \frac{500\times 85\times 9.712249}{1000}
$$

$$
C_d\approx 412.77058\,\text{kCAD}
$$

### Break-even reinforcement

Subtract energy purchases under the feeder option from the complete storage present cost.

$$
K_{eq}=C_b-C_d
$$

$$
K_{eq}\approx 1147.7059-412.77058
$$

$$
K_{eq}\approx 734.93527\,\text{kCAD}
$$

### Storage incremental value

Positive favours storage over reinforcement for otherwise equal service.

$$
V=K_g-K_{eq}
$$

$$
V\approx 650-734.93527
$$

$$
V\approx -84.935273\,\text{kCAD}
$$

Storage incremental value = -84.9353 kCAD. Break-even reinforcement = 734.935 kCAD. The selected test fails. At 80 CAD per MWh without replacement, storage leads by 9.177 kCAD. With replacement the assumed 650 kCAD reinforcement is below the crossover cost. Paying more for charging erodes the storage case.

### How much can reinforcement cost before the ranking changes?

Start from case B. Set Charge price = 45 CAD/MWh, Replacement at year eight = 250 kCAD. Storage must cost no more in present value than reinforcement at equal service.

### Annuity factor

Sum 15 equal year-end payments at the specified real discount rate. The sum is dimensionless.

$$
a=\frac{1-{\left(1+r\right)}^{(-15)}}{r}
$$

$$
a\approx \frac{1-{\left(1+0.06\right)}^{(-15)}}{0.06}
$$

$$
a\approx 9.712249
$$

### Annual AC charging

Use AC-to-AC efficiency to restore inventory at the same bus. Do not charge for the losses again.

$$
E_i=\frac{E}{\eta}
$$

$$
E_i\approx \frac{500}{0.85}
$$

$$
E_i\approx 588.23529\,\text{MWh}
$$

### Storage annual outlay

Add fixed maintenance of 12 kCAD annually to charging purchases converted from CAD.

$$
C_s=12+\frac{E_i\cdot c}{1000}
$$

$$
C_s\approx 12+\frac{588.23529\times 45}{1000}
$$

$$
C_s\approx 38.470588\,\text{kCAD}
$$

### Discounted replacement

Discount the single replacement payment from the end of year eight.

$$
K_p=\frac{K_r}{{\left(1+r\right)}^{8}}
$$

$$
K_p\approx \frac{250}{{\left(1+0.06\right)}^{8}}
$$

$$
K_p\approx 156.85309\,\text{kCAD}
$$

### Storage present cost

Upfront plant, recurring outlays and replacement together meet the same service horizon.

$$
C_b=K_0+C_s\cdot a+K_p
$$

$$
C_b\approx 480+38.470588\times 9.712249+156.85309
$$

$$
C_b\approx 1010.489\,\text{kCAD}
$$

### Direct energy present cost

A larger feeder still buys the required electricity. Account only for the service common to both options.

$$
C_d=\frac{E\cdot p\cdot a}{1000}
$$

$$
C_d\approx \frac{500\times 85\times 9.712249}{1000}
$$

$$
C_d\approx 412.77058\,\text{kCAD}
$$

### Break-even reinforcement

Subtract energy purchases under the feeder option from the complete storage present cost.

$$
K_{eq}=C_b-C_d
$$

$$
K_{eq}\approx 1010.489-412.77058
$$

$$
K_{eq}\approx 597.71844\,\text{kCAD}
$$

### Storage incremental value

Positive favours storage over reinforcement for otherwise equal service.

$$
V=K_g-K_{eq}
$$

$$
V\approx 650-597.71844
$$

$$
V\approx 52.281557\,\text{kCAD}
$$

Storage incremental value = 52.2816 kCAD. Break-even reinforcement = 597.718 kCAD. The selected test passes. The cheaper charging tariff covers the discounted replacement premium. Confirm that the off-peak energy can actually be delivered.

**Pitfall** · Add a separate cost of losses to efficiency-adjusted charging purchases.

The gross purchase already includes the losses. Add only costs outside that boundary.

**Pitfall** · Compare a levelized storage cost with an energy-only feeder rate.

Include reinforcement in the direct alternative and use equivalent service and discounting.

## Practice 1

1.1 · Use case A with Charge price set to 20 CAD/MWh. Keep the other inputs fixed. Find Storage incremental value (kCAD).

1.2 · Use case A with Charge price set to 50 CAD/MWh. Keep the other inputs fixed. Find Storage incremental value (kCAD).

1.3 · Use case A with Charge price set to 85 CAD/MWh. Keep the other inputs fixed. Find Storage incremental value (kCAD).

1.4 · Use case A with Charge price set to 120 CAD/MWh. Keep the other inputs fixed. Find Storage incremental value (kCAD).

1.5 · Use case A with Charge price set to 150 CAD/MWh. Keep the other inputs fixed. Find Storage incremental value (kCAD).

## Practice 2

2.1 · Use case B with Replacement at year eight set to 25 kCAD. Keep the other inputs fixed. Find Levelized storage cost (CAD/MWh).

2.2 · Use case B with Replacement at year eight set to 175 kCAD. Keep the other inputs fixed. Find Levelized storage cost (CAD/MWh).

2.3 · Use case B with Replacement at year eight set to 300 kCAD. Keep the other inputs fixed. Find Levelized storage cost (CAD/MWh).

2.4 · Use case B with Replacement at year eight set to 450 kCAD. Keep the other inputs fixed. Find Levelized storage cost (CAD/MWh).

2.5 · Use case B with Replacement at year eight set to 600 kCAD. Keep the other inputs fixed. Find Levelized storage cost (CAD/MWh).

## Knowledge check

1. What makes the two alternatives physically comparable?

- A. They have equal nameplate energy.
- B. They have equal installed cost.
- C. They have identical tariff structures.
- D. They serve the same timed demand at the same point and reliability.

2. Why discount physical energy in this levelized calculation?

- A. The grid meters already apply a discount rate.
- B. Discounting represents battery self-discharge.
- C. A constant unit price would yield receipts at different dates.
- D. Future energy is physically smaller.

3. Which payment moves if replacement occurs two years later?

- A. All historical operating costs.
- B. Its discounted contribution to present cost.
- C. The original installation payment.
- D. The actual energy already delivered.

4. What does a positive storage incremental value mean here?

- A. Charging energy is free.
- B. Storage costs less than the equivalent direct route.
- C. Storage necessarily earns a positive merchant profit.
- D. A feeder line has no residual value.

5. Given Annual AC delivery = 900 MWh, Round-trip efficiency = 0.92, find Annual AC charging.

- A. 978.2609 MWh
- B. 900 MWh
- C. 564.7992 MWh
- D. 828 MWh

6. Given Annual AC delivery = 675 MWh, Annuity factor = 7.3938245944, find Discounted AC delivery.

- A. 675 MWh
- B. 2881.458 MWh
- C. 8644.374 MWh
- D. 4990.832 MWh

7. Given Annual AC delivery = 550 MWh, Direct supply price = 55 CAD/MWh, Annuity factor = 8.3042365758, find Direct energy present cost.

- A. 251.2032 kCAD
- B. 435.0966 kCAD
- C. 30.25 kCAD
- D. 145.0322 kCAD

8. Given Reinforcement cost = 925 kCAD, Break-even reinforcement = 655.2488966 kCAD, find Storage incremental value.

- A. -654.2489 kCAD
- B. 1580.249 kCAD
- C. 269.7511 kCAD
- D. 924 kCAD

## Research extension

Use an annual duty sequence with explicit ageing to forecast the first replacement. Recalculate incremental value under at least two residual-value policies and one flexible-demand option. Provide a two-dimensional switching chart with charging price and feeder quote as axes, and test the ranking on an independent utilization year.

## References

- [Pacific Northwest National Laboratory levelized cost of storage estimates](https://www.pnnl.gov/projects/esgc-cost-performance/lcos-estimates)
- [US Department of Energy grid storage technology cost and performance assessment](https://www.energy.gov/cmei/2022-grid-energy-storage-technology-cost-and-performance-assessment)

# EST20 · Capstone · Constrained energy supply

## Can the plant meet every duty without a larger feeder?

- Reconstruct the design week from a plant energy balance and reject an infeasible cyclic schedule.
- Solve for an energy-based lower bound on the import ceiling and identify regime changes.
- Compare plant-side storage, thermal buffering, a hybrid and reinforcement at equal service.
- Freeze a configuration and quantify failures under a winter profile and an outage.

## Reconstruct demand before selecting storage

The food plant must supply process water and refrigeration on the production schedule. Independent recovery displaces heating duty before the heat pump runs. The remaining heat can come from the pump only to the extent that its source can deliver heat at the required conditions. Resistance heating covers the balance. These two thermal streams have distinct boundaries.

Start with 750 kW of other electricity. At a 300 kW cooling duty and chiller COP of 3, daytime base demand becomes 850 kW. A 1,200 kW heat duty less 60 kW recovered leaves 1,140 kW. At heating COP 3.2 the pump draws 356.25 kW and extracts 783.75 kW from the available 800 kW. This produces the 1,206.25 kW peak.

![EST20 · Capstone · Constrained energy supply](EST20_equipment.svg)

Heat recovery and heat-pump supply reduce electric demand at different times of the day. The difference between site demand and the ceiling sets the instantaneous discharge requirement. Only spare import capacity can refill a grid-charged battery. Compare weekly ending and starting states.

## Find the hidden night load

When recovery rises to 300 kW, heating demand falls to 900 kW and the same pump draws 281.25 kW. That produces the 1,131.25 kW daytime block. At night the plant demand falls, yet the source also falls to 460 kW. The pump cannot supply the entire 740 kW remaining heat demand at a COP of 2.9.

Compute source-limited pump output first. The pump delivers 702.11 kW of heat, drawing 242.11 kW of electricity. Resistance backup supplies the remaining 37.89 kW of heat and draws 38.67 kW. With 810 kW of other demand, overnight electricity is 1,090.77 kW. Neglecting the backup would substantially overstate the recharge opportunity.

![EST20 · Capstone · Constrained energy supply](EST20_detail.svg)

A weekly surplus clears only the energy screen. The hourly dispatch must still pass.

## Use a weekly energy test to reject impossible designs

Through the outer plant boundary, every kilowatt-hour consumed must be purchased, generated locally or drawn from a decrease in inventory. Repeating the same operating week requires restoration of that inventory. A fully charged store can conceal an energy deficit for one demonstration while leaving the following week short.

Sum the excesses above the import ceiling. In a separate account, sum the unused import capability below it. Charging and discharge losses reduce the fraction that returns to the load. No dispatch can overturn a failed test under these fixed assumptions. A passing test only permits the next investigation.

![EST20 · Capstone · Constrained energy supply](EST20_study.svg)

Vary Real import ceiling with the remaining inputs fixed at A or B. Markers show the two specified cases. A single blue line means both curves coincide at the sampled points. A higher import ceiling reduces both the weekly deficit and peak discharge power. At 1,127 kW a small weekly surplus remains, yet the peak still needs 79.25 kW from storage.

## Bring time and location back into the design

The design week repeats one day seven times. Each day has two morning peak hours, nine daytime hours and two evening peak hours. These form a single 13-hour stretch requiring discharge at the revised limit. The recharge opportunity crosses midnight. An independently initialized daily calculation can silently supply energy at midnight that the charger never purchased.

Place each electrical store at its actual bus. Locate a thermal store relative to recovery, the heat pump and the user exchanger. A kilowatt-hour of heat out of the tank displaces a different electrical load depending on whether it replaces pump output or resistance backup. Model the marginal machine that actually responds.

![A smaller weekly deficit can still hide a long discharge](EST20_principle.svg)

**Figure 4 · A smaller weekly deficit can still hide a long discharge.** At the 1,127 kW import ceiling, the two peak blocks and the nine intervening hours form a continuous 13-hour discharge. Each day needs 355.25 kWh AC. A battery must also absorb enough energy in the 11 remaining hours and satisfy the end-state test.

## Give the recommendation a chance to fail

Record selected capacities, minimum inventory, charging rule and operating priorities before examining the validation week. Use the hourly COP and source bounds in the file. The assumed service temperature still needs field confirmation. Retain the first failed interval, the missing AC input and its cause. Allocate any shortfall between electrical and thermal users only after stating a priority rule. A redesigned alternative should be reported separately from the original forecast.

Compare investment options only for a common level of service. An apparently cheaper plant may have deferred loads, violated the process temperature requirement or borrowed inventory from the next week. If a candidate fails, show the minimum change that restores one constraint and check whether another now binds.

An energy result does not approve a battery site. A failing lithium-ion cell can go into thermal runaway. It then heats nearby cells and releases toxic and flammable gas, which can burn or explode. Fire-safety specialists must review the site before it is chosen. Their review must include gas detection and venting, fire protection, and separation from people, buildings and process equipment. The outage test also assumes that the plant is disconnected from the utility. Qualified electrical staff must verify that the isolating device is open before the plant runs alone. Otherwise it can energize a line that workers believe is dead.

![Challenge the frozen design twice](EST20_decision.svg)

**Figure 5 · Challenge the frozen design twice.** The 1,127 kW upgrade and 1,250 kWh battery clear the design-week non-depletion test. Winter demand still requires up to 1,415.28 kW before dispatch. A separate four-hour isolation test at hour 18 removes grid support and leaves 180 kW of critical load.

![Operating map · Weekly deficit after recharge](EST20_map.svg)

**Figure 6 · Two-input study.** Hold the remaining controls at case A. Read across for Real import ceiling and vertically for Charging efficiency. Require enough potential recharge to cover weekly AC deficits. Hourly delivery must still be checked. Diagonal shading identifies points that miss the stated test. The line interpolates between grid points.

## Scope

This three-block screen uses the all-electric EST20 design week with constant efficiencies, no self-discharge or feeder loss and identical starting and ending inventory. The 28, 63 and 77 hours are totals, not contiguous intervals. A successful energy screen still needs ordered dispatch, temperature and branch checks.

## Equations and units

| Symbol | Quantity | Unit | Python |
|---|---|---|---|
| $G$ | Real import ceiling | kW | grid |
| $\eta_c$ | Charging efficiency | 1 | charge |
| $\eta_d$ | Discharge efficiency | 1 | discharge |
| $P_x$ | Additional peak auxiliaries | kW | extra |
| $P_s$ | Daytime electrical reduction | kW | save |
| $P_h$ | Peak block demand | kW | peak |
| $P_d$ | Day block demand | kW | day |
| $P_n$ | Night block demand | kW | night |
| $P_b$ | Peak AC discharge needed | kW | over |
| $E_d$ | Weekly AC deficit | kWh | deficit |
| $E_c$ | AC recharge headroom | kWh | spare |
| $E_r$ | Maximum AC return | kWh | returnable |
| $M$ | Weekly deficit after recharge | kWh | gap |
| $E_m$ | Additional AC input needed | kWh | makeup |

Each duration in the weekly sum multiplies kW to give kWh. Both sides of the comparison must be referred to the same AC meter.

$$
P_h=1206.25+P_x
$$

The design week contains 28 high-load hours at 1,206.25 kW before any added electrical auxiliaries.

$$
P_d=1131.25-P_s
$$

For 63 hours the reference demand is 1,131.25 kW. Apply only verified electrical savings coincident with this block.

$$
P_n=810+\frac{460}{1.9}+\frac{740-\frac{460\cdot 2.9}{1.9}}{0.98}
$$

The 77 overnight hours draw 810 kW of base and chiller power. A 460 kW source at heating COP 2.9 limits the pump. Meet the rest of the 740 kW heat duty with 98% resistance heating.

$$
P_b=P_h-G
$$

This peak always exceeds the selected ceiling. Check inverter power separately from energy.

$$
E_d=28\cdot P_b+63\cdot \max\left(0,P_d-G\right)+77\cdot \max\left(0,P_n-G\right)
$$

Multiply each positive excess by the hours in its block. The high block lasts 28 hours.

$$
E_c=63\cdot \max\left(0,G-P_d\right)+77\cdot \max\left(0,G-P_n\right)
$$

Only below-limit intervals offer recharge. Count each block on the correct side of the limit.

$$
E_r=E_c\cdot \eta_c\cdot \eta_d
$$

Apply each one-way efficiency once. This optimistic bound assumes enough converter and inventory capacity.

$$
M=E_d-E_r
$$

A positive value rejects a repeatable grid-only battery schedule. A negative value represents spare potential, not forced charging.

$$
E_m=\frac{\max\left(0,M\right)}{\eta_c\cdot \eta_d}
$$

If the missing energy arrived solely through extra charging, the efficiency product would apply again to that extra input.

## Derivation

### Reduce the source constraint to an electrical load

For heating COP $k>1$, pump output $H$ draws $H/k$ electrical power and $H(1-1/k)$ from the source. A source ceiling $S$ gives $H\le Sk/(k-1)$. With residual heat $D$, take $H=\min[D,Sk/(k-1)]$. Total heating electricity is $H/k+(D-H)/0.98$. This relation changes slope when the source becomes limiting.

### Eliminate the inventory from the weekly bound

Let $C$ be AC charging energy actually purchased and $E_d$ the required AC discharge. With a repeating inventory, $\eta_c C-E_d/\eta_d=0$. Available headroom constrains $C\le E_c$, hence $E_d\le\eta_c\eta_d E_c$. Even at perfect efficiency case A is short by $4943.75-710.45=4233.30$ kWh. Any extra storage loss makes the requirement stricter.

### Find the first energy-feasible ceiling

With no load changes, a uniform increase $x$ in kW lowers the deficit by $91x$ kWh and raises headroom by $77x$ kWh until a block switches sides. Solve $4943.75-91x=0.9025(710.4511+77x)$. This gives $x=26.81$ kW. The new limit is below 1,131.25 kW and above the night demand, so both hour counts remain valid. Recompute the piecewise balance after any larger change.

## Go deeper

### Obtain a chronological capacity bound

At 1,127 kW the store must supply $4(79.25)+9(4.25)=355.25$ kWh AC during a continuous production stretch. Internal usable energy must reach $355.25/0.95=373.95$ kWh. At an 80% usable fraction the beginning-of-life rating is at least 467.43 kWh before degradation, reserve or auxiliary penalties. The actual converter must also accommodate the peak and the recharge schedule.

### Build an equal-service thermal alternative

At the original limit a 106.25 kW peak electrical gap corresponds to 340 kW of delivered heat if it displaces heat-pump output at COP 3.2. Two consecutive hours require 680 kWh thermal. An ideal water store with a usable 20 K difference would require $680\times3600/(4.18\times20)=29282$ kg of water, approximately 29.3 m³ at 1,000 kg/m³. Check the exchanger approach and identify a credible source of recharge before claiming this saving.

### Expose the narrow operating margin

Case B needs 355.25 kWh AC per day and a round-trip efficiency of 0.9025. It needs 393.63 kWh of charging purchases over 11 hours, averaging about 35.78 kW. The available night margin is only 36.23 kW. A 1 kW overnight auxiliary over 77 hours reduces potential weekly return by 69.49 kWh, more than the initial 30.73 kWh surplus. This sensitivity can reverse the decision.

## Keep the existing 1,100 kW limit

The plant electrifies heat and retains resistance backup. Assume no onsite generation and require the battery to finish each week at its starting inventory.

- Real import ceiling  $G=1100\,\text{kW}$
- Charging efficiency  $\eta_c=0.95$
- Discharge efficiency  $\eta_d=0.95$
- Additional peak auxiliaries  $P_x=0\,\text{kW}$
- Daytime electrical reduction  $P_s=0\,\text{kW}$

### Peak block demand

The design week contains 28 high-load hours at 1,206.25 kW before any added electrical auxiliaries.

$$
P_h=1206.25+P_x
$$

$$
P_h\approx 1206.25+0
$$

$$
P_h\approx 1206.25\,\text{kW}
$$

### Day block demand

For 63 hours the reference demand is 1,131.25 kW. Apply only verified electrical savings coincident with this block.

$$
P_d=1131.25-P_s
$$

$$
P_d\approx 1131.25-0
$$

$$
P_d\approx 1131.25\,\text{kW}
$$

### Night block demand

The 77 overnight hours draw 810 kW of base and chiller power. A 460 kW source at heating COP 2.9 limits the pump. Meet the rest of the 740 kW heat duty with 98% resistance heating.

$$
P_n=810+\frac{460}{1.9}+\frac{740-\frac{460\cdot 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 810+\frac{460}{1.9}+\frac{740-\frac{460\times 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 1090.7734\,\text{kW}
$$

### Peak AC discharge needed

This peak always exceeds the selected ceiling. Check inverter power separately from energy.

$$
P_b=P_h-G
$$

$$
P_b\approx 1206.25-1100
$$

$$
P_b\approx 106.25\,\text{kW}
$$

### Weekly AC deficit

Multiply each positive excess by the hours in its block. The high block lasts 28 hours.

$$
E_d=28\cdot P_b+63\cdot \max\left(0,P_d-G\right)+77\cdot \max\left(0,P_n-G\right)
$$

$$
E_d\approx 28\times 106.25+63\times \max\left(0,1131.25-1100\right)+77\times \max\left(0,1090.7734-1100\right)
$$

$$
E_d\approx 4943.75\,\text{kWh}
$$

### AC recharge headroom

Only below-limit intervals offer recharge. Count each block on the correct side of the limit.

$$
E_c=63\cdot \max\left(0,G-P_d\right)+77\cdot \max\left(0,G-P_n\right)
$$

$$
E_c\approx 63\times \max\left(0,1100-1131.25\right)+77\times \max\left(0,1100-1090.7734\right)
$$

$$
E_c\approx 710.45113\,\text{kWh}
$$

### Maximum AC return

Apply each one-way efficiency once. This optimistic bound assumes enough converter and inventory capacity.

$$
E_r=E_c\cdot \eta_c\cdot \eta_d
$$

$$
E_r\approx 710.45113\times 0.95\times 0.95
$$

$$
E_r\approx 641.18214\,\text{kWh}
$$

### Weekly deficit after recharge

A positive value rejects a repeatable grid-only battery schedule. A negative value represents spare potential, not forced charging.

$$
M=E_d-E_r
$$

$$
M\approx 4943.75-641.18214
$$

$$
M\approx 4302.5679\,\text{kWh}
$$

### Additional AC input needed

If the missing energy arrived solely through extra charging, the efficiency product would apply again to that extra input.

$$
E_m=\frac{\max\left(0,M\right)}{\eta_c\cdot \eta_d}
$$

$$
E_m\approx \frac{\max\left(0,4302.5679\right)}{0.95\times 0.95}
$$

$$
E_m\approx 4767.3882\,\text{kWh}
$$

The week needs 4,943.75 kWh above the ceiling but offers only 710.45 kWh of charging opportunity. After conversion only 641.18 kWh returns. The 4,302.57 kWh gap rules out a recurring grid-only battery solution at any capacity for this demand.

## Try a 1,127 kW limit

Keep the thermal duties, demand pattern and one-way efficiencies fixed. Increase the import ceiling by 27 kW and test whether the service is now assured.

- Real import ceiling  $G=1127\,\text{kW}$
- Charging efficiency  $\eta_c=0.95$
- Discharge efficiency  $\eta_d=0.95$
- Additional peak auxiliaries  $P_x=0\,\text{kW}$
- Daytime electrical reduction  $P_s=0\,\text{kW}$

### Peak block demand

The design week contains 28 high-load hours at 1,206.25 kW before any added electrical auxiliaries.

$$
P_h=1206.25+P_x
$$

$$
P_h\approx 1206.25+0
$$

$$
P_h\approx 1206.25\,\text{kW}
$$

### Day block demand

For 63 hours the reference demand is 1,131.25 kW. Apply only verified electrical savings coincident with this block.

$$
P_d=1131.25-P_s
$$

$$
P_d\approx 1131.25-0
$$

$$
P_d\approx 1131.25\,\text{kW}
$$

### Night block demand

The 77 overnight hours draw 810 kW of base and chiller power. A 460 kW source at heating COP 2.9 limits the pump. Meet the rest of the 740 kW heat duty with 98% resistance heating.

$$
P_n=810+\frac{460}{1.9}+\frac{740-\frac{460\cdot 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 810+\frac{460}{1.9}+\frac{740-\frac{460\times 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 1090.7734\,\text{kW}
$$

### Peak AC discharge needed

This peak always exceeds the selected ceiling. Check inverter power separately from energy.

$$
P_b=P_h-G
$$

$$
P_b\approx 1206.25-1127
$$

$$
P_b\approx 79.25\,\text{kW}
$$

### Weekly AC deficit

Multiply each positive excess by the hours in its block. The high block lasts 28 hours.

$$
E_d=28\cdot P_b+63\cdot \max\left(0,P_d-G\right)+77\cdot \max\left(0,P_n-G\right)
$$

$$
E_d\approx 28\times 79.25+63\times \max\left(0,1131.25-1127\right)+77\times \max\left(0,1090.7734-1127\right)
$$

$$
E_d\approx 2486.75\,\text{kWh}
$$

### AC recharge headroom

Only below-limit intervals offer recharge. Count each block on the correct side of the limit.

$$
E_c=63\cdot \max\left(0,G-P_d\right)+77\cdot \max\left(0,G-P_n\right)
$$

$$
E_c\approx 63\times \max\left(0,1127-1131.25\right)+77\times \max\left(0,1127-1090.7734\right)
$$

$$
E_c\approx 2789.4511\,\text{kWh}
$$

### Maximum AC return

Apply each one-way efficiency once. This optimistic bound assumes enough converter and inventory capacity.

$$
E_r=E_c\cdot \eta_c\cdot \eta_d
$$

$$
E_r\approx 2789.4511\times 0.95\times 0.95
$$

$$
E_r\approx 2517.4796\,\text{kWh}
$$

### Weekly deficit after recharge

A positive value rejects a repeatable grid-only battery schedule. A negative value represents spare potential, not forced charging.

$$
M=E_d-E_r
$$

$$
M\approx 2486.75-2517.4796
$$

$$
M\approx -30.729643\,\text{kWh}
$$

### Additional AC input needed

If the missing energy arrived solely through extra charging, the efficiency product would apply again to that extra input.

$$
E_m=\frac{\max\left(0,M\right)}{\eta_c\cdot \eta_d}
$$

$$
E_m\approx \frac{\max\left(0,(-30.729643)\right)}{0.95\times 0.95}
$$

$$
E_m\approx 0\,\text{kWh}
$$

The maximum AC return is 2,517.48 kWh against 2,486.75 kWh required. The 30.73 kWh potential surplus clears the weekly energy test. The design still needs at least 79.25 kW of peak AC discharge and a chronological test of reserve, charging power and network loading.

## Lab

Screen a battery, thermal store, hybrid and feeder upgrade against chronological demand. Freeze capacities and control rules before testing winter and outage cases.

Require enough potential recharge to cover weekly AC deficits. Hourly delivery must still be checked.

A reproducible design package, exception log and two-page investment recommendation.

## Plant Reality

### A balanced design week fails in the first winter hour

The 1,127 kW connection appears adequate in the aggregate design-week screen. After losses the available recharge can cover the weekly deficit with only 30.73 kWh to spare. Freeze the 180 kW converter and replay the winter series. The first failure occurs while the battery still has usable charge.

### Physical mechanism

At winter hour zero the plant needs 980 kW of heat after recovery. The low-grade source supplies at most 460 kW. With a heat-pump COP of 2.35, the compressor supplies the difference between source heat and heat delivered. A resistance heater must cover the residual duty. That shift in heat supply increases electrical demand immediately.

### Trace the first failure from heat source to grid

#### 1. Limit heat-pump delivery by available source heat

$$Q_{\rm hp}=Q_s\,\frac{\rm COP}{{\rm COP}-1}$$

$$460(2.35/1.35)$$

$$Q_{\rm hp}=800.74\ \mathrm{kW_{th}}$$

#### 2. Supply the remaining heat at 98% efficiency

$$P_{\rm res}=(Q_L-Q_{\rm hp})/\eta_r$$

$$(980-800.74)/0.98$$

$$P_{\rm res}=182.92\ \mathrm{kW}$$

#### 3. Include base load, refrigeration and compressor power

$$P_L=P_0+Q_c/3+Q_{\rm hp}/{\rm COP}+P_{\rm res}$$

$$750+43.33+340.74+182.92$$

$$P_L=1316.99\ \mathrm{kW}$$

#### 4. Compare with the grid and converter together

$$P_{\rm miss}=P_L-P_g-P_b$$

$$1316.99-1127-180$$

$$P_{\rm miss}=9.99\ \mathrm{kW}$$

### What to measure

Check source flow and temperature change, heat recovery, compressor input and resistance-stage status at the same timestamp. The winter trace ends the first hour with 435.53 kWh stored against a 125 kWh floor. Increasing tank or battery energy alone cannot remove the electrical converter limit at that instant if the heat path is unchanged.

### Operating decision

A further 10 kW would address this first hour only. The small-upgrade case misses 30.83 MWh over the winter week and ends 500 kWh below its starting battery inventory. Require a complete replay with no missed service and restored inventory, followed by the separate four-hour outage test.

## Check your reasoning

### Could that device alone cover a repeating week?

A vendor offers a 2 MWh battery for the unchanged 1,100 kW ceiling.

The recurring AC deficit is 4,302.57 kWh after using all recharge headroom. Even a hypothetical 2 MWh of fully usable initial AC energy cannot close one week. A larger initial inventory could conceal the gap temporarily. Reject the recurring service claim until the energy source changes.

### Does the new design meet the duty?

A revised feeder permits 1,127 kW. The battery can supply 100 kW but its charger can draw only 30 kW.

The discharge rating clears the 79.25 kW peak. Charging purchases cannot exceed 30 × 77 = 2,310 kWh. Conversion returns 2,084.78 kWh against a 2,486.75 kWh requirement, leaving about 401.98 kWh short. Increase charging capability or change the duty.

### Does the weekly energy test now pass?

The integration team proposes a 20 kW electrical saving for all 63 middle-of-day hours at the 1,100 kW limit.

Each of those hours still exceeds the ceiling by 11.25 kW. The deficit falls by 1,260 kWh while charging headroom is unchanged. The remaining weekly gap is 3,042.57 kWh. Savings confined to that block are insufficient at this magnitude.

### Can better charging offset one less kilowatt of import capacity?

Start from case A. Set Real import ceiling = 1126 kW, Charging efficiency = 0.96. Require enough potential recharge to cover weekly AC deficits. Hourly delivery must still be checked.

### Peak block demand

The design week contains 28 high-load hours at 1,206.25 kW before any added electrical auxiliaries.

$$
P_h=1206.25+P_x
$$

$$
P_h\approx 1206.25+0
$$

$$
P_h\approx 1206.25\,\text{kW}
$$

### Day block demand

For 63 hours the reference demand is 1,131.25 kW. Apply only verified electrical savings coincident with this block.

$$
P_d=1131.25-P_s
$$

$$
P_d\approx 1131.25-0
$$

$$
P_d\approx 1131.25\,\text{kW}
$$

### Night block demand

The 77 overnight hours draw 810 kW of base and chiller power. A 460 kW source at heating COP 2.9 limits the pump. Meet the rest of the 740 kW heat duty with 98% resistance heating.

$$
P_n=810+\frac{460}{1.9}+\frac{740-\frac{460\cdot 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 810+\frac{460}{1.9}+\frac{740-\frac{460\times 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 1090.7734\,\text{kW}
$$

### Peak AC discharge needed

This peak always exceeds the selected ceiling. Check inverter power separately from energy.

$$
P_b=P_h-G
$$

$$
P_b\approx 1206.25-1126
$$

$$
P_b\approx 80.25\,\text{kW}
$$

### Weekly AC deficit

Multiply each positive excess by the hours in its block. The high block lasts 28 hours.

$$
E_d=28\cdot P_b+63\cdot \max\left(0,P_d-G\right)+77\cdot \max\left(0,P_n-G\right)
$$

$$
E_d\approx 28\times 80.25+63\times \max\left(0,1131.25-1126\right)+77\times \max\left(0,1090.7734-1126\right)
$$

$$
E_d\approx 2577.75\,\text{kWh}
$$

### AC recharge headroom

Only below-limit intervals offer recharge. Count each block on the correct side of the limit.

$$
E_c=63\cdot \max\left(0,G-P_d\right)+77\cdot \max\left(0,G-P_n\right)
$$

$$
E_c\approx 63\times \max\left(0,1126-1131.25\right)+77\times \max\left(0,1126-1090.7734\right)
$$

$$
E_c\approx 2712.4511\,\text{kWh}
$$

### Maximum AC return

Apply each one-way efficiency once. This optimistic bound assumes enough converter and inventory capacity.

$$
E_r=E_c\cdot \eta_c\cdot \eta_d
$$

$$
E_r\approx 2712.4511\times 0.96\times 0.95
$$

$$
E_r\approx 2473.7554\,\text{kWh}
$$

### Weekly deficit after recharge

A positive value rejects a repeatable grid-only battery schedule. A negative value represents spare potential, not forced charging.

$$
M=E_d-E_r
$$

$$
M\approx 2577.75-2473.7554
$$

$$
M\approx 103.99457\,\text{kWh}
$$

Weekly deficit after recharge = 103.995 kWh. Peak AC discharge needed = 80.25 kW. The selected test fails. Available recharge still falls short. An increase in installed battery capacity cannot remove a recurring deficit.

### Is the weekly test sufficient to guarantee a repeatable schedule?

Start from case B. Set Real import ceiling = 1130 kW, Charging efficiency = 0.88. Require enough potential recharge to cover weekly AC deficits. Hourly delivery must still be checked.

### Peak block demand

The design week contains 28 high-load hours at 1,206.25 kW before any added electrical auxiliaries.

$$
P_h=1206.25+P_x
$$

$$
P_h\approx 1206.25+0
$$

$$
P_h\approx 1206.25\,\text{kW}
$$

### Day block demand

For 63 hours the reference demand is 1,131.25 kW. Apply only verified electrical savings coincident with this block.

$$
P_d=1131.25-P_s
$$

$$
P_d\approx 1131.25-0
$$

$$
P_d\approx 1131.25\,\text{kW}
$$

### Night block demand

The 77 overnight hours draw 810 kW of base and chiller power. A 460 kW source at heating COP 2.9 limits the pump. Meet the rest of the 740 kW heat duty with 98% resistance heating.

$$
P_n=810+\frac{460}{1.9}+\frac{740-\frac{460\cdot 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 810+\frac{460}{1.9}+\frac{740-\frac{460\times 2.9}{1.9}}{0.98}
$$

$$
P_n\approx 1090.7734\,\text{kW}
$$

### Peak AC discharge needed

This peak always exceeds the selected ceiling. Check inverter power separately from energy.

$$
P_b=P_h-G
$$

$$
P_b\approx 1206.25-1130
$$

$$
P_b\approx 76.25\,\text{kW}
$$

### Weekly AC deficit

Multiply each positive excess by the hours in its block. The high block lasts 28 hours.

$$
E_d=28\cdot P_b+63\cdot \max\left(0,P_d-G\right)+77\cdot \max\left(0,P_n-G\right)
$$

$$
E_d\approx 28\times 76.25+63\times \max\left(0,1131.25-1130\right)+77\times \max\left(0,1090.7734-1130\right)
$$

$$
E_d\approx 2213.75\,\text{kWh}
$$

### AC recharge headroom

Only below-limit intervals offer recharge. Count each block on the correct side of the limit.

$$
E_c=63\cdot \max\left(0,G-P_d\right)+77\cdot \max\left(0,G-P_n\right)
$$

$$
E_c\approx 63\times \max\left(0,1130-1131.25\right)+77\times \max\left(0,1130-1090.7734\right)
$$

$$
E_c\approx 3020.4511\,\text{kWh}
$$

### Maximum AC return

Apply each one-way efficiency once. This optimistic bound assumes enough converter and inventory capacity.

$$
E_r=E_c\cdot \eta_c\cdot \eta_d
$$

$$
E_r\approx 3020.4511\times 0.88\times 0.95
$$

$$
E_r\approx 2525.0971\,\text{kWh}
$$

### Weekly deficit after recharge

A positive value rejects a repeatable grid-only battery schedule. A negative value represents spare potential, not forced charging.

$$
M=E_d-E_r
$$

$$
M\approx 2213.75-2525.0971
$$

$$
M\approx -311.34714\,\text{kWh}
$$

Weekly deficit after recharge = -311.347 kWh. Peak AC discharge needed = 76.25 kW. The selected test passes. The surplus is a necessary energy check. Verify converter power, chronological charging windows and closing inventory before committing.

**Pitfall** · Use a weekly average to size the inverter.

A positive weekly energy margin cannot remove an instantaneous overload. Test peak power and inventory in order.

**Pitfall** · Deduct the same heat source once as direct recovery and again as heat-pump source capacity.

Maintain two independently supported stream balances. If recovery competes for the same source, recalculate the residual source limit.

**Pitfall** · Redesign during the validation week and report only the repaired result.

Archive the frozen design first. Preserve failures and distinguish recalibration from independent validation.

## Practice 1

1.1 · Use case A with Real import ceiling set to 1080 kW. Keep the other inputs fixed. Find Weekly deficit after recharge (kWh).

1.2 · Use case A with Real import ceiling set to 1105 kW. Keep the other inputs fixed. Find Weekly deficit after recharge (kWh).

1.3 · Use case A with Real import ceiling set to 1131 kW. Keep the other inputs fixed. Find Weekly deficit after recharge (kWh).

1.4 · Use case A with Real import ceiling set to 1156 kW. Keep the other inputs fixed. Find Weekly deficit after recharge (kWh).

1.5 · Use case A with Real import ceiling set to 1180 kW. Keep the other inputs fixed. Find Weekly deficit after recharge (kWh).

## Practice 2

2.1 · Use case B with Charging efficiency set to 0.8. Keep the other inputs fixed. Find Maximum AC return (kWh).

2.2 · Use case B with Charging efficiency set to 0.85. Keep the other inputs fixed. Find Maximum AC return (kWh).

2.3 · Use case B with Charging efficiency set to 0.9. Keep the other inputs fixed. Find Maximum AC return (kWh).

2.4 · Use case B with Charging efficiency set to 0.94. Keep the other inputs fixed. Find Maximum AC return (kWh).

2.5 · Use case B with Charging efficiency set to 1. Keep the other inputs fixed. Find Maximum AC return (kWh).

## Knowledge check

1. Which inequality rules out a repeating grid-only battery schedule?

- A. The battery has a nonzero reserve.
- B. The charging tariff is lower than the discharge tariff.
- C. Required AC discharge exceeds headroom times both efficiencies.
- D. The net peak occurs in the morning.

2. When must the 91-hour and 77-hour split be recalculated?

- A. The project discount rate changes.
- B. The unit of cost changes.
- C. The weekly data are plotted in another colour.
- D. A load block crosses the import ceiling.

3. Why can a thermal store displace different amounts of electrical power per unit of heat?

- A. The marginal heater can switch between pump and resistance.
- B. Every thermal kilowatt equals one electrical kilowatt.
- C. The feeder always operates at unity power factor.
- D. Heat storage eliminates all auxiliary loads.

4. What should be retained when the winter test fails?

- A. The lowest-cost annual average.
- B. Only the final redesigned capacities.
- C. The original capacities, operating rule and first violation.
- D. A new calibration with winter days mixed into the training data.

5. Given Daytime electrical reduction = 20 kW, find Day block demand.

- A. 641.5805 kW
- B. 1111.25 kW
- C. 1151.25 kW
- D. 1924.741 kW

6. Given Real import ceiling = 1112 kW, Day block demand = 1096.25 kW, Night block demand = 1090.773362 kW, find AC recharge headroom.

- A. 2626.701 kWh
- B. 995.8775 kWh
- C. -642.2011 kWh
- D. 1638.451 kWh

7. Given Weekly AC deficit = 4362.75 kWh, Maximum AC return = 12.580518045 kWh, find Weekly deficit after recharge.

- A. 2511.572 kWh
- B. 7534.715 kWh
- C. 3954.7 kWh
- D. 4350.169 kWh

8. Given AC recharge headroom = 7491.7011278 kWh, Charging efficiency = 0.96, Discharge efficiency = 0.86, find Maximum AC return.

- A. 6442.863 kWh
- B. 6185.148 kWh
- C. 8362.829 kWh
- D. 6711.316 kWh

## Research extension

Submit a plant single-line diagram, a heat network and an interval ledger for the all-electric baseline, battery, thermal store, hybrid and reinforcement cases. Freeze the controls before the winter test. Record the first violation, unserved energy, ending inventory and sensitivity to lost source heat. Defend the least-cost feasible alternative in a two-page memo and identify the measurement most likely to reverse it.

## References

- [PyPSA storage optimization and cyclic energy constraints](https://docs.pypsa.org/latest/user-guide/optimization/storage/)
- [REopt Web Tool User Manual on technology sizing and dispatch](https://reopt.nlr.gov/tool/reopt-user-manual.pdf)

# Energy System Fundamentals


## ESF01 · System boundaries and useful services

Why can two correct efficiency reports disagree?

### A boiler replacement or an insulation repair?

A starch factory heats slurry before it reaches a holding vessel. The production engineer wants to know whether renewing the boiler burner will release enough capacity for a second shift. The maintenance engineer suspects a long exposed steam main. Both can explain a high fuel bill. Begin at the vessel and specify the heat needed to lift a measured feed rate from its inlet temperature to the required holding temperature. Define the product tonnes on a consistent solids basis. A more dilute slurry can change the heating duty per tonne of starch without any equipment deterioration.

Suppose a matched production run needs 900 kW of useful heating at 3 t/h of accepted product. Each tonne then requires 300 kWh at the vessel. Check this figure independently against the slurry flow, its mean specific heat and the measured temperature rise. If the vessel also boils water, include the vaporization duty. The heating service is defined by the state change the product must undergo. A meter on the boiler gas line sees that service only after the burner and distribution network have taken their shares.

![Steam crosses the boiler boundary but stays inside the plant. The two losses occur in series. Only the duty delivered at the user counts as useful heat.](ESF01_equipment.svg)

Steam crosses the boiler boundary but stays inside the plant. The two losses occur in series. Only the duty delivered at the user counts as useful heat.

### Build the balance from observable quantities

Follow the steam through a jacket that drains condensate continuously. A kilogram enters with specific enthalpy hₛ and leaves with hᵣ. In steady operation without shaft work or appreciable velocity changes, the energy released per kilogram is hₛ − hᵣ. A flow of 0.40 kg/s with a 2,250 kJ/kg drop releases 900 kW. Heat escaping through the jacket insulation would reduce the share reaching the slurry. An engineer using the steam measurement as a proxy for useful heating must establish that such losses are negligible or estimate them separately.

Trace condensate back to the boiler before choosing a reference. If its temperature falls along the return main, the boiler must supply additional heat to restore the original state. The drop on that line belongs in the distribution account when the boundary encloses both supply and return. If a vent releases flash steam, carry the escaping mass and its enthalpy through the balance. The lesson combines these mechanisms in one measured loss fraction. It cannot distinguish a return problem from a supply problem unless you add observations between the two ends.

![Locating a heat shortfall. The two steam readings separate the boiler loss from the loss between the boiler and the process.](ESF01_detail.svg)

Locating a heat shortfall. The two steam readings separate the boiler loss from the loss between the boiler and the process.

**Can the plant lose four efficiency points while the boiler stays at 80%?**

For this separate case A test, verify product heating independently of throughput. Hold fuel at 1,500 kW on a lower heating value basis and keep production fixed. In the test only the fraction of steam duty lost in distribution changes.

#### 1. Set the boiler boundary

The steam duty at the boiler outlet is the common basis for both line losses.

$$
Q_s=F\eta_b
$$

$$
Q_s=1500\times0.80
$$

$$
Q_s=1200\,\mathrm{kW}
$$



#### 2. Locate the incremental loss

Subtract the original distribution fraction from the test fraction. Multiplying by purchased fuel here would overstate the loss.

$$
L_2-L_1=Q_s(d_2-d_1)
$$

$$
\Delta L=1200(0.15-0.10)
$$

$$
\Delta L=60\,\mathrm{kW}
$$



#### 3. Recalculate delivered efficiency

The user now receives 60 kW less than the reference 1,080 kW. Compare both at the fuel meter. A fixed boiler output points to the distribution boundary, but does not identify which fitting failed.

$$
\eta_2=\frac{Q_s(1-d_2)}{F}
$$

$$
\eta_2=\frac{1200(1-0.15)}{1500}
$$

$$
\eta_2=0.68=68\%
$$



### Solve for the input the plant actually needs

For the 900 kW service, suppose the boiler converts 80% of fuel energy into steam duty and the main loses 10% of that duty. The steam plant must supply 900/0.90 = 1,000 kW. Fuel demand is then 1,000/0.80 = 1,250 kW. Purchased energy intensity reaches 416.7 kWh/t. The apparent excess over the 300 kWh/t process requirement consists of 250 kW rejected at the boiler and 100 kW dissipated between the boiler and vessel, each divided by the same 3 t/h.

Now compare two proposals at the same product rate. Raising boiler efficiency to 84% cuts fuel to 1,190.5 kW. Cutting line losses to 5% while retaining the original boiler reduces fuel to 1,184.2 kW. The insulation project saves slightly more fuel under these assumptions. Their estimated difference is just 6.3 kW, roughly half a percent of the original firing rate. A one percent bias affecting only one fuel test could change the ranking. Specify a measurement plan before treating that small advantage as a purchasing recommendation.

![Case A. The two loss streams and useful duty close to the fuel input.](ESF01_study.svg)

Case A. The two loss streams and useful duty close to the fuel input.

### Separate a steady heat leak from a proportional loss

Why might a 10% distribution loss become 20% after production slows? A hot pipe at nearly constant internal temperature can lose almost the same heat per hour across several production rates. The first approximation to its loss is the overall conductance times the pipe-to-ambient temperature difference. At 1,000 kW of steam duty a 100 kW loss represents 10%. At 500 kW the same leak consumes 20%, leaving only 400 kW at the user. Keeping the model control at 10% would predict 450 kW.

A leak through a valve and a heat leak through insulation also respond differently to changes in operating pressure, weather and shutdown practice. Plot measured distribution loss in kW against steam duty during stable periods. A nearly horizontal trend supports a fixed-loss model over that range. A line through the origin supports a fractional representation. A positive intercept and positive slope suggest both mechanisms are present. Avoid extrapolating a fixed loss below the duty required to hold the main hot. At that point its temperature changes and so does the governing balance.

### Design the test that could change the decision

For the burner trial, hold slurry concentration, inlet temperature, final temperature and accepted production rate within agreed bands. Record condensate flow and return temperature along with fuel and steam. For the insulation trial, repeat at more than one production rate and record ambient conditions on the exposed run. A steady boiler efficiency combined with a lower distribution loss at the same temperature difference supports the insulation explanation. An apparent improvement that disappears once the return temperature is matched points to a different cause.

Carry both the process and purchase intensities into the recommendation. If useful heat per tonne falls because warmer feed enters the plant, establish how that feed became warmer and whether another unit paid for it. If a second shift adds long periods at low throughput, apply the measured loss law to each period. A project that performs best during the busiest hour can rank second over a year. Estimate the annual fuel difference and its uncertainty before comparing installation outages, maintenance costs and available capacity.

### Account for a tank that is still warming up

A boiler delivers 1,200 kW into an insulated hot-water tank for 20 minutes. The process draws 900 kW. Over that interval the inlet carries 400 kWh and the outlet carries 300 kWh. A steady balance would assign 100 kWh to losses. If the tank contains 10,000 kg of well-mixed water, that apparent loss would instead raise its temperature by approximately 8.6 K. Measure both end states before closing the account.

Repeat the calculation over a complete production cycle. When the inventory returns to the same mass and temperature, its net contribution disappears. If production was interrupted, divide by the tonnes that passed inspection during that same interval. A lower hourly firing rate can still leave a higher fuel intensity when the denominator falls faster.

### Compare the worked cases

The boiler delivers 1,200 kW but distribution removes a further 120 kW. The product receives 360 kWh per tonne. Compare that figure with the purchased 500 kWh/t before assigning blame to the boiler.

Higher throughput lowers purchased intensity even while the larger fuel rate raises total consumption. Lower pipe loss improves the fraction reaching production.

**Case A**

Fuel on LHV basis 1500 kW · Boiler efficiency 80 % · Distribution loss 10 % · On-spec output 3 t/h

#### 1. Steam duty

Apply the boiler efficiency to the fuel input on the lower heating value basis.

$$
Q_s=F\,\eta_b
$$

$$
Q_s=1500\times 0.8
$$

$$
Q_s=1200\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $1500\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $80\% = 0.8$

#### 2. Boiler losses

The remainder leaves the boiler without entering the steam circuit.

$$
L_b=F-Q_s
$$

$$
L_b=1500-1200
$$

$$
L_b=300\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $1500\,\mathrm{kW}$  
$Q_s$ · Steam duty · $1200\,\mathrm{kW}$

#### 3. Distribution losses

Apply the distribution loss to the steam duty leaving the boiler.

$$
L_d=Q_s\,d
$$

$$
L_d=1200\times 0.1
$$

$$
L_d=120\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $1200\,\mathrm{kW}$  
$d$ · Distribution loss · $10\% = 0.1$

#### 4. Useful process heat

Subtract the line loss once, at the process boundary.

$$
Q_u=Q_s-L_d
$$

$$
Q_u=1200-120
$$

$$
Q_u=1080\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $1200\,\mathrm{kW}$  
$L_d$ · Distribution losses · $120\,\mathrm{kW}$

#### 5. Site efficiency

Compare useful heat with purchased fuel over the same interval.

$$
\eta_s=\frac{Q_u}{F}
$$

$$
\eta_s=\frac{1080}{1500}
$$

$$
\eta_s=0.72\;=\;72\,\%
$$

$Q_u$ · Useful process heat · $1080\,\mathrm{kW}$  
$F$ · Fuel on LHV basis · $1500\,\mathrm{kW}$

#### 6. Purchased intensity

Divide the rate of fuel use by the rate of on-spec production.

$$
I=\frac{F}{R}
$$

$$
I=\frac{1500}{3}
$$

$$
I=500\,\mathrm{kWh/t}
$$

$F$ · Fuel on LHV basis · $1500\,\mathrm{kW}$  
$R$ · On-spec output · $3\,\mathrm{t/h}$

#### 7. Useful intensity

Use only heat that reaches the product in the numerator.

$$
I_u=\frac{Q_u}{R}
$$

$$
I_u=\frac{1080}{3}
$$

$$
I_u=360\,\mathrm{kWh/t}
$$

$Q_u$ · Useful process heat · $1080\,\mathrm{kW}$  
$R$ · On-spec output · $3\,\mathrm{t/h}$

**Case B**

Fuel on LHV basis 1950 kW · Boiler efficiency 88 % · Distribution loss 5 % · On-spec output 4 t/h

#### 1. Steam duty

Apply the boiler efficiency to the fuel input on the lower heating value basis.

$$
Q_s=F\,\eta_b
$$

$$
Q_s=1950\times 0.88
$$

$$
Q_s=1716\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $88\% = 0.88$

#### 2. Boiler losses

The remainder leaves the boiler without entering the steam circuit.

$$
L_b=F-Q_s
$$

$$
L_b=1950-1716
$$

$$
L_b=234\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$  
$Q_s$ · Steam duty · $1716\,\mathrm{kW}$

#### 3. Distribution losses

Apply the distribution loss to the steam duty leaving the boiler.

$$
L_d=Q_s\,d
$$

$$
L_d=1716\times 0.05
$$

$$
L_d=85.8\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $1716\,\mathrm{kW}$  
$d$ · Distribution loss · $5\% = 0.05$

#### 4. Useful process heat

Subtract the line loss once, at the process boundary.

$$
Q_u=Q_s-L_d
$$

$$
Q_u=1716-85.8
$$

$$
Q_u=1630.2\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $1716\,\mathrm{kW}$  
$L_d$ · Distribution losses · $85.8\,\mathrm{kW}$

#### 5. Site efficiency

Compare useful heat with purchased fuel over the same interval.

$$
\eta_s=\frac{Q_u}{F}
$$

$$
\eta_s=\frac{1630.2}{1950}
$$

$$
\eta_s=0.836\;=\;83.6\,\%
$$

$Q_u$ · Useful process heat · $1630.2\,\mathrm{kW}$  
$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$

#### 6. Purchased intensity

Divide the rate of fuel use by the rate of on-spec production.

$$
I=\frac{F}{R}
$$

$$
I=\frac{1950}{4}
$$

$$
I=487.5\,\mathrm{kWh/t}
$$

$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$  
$R$ · On-spec output · $4\,\mathrm{t/h}$

#### 7. Useful intensity

Use only heat that reaches the product in the numerator.

$$
I_u=\frac{Q_u}{R}
$$

$$
I_u=\frac{1630.2}{4}
$$

$$
I_u=407.55\,\mathrm{kWh/t}
$$

$Q_u$ · Useful process heat · $1630.2\,\mathrm{kW}$  
$R$ · On-spec output · $4\,\mathrm{t/h}$

### Two losses act in series

Find the boiler efficiency needed to offset a five-point distribution loss. Moving along one colour band keeps delivered heat nearly fixed. A five-point improvement at the burner is worth less at the process once some of that additional steam is lost.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF01_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Boiler efficiency (%) · 80 → 85

Distribution loss (%) · 10 → 15

Site efficiency (%) · 72 → 72.25

[Map data](ESF01_map.csv)

### Predict the outcome

If the steam line loses another five percentage points at fixed fuel rate, which intensity stays constant?

The product rate is an independent input. Purchased intensity stays fixed, but delivered heat per tonne falls. Recheck whether the assumed product rate could still be sustained.

### Core equations

A boiler test ends at the steam flange. A production manager cares about the heat that reaches a vessel while saleable material is moving through it. Steam leaking between those locations has crossed the first boundary as a useful output. At the second boundary it becomes a loss. The instrument readings can agree exactly while the reported efficiencies differ.

$$Q_s=F\eta_b,\qquad Q_u=Q_s(1-d),\qquad I=F/R$$

- $Q_s$ — Steam duty (kW)
- $F$ — Fuel input on LHV basis (kW)
- $\eta_b$ — Boiler efficiency (fraction)
- $Q_u$ — Useful heat (kW)
- $d$ — Distribution loss fraction (–)
- $I$ — Purchased intensity (kWh/t)
- $R$ — Product rate (t/h)

Follow one unit of fuel. A fraction leaves as steam enthalpy above the feedwater reference. The distribution system loses a fraction of that smaller stream. Adding the two percentage losses as though both were fractions of fuel overstates the penalty. Draw two nested control volumes, label the connecting arrow and strike it out when combining the balances. This cancellation is the simplest way to prevent double counting.

Throughput introduces a second denominator. Dividing purchased power by tonnes per hour gives specific consumption. Reducing rejects improves this metric even if the boiler never changes. A batch inventory also stores energy, so align the audit window with equal initial and final inventory or retain the accumulation term. Here the water and steam circuit operates steadily. The chosen fuel rate excludes upstream extraction and electricity for auxiliaries.

### Derivation

**Eliminate internal transfers**

Let L_b and L_dist denote the rates rejected by the boiler and distribution circuit. For two steady control volumes the balances are F − Qₛ − L_b = 0 and Qₛ − Qᵤ − L_dist = 0. Add them to remove the internal service Qₛ. Dividing by F gives a useful fraction of 1 − L_b/F − L_dist/F. Both losses now share a denominator.

**Recover the fuel requirement**

The measured line fraction d is L_dist/Qₛ, hence L_dist/F = dη_b. The boiler loss fraction is 1 − η_b. Substitution gives Qᵤ/F = η_b(1 − d). For a required process intensity J = Qᵤ/R, invert the expression to obtain I = J/[η_b(1 − d)]. This inversion holds the service fixed while technology changes. It requires positive product flow and nonzero delivery efficiency.

**Estimate local sensitivity**

Take logarithms of the expression for I. At fixed J, a small change gives ΔI/I ≈ −Δη_b/η_b + Δd/(1 − d). Near η_b = 0.80 and d = 0.10, one percentage point of boiler improvement saves roughly 1.25% of fuel. One point less line loss saves about 1.11%. Use the exact ratio for large changes or when both projects proceed together.

Write the first balance as F = Qs + Lb. With ηb defined by Qs/F, the rejected duty is F(1 − ηb).

The second balance gives Qu = Qs − dQs. Substitute Qs from the first boundary and divide by F to get site efficiency ηb(1 − d). Convert both percentage controls to fractions first.

Integrate F and R over the same interval. At steady operation the duration cancels in their ratio. For changing operation divide the two integrals, since averaging hourly ratios overweights low-throughput periods.

### Does a lower fuel bill prove better conversion?

Start with a steady boiler delivering 800 kW of steam duty from 1,000 kW of fuel. A flowmeter downstream of the distribution header records 720 kW delivered to dryers. The boiler efficiency is 80%, but useful process heat divided by fuel is only 72%. Now let demand stay constant while a charged thermal store supplies 90 kW to the header. Keep distribution losses fixed at 80 kW. The boiler must deliver 710 kW, so at the same efficiency it burns 887.5 kW. The apparent ratio of useful heat to current fuel rises to 81.1%. Where did the improvement come from? The store has lost 90 kWh after one hour, even with perfect discharge. Compare periods beginning and ending at the same inventory, or price and account for the stored energy separately. The observed fuel reduction alone says nothing about improved boiler conversion.

**Infer a loss law from two tests**

A second steam main delivers 360 kW when its inlet duty is 450 kW and 835 kW at 950 kW. Losses are therefore 90 and 115 kW. Assume steady pipe temperature and fit L = a + bQₛ. The slope is 25/500 = 0.05 and the intercept is 90 − 0.05 × 450 = 67.5 kW.

**Test an operating point between measurements**

For 600 kW at the user, solve 600 = 0.95Qₛ − 67.5. The required steam duty is 702.63 kW, so an 82% boiler needs 856.87 kW of fuel. The low-load loss fraction alone would predict 600/(0.80 × 0.82) = 914.63 kW. That overstates demand by about 57.8 kW.

**Value the proposed repair**

If insulation halves only the fixed term, the corrected steam duty becomes (600 + 33.75)/0.95 = 667.11 kW. The resulting fuel saving is 43.32 kW, or 173.3 MWh across 4,000 matched hours. Verify the fitted loss at a third load and repeat after repair. Two measurements determine the two coefficients exactly but leave no independent evidence of fit.

### The missing shift change

A blanching line reports an efficiency improvement after operators move its cleaning cycle to the night shift. The steam historian counts the production shift only. The boiler gas meter runs continuously. Condensate returns through a common tank that stores heat between shifts. Draw the boundary around both shifts and mark each point where fuel, electricity, product and waste cross it. Log the tank level and temperature at the beginning and end, then compare matched batches at the same outlet temperature and moisture. A lower day-shift reading may simply mean the plant paid for its heat earlier.

### Check your reasoning

**A boiler takes 1,000 kW of fuel and supplies 820 kW of steam heat. A line receives 738 kW after distribution. Can the boiler efficiency describe the whole system?**

- Boiler efficiency = 820 ÷ 1,000 = 82%.
- Distribution efficiency = 738 ÷ 820 = 90%.
- Multiply the two fractions. Site efficiency = 0.82 × 0.90 = 73.8%. The losses sum to 262 kW.

Both efficiencies describe valid boundaries. Using 82% at the point of use overstates delivered heat by 82 kW.

**A 600 kW heater runs for 45 minutes. The product absorbs 380 kWh. Is the difference entirely a loss if the tank stores 40 kWh more than it did at startup?**

- Convert run time to 45 ÷ 60 = 0.75 h.
- Input = 600 × 0.75 = 450 kWh. The apparent gap is 70 kWh.
- Subtract the inventory rise. Net unaccounted energy = 450 − 380 − 40 = 30 kWh.

Only 30 kWh remains to explain through losses or meter error. Check the tank state again at the next batch start.

**A new line uses 920 kWh per shift for 8 t of conforming product. The previous line used 1,000 kWh for 10 t. Did specific use improve?**

- The meter total fell by (1,000 − 920) ÷ 1,000 = 8%.
- Original intensity = 1,000 ÷ 10 = 100 kWh/t. Revised intensity = 920 ÷ 8 = 115 kWh/t.
- Relative change = (115 − 100) ÷ 100 = 15%.

The specific use increased. Compare equal throughput before attributing the change to equipment performance.

**Find useful process heat (kW).**

Fuel on LHV basis 2525 kW · Boiler efficiency 80 % · Distribution loss 10 % · On-spec output 3 t/h

#### 1. Steam duty

Apply the boiler efficiency to the fuel input on the lower heating value basis.

$$
Q_s=F\,\eta_b
$$

$$
Q_s=2525\times 0.8
$$

$$
Q_s=2020\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $2525\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $80\% = 0.8$

#### 2. Boiler losses

The remainder leaves the boiler without entering the steam circuit.

$$
L_b=F-Q_s
$$

$$
L_b=2525-2020
$$

$$
L_b=505\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $2525\,\mathrm{kW}$  
$Q_s$ · Steam duty · $2020\,\mathrm{kW}$

#### 3. Distribution losses

Apply the distribution loss to the steam duty leaving the boiler.

$$
L_d=Q_s\,d
$$

$$
L_d=2020\times 0.1
$$

$$
L_d=202\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $2020\,\mathrm{kW}$  
$d$ · Distribution loss · $10\% = 0.1$

#### 4. Useful process heat

Subtract the line loss once, at the process boundary.

$$
Q_u=Q_s-L_d
$$

$$
Q_u=2020-202
$$

$$
Q_u=1818\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $2020\,\mathrm{kW}$  
$L_d$ · Distribution losses · $202\,\mathrm{kW}$

Both the boiler and the distribution network pass a fixed fraction of their input onward. Scaling the fuel therefore scales delivered heat proportionally.

**Find site efficiency (%).**

Fuel on LHV basis 1950 kW · Boiler efficiency 89 % · Distribution loss 5 % · On-spec output 4 t/h

#### 1. Steam duty

Apply the boiler efficiency to the fuel input on the lower heating value basis.

$$
Q_s=F\,\eta_b
$$

$$
Q_s=1950\times 0.89
$$

$$
Q_s=1735.5\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $89\% = 0.89$

#### 2. Boiler losses

The remainder leaves the boiler without entering the steam circuit.

$$
L_b=F-Q_s
$$

$$
L_b=1950-1735.5
$$

$$
L_b=214.5\,\mathrm{kW}
$$

$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$  
$Q_s$ · Steam duty · $1735.5\,\mathrm{kW}$

#### 3. Distribution losses

Apply the distribution loss to the steam duty leaving the boiler.

$$
L_d=Q_s\,d
$$

$$
L_d=1735.5\times 0.05
$$

$$
L_d=86.775\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $1735.5\,\mathrm{kW}$  
$d$ · Distribution loss · $5\% = 0.05$

#### 4. Useful process heat

Subtract the line loss once, at the process boundary.

$$
Q_u=Q_s-L_d
$$

$$
Q_u=1735.5-86.775
$$

$$
Q_u\approx 1648.72\,\mathrm{kW}
$$

$Q_s$ · Steam duty · $1735.5\,\mathrm{kW}$  
$L_d$ · Distribution losses · $86.775\,\mathrm{kW}$

#### 5. Site efficiency

Compare useful heat with purchased fuel over the same interval.

$$
\eta_s=\frac{Q_u}{F}
$$

$$
\eta_s=\frac{1648.725}{1950}
$$

$$
\eta_s=0.8455\;=\;84.55\,\%
$$

$Q_u$ · Useful process heat · $1648.725\,\mathrm{kW}$  
$F$ · Fuel on LHV basis · $1950\,\mathrm{kW}$

Each additional point of boiler efficiency contributes only the fraction that survives distribution to site efficiency.

### Study task

Collect seven days of hourly meter and tank data. Compare the closure residual for a shift, a day and a week, with and without a tank inventory term. Test whether inventory explains the shift bias.

An annotated energy-flow diagram with an explicit product basis.

[US Department of Energy · Steam system resources](https://www.energy.gov/eere/ito/steam-systems) · [MIT OpenCourseWare · Thermodynamics and Climate Change](https://ocw.mit.edu/courses/res-2-008-thermodynamics-and-climate-change-summer-2020/mitres-2-008su22_book.pdf)

## ESF02 · Reconciling plant measurements

Which meter deserves the largest correction?

### A steam header appears to lose more than a megawatt

A dryer and a wash-water heater share one metered steam header. During a production trial the inlet reads 10.6 kg/s, while the two branches read 6.0 and 4.0 kg/s. A manager converts the difference directly into a fuel-saving opportunity. At a nominal useful enthalpy drop of 2,100 kJ/kg, 0.6 kg/s would represent 1,260 kW of heat. Before assigning a monetary value, ask whether this difference represents escaping steam, changing inventory, instrument scatter or a persistent bias.

The first check is temporal. The header pressure controller opens its inlet valve as branch demand rises. During that response the steam mass held in the main can increase. Integrate the three signals over an agreed interval. If the discrepancy persists for ten minutes, the implied accumulation is 360 kg. Compare this with the change in density times the known header volume, allowing for liquid holdup if relevant. An accumulation far beyond what the measured pressure and inventory can support warrants a different explanation.

![The three readings share one balance. The reconciled flow follows from the meter uncertainties. A common calibration error can still pass this test.](ESF02_equipment.svg)

The three readings share one balance. The reconciled flow follows from the meter uncertainties. A common calibration error can still pass this test.

### Give the meters different amounts of influence

At a stable pressure plateau, represent each observation as an unknown true rate plus a measurement error. Assume the errors are independent, unbiased and have known standard deviations of 0.30, 0.10 and 0.20 kg/s in inlet, dryer and heater order. These values describe repeat measurements under comparable conditions. A manufacturer’s maximum permitted error stated as a percentage of full scale needs an explicit interpretation before it can serve as a standard deviation. The distinction changes both the adjustment and the significance assigned to it.

Imagine removing the entire discrepancy from just one reading. Reducing the inlet by 0.6 kg/s moves it two of its standard deviations. Raising the dryer reading alone by 0.6 kg/s costs six standard deviations, while raising the heater alone costs three. Squaring those changes on the standardized scale gives penalties of 4, 36 and 9. A least-squares fit is free to distribute the mismatch among all three readings. The marginal increase in total penalty determines how much correction each instrument receives.

![A common density error. Each flow element uses the same density input. The closure residual disappears even though the reported total is high.](ESF02_detail.svg)

A common density error. Each flow element uses the same density input. The closure residual disappears even though the reported total is high.

**How much can a perfectly closing split overstate heat duty?**

For an ideal differential-pressure restriction, hold the discharge coefficient, geometry, expansion factor and measured pressure difference fixed. Compare the flow total with a timed mass collection. Use 2,100 kJ/kg for the enthalpy drop.

#### 1. Find the common multiplier

Inferred mass flow scales with the square root of density. Use the density ratio, not the percentage error alone.

$$
k=\frac{\widehat m}{m}=\sqrt{\frac{\widehat\rho}{\rho}}
$$

$$
k=\sqrt{1.04}
$$

$$
k\approx1.019804
$$



#### 2. Test the split residual

Multiplying every meter by the same factor leaves any closed balance closed. Weighting by independent noise variances cannot expose this common error.

$$
r=k(F-A-B)
$$

$$
r=\sqrt{1.04}(10-6-4)
$$

$$
r=0\,\mathrm{kg/s}
$$



#### 3. Value the bias

The true duty is 21,000 kW. A false increase in total flow propagates directly into heat duty even though the residual is zero.

$$
\Delta Q=(k-1)F\Delta h
$$

$$
\Delta Q=(\sqrt{1.04}-1)10(2100)
$$

$$
\Delta Q\approx415.88\,\mathrm{kW}
$$



### Separate a plausible fit from an accurate diagnosis

The inlet receives 0.09/0.14 of the correction because its variance is 0.09 and the sum of the three variances is 0.14 in squared flow units. The revised rates are 10.2143, 6.0429 and 4.1714 kg/s. Check their sum before using them. The estimated branch duty at the common enthalpy drop becomes 21,450 kW. The branch readings alone had suggested 21,000 kW. Reconciliation redistributed the apparent discrepancy between estimates of the same thermal service. No physical steam saving has taken place.

The raw discrepancy divided by its own standard deviation is 0.6/√0.14 = 1.60. Under the stated normal model this single value would fall inside a two-sided 95% screening interval. That does not establish that the header is sound. Imagine an unrecorded drain flowing at 0.3 kg/s. Its effect would be only 0.80 standard deviations for this observation. A detector capable of noticing large losses could routinely miss a smaller loss worth investigating over a year. Design the test around the smallest loss that matters economically.

![The header receives the largest absolute correction because its assigned variance is largest.](ESF02_study.svg)

The header receives the largest absolute correction because its assigned variance is largest.

### Decide what an additional reading would tell you

Suppose the dryer branch has a heat meter based on product flow and moisture. If it uses the same steam flow signal multiplied by a fixed enthalpy, it merely restates an existing measurement. An independently measured evaporation rate and product heating duty can instead constrain steam demand from the process side. Establish the heat of evaporation at the measured pressure, account for feed preheat, and estimate heat losses. The resulting observation adds information only to the extent that its errors are independent of the existing steam-meter errors.

A second mass balance around the heater can also help. Measure water flow and temperature rise, then divide the inferred duty by the measured steam-to-condensate enthalpy difference. Test whether the heater reading agrees with this estimate. Agreement makes the inlet and dryer more natural targets for inspection, although an uncertain heat loss can weaken that inference. Compare the uncertainty of this steam-equivalent estimate with the original 0.20 kg/s heater uncertainty before deciding whether another temperature probe is worth installing.

### Recognize the limit of tighter assumptions

As the uncertainty assigned to the inlet approaches zero, the inlet becomes effectively fixed. The remaining mismatch is distributed between the two branches in a one-to-four ratio of corrections. If instead the inlet uncertainty becomes very large, the fitted inlet approaches the sum of the measured branches. This limiting behaviour provides a simple way to check a spreadsheet. A small declared uncertainty can anchor the entire calculation to a biased sensor. Calibration records matter as much as the algebra used to combine them.

For a permanent monitoring system, retain the raw readings, corrections, measurement uncertainties and time stamps together. Plot the signed residual against load and against valve position. Random scatter about zero is compatible with the model. A recurring step when one valve opens points to a missing flow path, whereas a discrepancy proportional to total flow suggests a gain error. Neither pattern proves the diagnosis alone. Select an independent measurement or a planned operating comparison that gives those explanations different predictions.

### Test a balance that closes for the wrong reason

Suppose the true flows are 10, 6 and 4 kg/s. A shared density conversion overstates each by 2%. The header reports 10.2 kg/s and the outlets report 6.12 and 4.08 kg/s. Closure is exact. Even adding an enthalpy balance with a common enthalpy drop cannot reveal the bias because that equation is the mass balance multiplied by a constant.

An independent inventory change measured by load cells would test the absolute scale. With correlated meters, replace individual variance weights by the inverse covariance matrix in the least-squares objective. Check the rank of the constraint matrix before solving. Two rows that carry the same information cannot identify two independent corrections, however precise their readings.

### Compare the worked cases

The inlet meter absorbs the largest adjustment because its variance is 0.09. The 0.6 kg/s raw difference corresponds to 1,260 kW at the common enthalpy drop.

The tighter inlet measurement shifts most of the correction to the heater branch. More precise input measurement can increase the standardized disagreement even as the raw gap shrinks.

**Case A**

Header meter 10.6 kg/s · Dryer branch 6 kg/s · Heater branch 4 kg/s · Header uncertainty 0.3 kg/s · Common enthalpy drop 2100 kJ/kg

#### 1. Mass residual

A positive residual means the inlet meter reads more than the combined outlets.

$$
r=F-A-B
$$

$$
r=10.6-6-4
$$

$$
r=0.6\,\mathrm{kg/s}
$$

$F$ · Header meter · $10.6\,\mathrm{kg/s}$  
$A$ · Dryer branch · $6\,\mathrm{kg/s}$  
$B$ · Heater branch · $4\,\mathrm{kg/s}$

#### 2. Residual variance

For independent readings add the variances, even for terms subtracted in the balance.

$$
V={\sigma_F}^{2}+{\sigma_A}^{2}+{\sigma_B}^{2}
$$

$$
V={0.3}^{2}+{0.1}^{2}+{0.2}^{2}
$$

$$
V=0.14\,\mathrm{(kg/s)^2}
$$

$\sigma_F$ · Header uncertainty · $0.3\,\mathrm{kg/s}$  
$\sigma_A$ · Branch A standard uncertainty · $0.1\,\mathrm{kg/s}$  
$\sigma_B$ · Branch B standard uncertainty · $0.2\,\mathrm{kg/s}$

#### 3. Signed discrepancy

Divide by the standard uncertainty of the entire residual.

$$
z=\frac{r}{\sqrt{V}}
$$

$$
z=\frac{0.6}{\sqrt{0.14}}
$$

$$
z\approx 1.60357\,\sigma
$$

$r$ · Mass residual · $0.6\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.14\,\mathrm{(kg/s)^2}$

#### 4. Reconciled header

The header absorbs a correction proportional to its share of total variance.

$$
\hat{F}=F-\frac{r\,{\sigma_F}^{2}}{V}
$$

$$
\hat{F}=10.6-\frac{0.6\times {0.3}^{2}}{0.14}
$$

$$
\hat{F}\approx 10.2143\,\mathrm{kg/s}
$$

$F$ · Header meter · $10.6\,\mathrm{kg/s}$  
$r$ · Mass residual · $0.6\,\mathrm{kg/s}$  
$\sigma_F$ · Header uncertainty · $0.3\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.14\,\mathrm{(kg/s)^2}$

#### 5. Reconciled dryer

An outlet correction has the opposite sign to the header correction.

$$
\hat{A}=A+\frac{r\,{\sigma_A}^{2}}{V}
$$

$$
\hat{A}=6+\frac{0.6\times {0.1}^{2}}{0.14}
$$

$$
\hat{A}\approx 6.04286\,\mathrm{kg/s}
$$

$A$ · Dryer branch · $6\,\mathrm{kg/s}$  
$r$ · Mass residual · $0.6\,\mathrm{kg/s}$  
$\sigma_A$ · Branch A standard uncertainty · $0.1\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.14\,\mathrm{(kg/s)^2}$

#### 6. Reconciled heater

The less precise outlet accepts the larger adjustment.

$$
\hat{B}=B+\frac{r\,{\sigma_B}^{2}}{V}
$$

$$
\hat{B}=4+\frac{0.6\times {0.2}^{2}}{0.14}
$$

$$
\hat{B}\approx 4.17143\,\mathrm{kg/s}
$$

$B$ · Heater branch · $4\,\mathrm{kg/s}$  
$r$ · Mass residual · $0.6\,\mathrm{kg/s}$  
$\sigma_B$ · Branch B standard uncertainty · $0.2\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.14\,\mathrm{(kg/s)^2}$

#### 7. Delivered duty

Apply the common enthalpy drop to the reconciled outlet flow.

$$
Q=\left(\hat{A}+\hat{B}\right)\,\Delta{h}
$$

$$
Q=\left(6.042857+4.171429\right)\times 2100
$$

$$
Q=21450\,\mathrm{kW}
$$

$\hat{A}$ · Reconciled dryer · $6.04285714\,\mathrm{kg/s}$  
$\hat{B}$ · Reconciled heater · $4.17142857\,\mathrm{kg/s}$  
$\Delta{h}$ · Common enthalpy drop · $2100\,\mathrm{kJ/kg}$

#### 8. Raw energy gap

Convert the original mass imbalance to its apparent energy equivalent.

$$
\Delta{Q}=r\,\Delta{h}
$$

$$
\Delta{Q}=0.6\times 2100
$$

$$
\Delta{Q}=1260\,\mathrm{kW}
$$

$r$ · Mass residual · $0.6\,\mathrm{kg/s}$  
$\Delta{h}$ · Common enthalpy drop · $2100\,\mathrm{kJ/kg}$

**Case B**

Header meter 10.9 kg/s · Dryer branch 6.3 kg/s · Heater branch 4.2 kg/s · Header uncertainty 0.08 kg/s · Common enthalpy drop 2150 kJ/kg

#### 1. Mass residual

A positive residual means the inlet meter reads more than the combined outlets.

$$
r=F-A-B
$$

$$
r=10.9-6.3-4.2
$$

$$
r=0.4\,\mathrm{kg/s}
$$

$F$ · Header meter · $10.9\,\mathrm{kg/s}$  
$A$ · Dryer branch · $6.3\,\mathrm{kg/s}$  
$B$ · Heater branch · $4.2\,\mathrm{kg/s}$

#### 2. Residual variance

For independent readings add the variances, even for terms subtracted in the balance.

$$
V={\sigma_F}^{2}+{\sigma_A}^{2}+{\sigma_B}^{2}
$$

$$
V={0.08}^{2}+{0.1}^{2}+{0.2}^{2}
$$

$$
V=0.0564\,\mathrm{(kg/s)^2}
$$

$\sigma_F$ · Header uncertainty · $0.08\,\mathrm{kg/s}$  
$\sigma_A$ · Branch A standard uncertainty · $0.1\,\mathrm{kg/s}$  
$\sigma_B$ · Branch B standard uncertainty · $0.2\,\mathrm{kg/s}$

#### 3. Signed discrepancy

Divide by the standard uncertainty of the entire residual.

$$
z=\frac{r}{\sqrt{V}}
$$

$$
z=\frac{0.4}{\sqrt{0.0564}}
$$

$$
z\approx 1.6843\,\sigma
$$

$r$ · Mass residual · $0.4\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.0564\,\mathrm{(kg/s)^2}$

#### 4. Reconciled header

The header absorbs a correction proportional to its share of total variance.

$$
\hat{F}=F-\frac{r\,{\sigma_F}^{2}}{V}
$$

$$
\hat{F}=10.9-\frac{0.4\times {0.08}^{2}}{0.0564}
$$

$$
\hat{F}\approx 10.8546\,\mathrm{kg/s}
$$

$F$ · Header meter · $10.9\,\mathrm{kg/s}$  
$r$ · Mass residual · $0.4\,\mathrm{kg/s}$  
$\sigma_F$ · Header uncertainty · $0.08\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.0564\,\mathrm{(kg/s)^2}$

#### 5. Reconciled dryer

An outlet correction has the opposite sign to the header correction.

$$
\hat{A}=A+\frac{r\,{\sigma_A}^{2}}{V}
$$

$$
\hat{A}=6.3+\frac{0.4\times {0.1}^{2}}{0.0564}
$$

$$
\hat{A}\approx 6.37092\,\mathrm{kg/s}
$$

$A$ · Dryer branch · $6.3\,\mathrm{kg/s}$  
$r$ · Mass residual · $0.4\,\mathrm{kg/s}$  
$\sigma_A$ · Branch A standard uncertainty · $0.1\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.0564\,\mathrm{(kg/s)^2}$

#### 6. Reconciled heater

The less precise outlet accepts the larger adjustment.

$$
\hat{B}=B+\frac{r\,{\sigma_B}^{2}}{V}
$$

$$
\hat{B}=4.2+\frac{0.4\times {0.2}^{2}}{0.0564}
$$

$$
\hat{B}\approx 4.48369\,\mathrm{kg/s}
$$

$B$ · Heater branch · $4.2\,\mathrm{kg/s}$  
$r$ · Mass residual · $0.4\,\mathrm{kg/s}$  
$\sigma_B$ · Branch B standard uncertainty · $0.2\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.0564\,\mathrm{(kg/s)^2}$

#### 7. Delivered duty

Apply the common enthalpy drop to the reconciled outlet flow.

$$
Q=\left(\hat{A}+\hat{B}\right)\,\Delta{h}
$$

$$
Q=\left(6.370922+4.483688\right)\times 2150
$$

$$
Q\approx 23337.4\,\mathrm{kW}
$$

$\hat{A}$ · Reconciled dryer · $6.37092199\,\mathrm{kg/s}$  
$\hat{B}$ · Reconciled heater · $4.48368794\,\mathrm{kg/s}$  
$\Delta{h}$ · Common enthalpy drop · $2150\,\mathrm{kJ/kg}$

#### 8. Raw energy gap

Convert the original mass imbalance to its apparent energy equivalent.

$$
\Delta{Q}=r\,\Delta{h}
$$

$$
\Delta{Q}=0.4\times 2150
$$

$$
\Delta{Q}=860\,\mathrm{kW}
$$

$r$ · Mass residual · $0.4\,\mathrm{kg/s}$  
$\Delta{h}$ · Common enthalpy drop · $2150\,\mathrm{kJ/kg}$

### Is the mismatch large relative to noise?

Follow the zero contour at a header flow of 10 kg/s. A more precise meter changes how much evidence a given residual carries. It cannot change the raw mass discrepancy. Compare a 10.6 kg/s reading at the two ends of the uncertainty axis.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF02_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Header meter (kg/s) · 10.6 → 10.6

Header uncertainty (kg/s) · 0.3 → 0.05

Signed discrepancy (σ) · 1.60357 → 2.61861

[Map data](ESF02_map.csv)

### Predict the outcome

What changes when the header meter becomes ten times more precise?

Its variance falls by a factor of 100. The two branches absorb more of a fixed discrepancy and the standardized residual grows. Inspect calibration and time alignment before assigning blame.

### Core equations

A steam header has one inlet and two measured branches. The continuity law supplies one relation for three readings. One redundant measurement can reveal a disagreement, but that single discrepancy cannot uniquely locate a biased instrument. Even a large adjustment to one reading is conditional on the stated uncertainty model.

$$r=F-A-B,\quad V=\sigma_F^2+\sigma_A^2+\sigma_B^2,\quad \hat F=F-r\sigma_F^2/V$$

- $F,A,B$ — Header and two measured branches (kg/s)
- $r$ — Signed residual (kg/s)
- $V$ — Residual variance ((kg/s)²)
- $\sigma_i$ — Standard uncertainty of meter i (kg/s)
- $\hat F$ — Adjusted header (kg/s)

Treat the observed rates as a point in three-dimensional space. The feasible flows lie on a plane. The shortest distance depends on how expensive it is to move each coordinate. Standardizing each adjustment by its standard uncertainty makes a 0.1 kg/s shift on a precision meter more expensive than the same shift on a noisy meter. The least-squares estimate is a projection in this weighted geometry.

The branch standard uncertainties here are 0.10 and 0.20 kg/s. The header uncertainty is adjustable. Measurements are synchronized and independent, closure is exact, and no unmetered vent exists. A common enthalpy drop translates mass residual into an energy residual. That translation adds no independent evidence. Different branch enthalpies and a separately metered heat output would add new information.

### Derivation

**Construct the residual variance**

Collect the three readings in a column y and use the row a = [1, −1, −1]. The scalar residual is r = ay. With error covariance matrix V, multiplication on both sides gives its variance aVaᵀ. Under independence this reduces to the sum of the three diagonal variances. A covariance between the two outlet readings enters twice with a positive sign, since both carry negative coefficients.

**Find the least-cost adjustment**

Let δ be the correction vector. Minimize δᵀV⁻¹δ/2 subject to aδ = −r. Differentiating the constrained objective with respect to δ gives V⁻¹δ + aᵀλ = 0. Thus δ = −Vaᵀλ. Substitute into the constraint and solve for λ = r/(aVaᵀ). The denominator is a scalar, even though the correction has three components. These expressions assume an invertible covariance matrix.

**Quantify the remaining uncertainty**

The fitted vector is y + δ = [I − Vaᵀa/(aVaᵀ)]y, where I is the identity matrix. Apply this linear map to the covariance on both sides. The result simplifies to V − VaᵀaV/(aVaᵀ). For the original inlet its fitted variance is 0.09 − 0.09²/0.14 = 0.03214 (kg/s)². Closure reduces its standard uncertainty to 0.179 kg/s while creating correlations among fitted readings.

Minimize one half of the sum of squared standardized corrections subject to r + δF − δA − δB = 0. Multiply that constraint by λ and add it to the objective.

Stationarity gives δF = −λσF², δA = λσA² and δB = λσB². Substitute in the constraint to obtain λ = r/V. The sign of each branch adjustment opposes that of the inlet.

Divide r by √V to compare the discrepancy with its expected scatter. Under an unbiased normal error model, large magnitudes justify investigation. A hidden steam trap discharge violates the constraint itself and cannot be repaired statistically.

### Can a reconciled balance reveal which meter failed?

A header has one inlet reading 102 t/h and one outlet reading 100 t/h. Assume steady flow with no branch or loss. If the independent standard uncertainties are 2 and 1 t/h respectively, the least-squares common flow is (102/4 + 100/1) ÷ (1/4 + 1) = 100.4 t/h. The adjustments are −1.6 and +0.4 t/h. Now examine the claim that the larger correction identifies a failed inlet meter. The mismatch is only 2 ÷ √5 = 0.89 standard deviations under the assumed noise model. Furthermore, if both meters read 5 t/h high, the mismatch and both corrections remain unchanged. The balance cannot resolve a common offset. Seek an independent inventory change or a separate calibrated reference. Before estimating any correction, verify the timing of samples and whether an unmetered branch would invalidate the constraint itself.

**Set a detection objective**

A plant wants at least a 95% chance of detecting a sustained positive loss of 0.30 kg/s. Assume each independent observation has residual standard deviation √0.14 = 0.3742 kg/s. The mean over n observations has standard deviation 0.3742/√n. Use a one-sided normal test with a 5% false alarm probability because the specified alternative is a positive loss.

**Separate the two distributions**

The alarm threshold is 1.645 standard errors above zero. To detect the target loss with 95% probability, its mean must also lie 1.645 standard errors above that threshold. Therefore n must reach at least (3.29 × 0.3742/0.30)² ≈ 16.84. Round up to 17 independent observations. The alarm threshold then becomes approximately 0.149 kg/s.

**Check what independence buys**

Seventeen readings from a heavily filtered transmitter may contain much less information than seventeen independent trials. Estimate the residual autocorrelation from steady operation and separate observations sufficiently, or model the covariance of the average. A stable meter bias survives arbitrarily long averaging. Confirm its magnitude independently before attributing a persistent positive mean to lost steam.

### A balanced header can still be wrong

Two steam meters agree after a maintenance outage because both use the same incorrect density compensation. Mass closure looks excellent while the independently measured condensate return contradicts the inferred export. Record whether the instrument reports actual volume, standard volume or inferred mass. Trace shared compensation signals and compare their timestamps. Establish a reference over a period of stable drum level and header pressure. Reconcile using the covariance of shared errors, then inspect raw and adjusted flows together. Forcing every discrepancy into the least precise meter can hide an unmetered branch or an inventory change.

### Check your reasoning

**Two independent meters measure one steady flow as 100 ± 1 and 106 ± 2 kg/s, with uncertainties of one standard deviation. Should both move by 3 kg/s?**

- Inverse variance weights are 1 ÷ 1² = 1 and 1 ÷ 2² = 0.25 in common units.
- The weighted estimate is (100 + 0.25 × 106) ÷ 1.25 = 101.2 kg/s.
- Corrections are 101.2 − 100 = 1.2 kg/s and 101.2 − 106 = -4.8 kg/s.

The less precise reading moves farther. Check the large residual before treating either meter as trustworthy.

**Two header meters each have standard uncertainty 2 kg/s and correlation 0.75. Their difference is 4 kg/s. Is the discrepancy within two standard deviations?**

- For the difference, subtract twice the covariance. Variance = 4 + 4 − 2 × 0.75 × 2 × 2 = 2 (kg/s)².
- The difference has standard uncertainty √2 = 1.414 kg/s.
- Standardized discrepancy = 4 ÷ √2 = 2.83. Ignoring correlation would give 1.41.

The discrepancy exceeds the chosen two-standard-deviation screen. Correlation changes the investigation decision.

**A vessel receives 11 kg/s and discharges 10 kg/s for 15 minutes. Its measured inventory rises 840 kg. How much mismatch remains?**

- Elapsed time = 15 × 60 = 900 s.
- Integrated net inflow = (11 − 10) × 900 = 900 kg.
- Residual = 900 − 840 = 60 kg, equivalent to 0.067 kg/s.

Reconcile the remaining 60 kg against meter and inventory uncertainties. A steady-state fit would assign the entire accumulation to error.

**Find reconciled header (kg/s).**

Header meter 12 kg/s · Dryer branch 6 kg/s · Heater branch 4 kg/s · Header uncertainty 0.3 kg/s · Common enthalpy drop 2100 kJ/kg

#### 1. Mass residual

A positive residual means the inlet meter reads more than the combined outlets.

$$
r=F-A-B
$$

$$
r=12-6-4
$$

$$
r=2\,\mathrm{kg/s}
$$

$F$ · Header meter · $12\,\mathrm{kg/s}$  
$A$ · Dryer branch · $6\,\mathrm{kg/s}$  
$B$ · Heater branch · $4\,\mathrm{kg/s}$

#### 2. Residual variance

For independent readings add the variances, even for terms subtracted in the balance.

$$
V={\sigma_F}^{2}+{\sigma_A}^{2}+{\sigma_B}^{2}
$$

$$
V={0.3}^{2}+{0.1}^{2}+{0.2}^{2}
$$

$$
V=0.14\,\mathrm{(kg/s)^2}
$$

$\sigma_F$ · Header uncertainty · $0.3\,\mathrm{kg/s}$  
$\sigma_A$ · Branch A standard uncertainty · $0.1\,\mathrm{kg/s}$  
$\sigma_B$ · Branch B standard uncertainty · $0.2\,\mathrm{kg/s}$

#### 3. Signed discrepancy

Divide by the standard uncertainty of the entire residual.

$$
z=\frac{r}{\sqrt{V}}
$$

$$
z=\frac{2}{\sqrt{0.14}}
$$

$$
z\approx 5.34522\,\sigma
$$

$r$ · Mass residual · $2\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.14\,\mathrm{(kg/s)^2}$

#### 4. Reconciled header

The header absorbs a correction proportional to its share of total variance.

$$
\hat{F}=F-\frac{r\,{\sigma_F}^{2}}{V}
$$

$$
\hat{F}=12-\frac{2\times {0.3}^{2}}{0.14}
$$

$$
\hat{F}\approx 10.7143\,\mathrm{kg/s}
$$

$F$ · Header meter · $12\,\mathrm{kg/s}$  
$r$ · Mass residual · $2\,\mathrm{kg/s}$  
$\sigma_F$ · Header uncertainty · $0.3\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.14\,\mathrm{(kg/s)^2}$

The inlet correction absorbs a share of the imbalance proportional to its variance. The two outlet instruments absorb the rest.

**Find signed discrepancy (σ).**

Header meter 10.9 kg/s · Dryer branch 6.4 kg/s · Heater branch 4.2 kg/s · Header uncertainty 0.08 kg/s · Common enthalpy drop 2150 kJ/kg

#### 1. Mass residual

A positive residual means the inlet meter reads more than the combined outlets.

$$
r=F-A-B
$$

$$
r=10.9-6.4-4.2
$$

$$
r=0.3\,\mathrm{kg/s}
$$

$F$ · Header meter · $10.9\,\mathrm{kg/s}$  
$A$ · Dryer branch · $6.4\,\mathrm{kg/s}$  
$B$ · Heater branch · $4.2\,\mathrm{kg/s}$

#### 2. Residual variance

For independent readings add the variances, even for terms subtracted in the balance.

$$
V={\sigma_F}^{2}+{\sigma_A}^{2}+{\sigma_B}^{2}
$$

$$
V={0.08}^{2}+{0.1}^{2}+{0.2}^{2}
$$

$$
V=0.0564\,\mathrm{(kg/s)^2}
$$

$\sigma_F$ · Header uncertainty · $0.08\,\mathrm{kg/s}$  
$\sigma_A$ · Branch A standard uncertainty · $0.1\,\mathrm{kg/s}$  
$\sigma_B$ · Branch B standard uncertainty · $0.2\,\mathrm{kg/s}$

#### 3. Signed discrepancy

Divide by the standard uncertainty of the entire residual.

$$
z=\frac{r}{\sqrt{V}}
$$

$$
z=\frac{0.3}{\sqrt{0.0564}}
$$

$$
z\approx 1.26323\,\sigma
$$

$r$ · Mass residual · $0.3\,\mathrm{kg/s}$  
$V$ · Residual variance · $0.0564\,\mathrm{(kg/s)^2}$

Increasing a measured outflow reduces the signed inlet-minus-outlet imbalance. The denominator stays fixed because the meter uncertainties do not change.

### Study task

Inject a 2% common scale error into inlet and outlet records. Compare a balance-only detector with one that also uses an independent condensate total. Report detection and false-alarm rates across 100 simulated campaigns.

A reconciled stream table and a ranked list of suspect readings.

[NIST · Weighted least squares](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd432.htm) · [NIST TN 1297 · Propagation of uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty)

## ESF03 · Real-fluid properties and phase states

What happens when a valve crosses the saturation dome?

### Why a liquid return line can fill a vapour header

A paper machine drains hot pressurized condensate to a flash vessel. Upstream, the condensate flows as a liquid at 800 kPa absolute with an enthalpy of 700 kJ/kg. Downstream, the vessel operates at 150 kPa absolute and sends vapour to a low-pressure heating service. The return pump handles the remaining liquid. Both outlets matter to the design team. They need to estimate how much steam the heater can count on and how much volume the vapour space must handle during a production run.

At 800 kPa, water at the saturated liquid boundary has an enthalpy of about 721 kJ/kg. The incoming stream lies below that boundary. At 150 kPa the liquid boundary is only about 467 kJ/kg. The same incoming enthalpy now exceeds the amount a saturated liquid can carry by about 233 kJ/kg. As pressure falls, part of the liquid evaporates and draws energy from the rest. The liquid temperature falls to the equilibrium value. This process can produce vapour without an external heater.

![The pressure drop occurs at the valve. Separation occurs in the drum. Inside the two-phase region the mass split follows from enthalpy, even though both outlets share a temperature.](ESF03_equipment.svg)

The pressure drop occurs at the valve. Separation occurs in the drum. Inside the two-phase region the mass split follows from enthalpy, even though both outlets share a temperature.

### Follow a kilogram through the restriction

Select two stations where the flow is well characterized. The surrounding fluid must push mass into the valve and receive mass leaving it. For each kilogram the corresponding pressure work is incorporated into enthalpy through h = u + Pv, where u denotes specific internal energy and v denotes specific volume. A fall in pressure does not imply an equal loss of enthalpy. The upstream and downstream internal energies and specific volumes can all differ, even when the measured enthalpies are nearly identical.

In a separate comparison where the inlet fluid is steam, a turbine could extract work and deliver a lower downstream enthalpy than a valve. A valve has no shaft receiving that work. Acceleration through the narrow passage and turbulent dissipation convert mechanical energy within the flowing fluid. In an adiabatic valve with comparable inlet and outlet speeds, the enthalpy remains essentially constant while entropy rises. The two devices can end at the same pressure and produce different phase splits. A pressure specification alone cannot determine how much flash vapour reaches the heater.

![Flash steam at two pressures. Read vapour from the upper outlet and liquid from the lower outlet. The two outlet flows must sum to 2 kg/s.](ESF03_detail.svg)

Flash steam at two pressures. Read vapour from the upper outlet and liquid from the lower outlet. The two outlet flows must sum to 2 kg/s.

**How much vapour disappears when the absolute pressure rises by 100 kPa?**

This separate test tracks total outlet vapour, including any vapour present in the feed. Assume equilibrium after throttling, negligible changes in kinetic and potential energy and the same measured inlet flow. The lesson water table supplies both pressure-specific enthalpy pairs in kJ/kg.

#### 1. Establish the reference quality

At 150 kPa, the inlet enthalpy lies between the liquid and vapour endpoints. The energy balance gives the vapour mass fraction.

$$
x_1=\frac{h_i-h_{f,1}}{h_{g,1}-h_{f,1}}
$$

$$
x_1=\frac{2400-467.127}{2693.105-467.127}
$$

$$
x_1\approx0.86833
$$



#### 2. Move both endpoints

At 250 kPa, both saturated enthalpies change. The isenthalpic constraint fixes the mixture enthalpy across the valve.

$$
x_2=\frac{h_i-h_{f,2}}{h_{g,2}-h_{f,2}}
$$

$$
x_2=\frac{2400-535.345}{2716.490-535.345}
$$

$$
x_2\approx0.85490
$$



#### 3. Close both outlets

Carry unrounded water properties through the final subtraction. The vapour rate falls by the same amount that the liquid rate rises. Specifying valve travel alone cannot determine either outlet rate.

$$
\Delta\dot m_v=\dot m(x_2-x_1)
$$

$$
\Delta\dot m_v=2(0.8548975-0.8683251)
$$

$$
\Delta\dot m_v\approx-0.02686\,\mathrm{kg/s}
$$



### Turn a phase fraction into two equipment loads

At the vessel pressure, saturated vapour has an enthalpy of 2,693.11 kJ/kg and saturated liquid has 467.13 kJ/kg. Converting a kilogram of saturated liquid into vapour therefore takes about 2,226 kJ. The available 232.87 kJ for each kilogram entering the vessel can evaporate 0.1046 kg. For a return rate of 5 kg/s the equilibrium vapour flow is 0.523 kg/s, leaving 4.477 kg/s of liquid. Reconstruct the outlet enthalpy flow from both streams before accepting this result.

Use the saturated specific volumes from the water property model at 150 kPa. Vapour occupies approximately 1.1593 m³/kg and liquid occupies 0.001053 m³/kg. The two volumetric rates are about 0.6064 and 0.00471 m³/s. Vapour accounts for about 99.2% of their sum even though its mass fraction is barely above 10%. That volumetric flow ratio is a useful warning about line capacity. It is not a measurement of the fraction of vessel volume occupied by vapour. Residence times, phase velocities and liquid level determine the inventories.

![Follow each path downwards. The orange line crosses the saturated vapour boundary as pressure falls.](ESF03_study.svg)

Follow each path downwards. The orange line crosses the saturated vapour boundary as pressure falls.

### Check the interpolation before trusting a phase label

A controller may operate the vessel between tabulated pressure nodes. At 137 kPa, the fractional distance from 125 to 150 kPa is 12/25 = 0.48. Interpolating the saturated liquid and vapour enthalpies separately gives about 455.28 and 2,688.83 kJ/kg. At the original 700 kJ/kg inlet this produces a vapour fraction of 0.10956. A direct CoolProp water calculation gives approximately 0.10939. The difference in predicted vapour flow at 5 kg/s is less than 0.001 kg/s.

That agreement must be judged against the decision. Consider a different inlet with an enthalpy of 455.5 kJ/kg at the same outlet pressure. The interpolated liquid endpoint is slightly lower, so the calculator predicts a trace of vapour. The direct saturated liquid value is about 455.71 kJ/kg, which instead places the outlet in the liquid region. Both predictions imply almost zero vapour flow, yet a control scheme triggered by a phase label would respond differently. Specify a tolerance band and check the measurement uncertainty before assigning a discrete operating state.

### Connect vessel pressure to the receiving process

Lowering pressure to 100 kPa increases the predicted vapour production to 0.626 kg/s for the original feed. It also lowers the saturation temperature and raises the vapour specific volume to about 1.694 m³/kg. The vapour line now carries roughly 1.06 m³/s. A larger flash mass may therefore coincide with a lower heating temperature and substantially greater volumetric demand. Check the pressure needed at the receiving exchanger after allowing for the connecting line, then evaluate the recoverable duty at that pressure.

A steady equilibrium flash also assumes enough time for vapour and liquid to separate. A temporary increase in feed rate can entrain droplets into the vapour outlet. Compare condensate production at the downstream heater with the expected mass of dry vapour and measure heat transferred to the receiving fluid. Excess condensate without the corresponding latent duty points to liquid carryover or another liquid source. Investigate that mechanism before changing the upstream property calculation to force agreement with one downstream meter.

### Identify what a temperature probe cannot tell you

Imagine two well-mixed flash drums at the same saturated pressure. One receives 1 kg/s with a vapour fraction of 0.05 and the other receives 1 kg/s at 0.60. Their equilibrium thermometers read the same temperature. Their vapour outlets carry 0.05 and 0.60 kg/s if the separators are ideal. Equal pressure and temperature therefore permit a twelvefold difference in vapour load.

At fixed pressure the latent enthalpy sets the sensitivity of quality to a small enthalpy error. A 2 kJ/kg error divided by a 2,000 kJ/kg latent interval is only 0.001 in quality. As the critical point is approached that interval collapses and the inference becomes ill-conditioned. The present pressure range stays well away from this regime. Use a direct flash to adjudicate states close to a phase boundary.

### Compare the worked cases

The coordinate lies inside the dome. Route roughly 1.74 kg/s of vapour and the remaining 0.26 kg/s of liquid to separate outlets.

The raw coordinate exceeds one. Report superheated steam and zero liquid. A value above unity cannot be used as a physical vapour fraction.

**Case A**

Outlet absolute pressure 150 kPa · Inlet enthalpy 2400 kJ/kg · Total flow 2 kg/s

#### 1. Saturated liquid

Read saturated liquid enthalpy at the absolute outlet pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(150\,\mathrm{kPa})
$$

$$
h_f\approx 467.127\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $150\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the saturated vapour endpoint at the same pressure. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(150\,\mathrm{kPa})
$$

$$
h_g\approx 2693.11\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $150\,\mathrm{kPa}$

#### 3. Unclipped dome coordinate

Throttling preserves enthalpy. Interpret this coordinate as quality only within the saturation dome.

$$
x^*=\frac{h_1-h_f}{h_g-h_f}
$$

$$
x^*=\frac{2400-467.1269}{2693.105-467.1269}
$$

$$
x^*\approx 0.868325
$$

$h_1$ · Inlet enthalpy · $2400\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $467.126888\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2693.10549\,\mathrm{kJ/kg}$

#### 4. Vapour mass flow

Limit the vapour fraction to the physical interval from zero to one.

$$
\dot{m}_v=\dot{m}\,\min\left(1,\,\max\left(0,\,x^*\right)\right)
$$

$$
\dot{m}_v=2\times \min\left(1,\,\max\left(0,\,0.8683251\right)\right)
$$

$$
\dot{m}_v\approx 1.73665\,\mathrm{kg/s}
$$

$\dot{m}$ · Total flow · $2\,\mathrm{kg/s}$  
$x^*$ · Unclipped dome coordinate · $0.868325107$

#### 5. Liquid mass flow

Close the separator mass balance with the liquid outlet.

$$
\dot{m}_l=\dot{m}-\dot{m}_v
$$

$$
\dot{m}_l=2-1.73665
$$

$$
\dot{m}_l\approx 0.26335\,\mathrm{kg/s}
$$

$\dot{m}$ · Total flow · $2\,\mathrm{kg/s}$  
$\dot{m}_v$ · Vapour mass flow · $1.73665021\,\mathrm{kg/s}$

#### 6. Distance above saturated vapour

A positive value places the state above the saturated vapour endpoint.

$$
\Delta{h}_g=h_1-h_g
$$

$$
\Delta{h}_g=2400-2693.105
$$

$$
\Delta{h}_g\approx -293.105\,\mathrm{kJ/kg}
$$

$h_1$ · Inlet enthalpy · $2400\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2693.10549\,\mathrm{kJ/kg}$

**Case B**

Outlet absolute pressure 100 kPa · Inlet enthalpy 2700 kJ/kg · Total flow 3 kg/s

#### 1. Saturated liquid

Read saturated liquid enthalpy at the absolute outlet pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(100\,\mathrm{kPa})
$$

$$
h_f\approx 417.504\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $100\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the saturated vapour endpoint at the same pressure. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(100\,\mathrm{kPa})
$$

$$
h_g\approx 2674.95\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $100\,\mathrm{kPa}$

#### 3. Unclipped dome coordinate

Throttling preserves enthalpy. Interpret this coordinate as quality only within the saturation dome.

$$
x^*=\frac{h_1-h_f}{h_g-h_f}
$$

$$
x^*=\frac{2700-417.5039}{2674.948-417.5039}
$$

$$
x^*\approx 1.0111
$$

$h_1$ · Inlet enthalpy · $2700\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $417.503911\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2674.94768\,\mathrm{kJ/kg}$

#### 4. Vapour mass flow

Limit the vapour fraction to the physical interval from zero to one.

$$
\dot{m}_v=\dot{m}\,\min\left(1,\,\max\left(0,\,x^*\right)\right)
$$

$$
\dot{m}_v=3\times \min\left(1,\,\max\left(0,\,1.011098\right)\right)
$$

$$
\dot{m}_v=3\,\mathrm{kg/s}
$$

$\dot{m}$ · Total flow · $3\,\mathrm{kg/s}$  
$x^*$ · Unclipped dome coordinate · $1.01109765$

#### 5. Liquid mass flow

Close the separator mass balance with the liquid outlet.

$$
\dot{m}_l=\dot{m}-\dot{m}_v
$$

$$
\dot{m}_l=3-3
$$

$$
\dot{m}_l=0\,\mathrm{kg/s}
$$

$\dot{m}$ · Total flow · $3\,\mathrm{kg/s}$  
$\dot{m}_v$ · Vapour mass flow · $3\,\mathrm{kg/s}$

#### 6. Distance above saturated vapour

A positive value places the state above the saturated vapour endpoint.

$$
\Delta{h}_g=h_1-h_g
$$

$$
\Delta{h}_g=2700-2674.948
$$

$$
\Delta{h}_g\approx 25.0523\,\mathrm{kJ/kg}
$$

$h_1$ · Inlet enthalpy · $2700\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2674.94768\,\mathrm{kJ/kg}$

### Which state crosses the saturation boundary?

Read the colour as a normalized position relative to saturated liquid and vapour. The physical quality interpretation holds only between zero and one. Inspect 2,700 kJ/kg at 100 and 250 kPa, then confirm the classification with a direct property call.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF03_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Inlet enthalpy (kJ/kg) · 2400 → 2700

Outlet absolute pressure (kPa) · 150 → 100

Unclipped dome coordinate · 0.868325 → 1.0111

[Map data](ESF03_map.csv)

### Predict the outcome

Can a fixed 2,700 kJ/kg stream change phase category as outlet pressure changes?

Compare with the saturated vapour endpoint at 100 and 200 kPa. It lies below the stream enthalpy at 100 kPa and above it at 200 kPa. The latter stream is wet.

### Core equations

A valve creates a large pressure gradient in a short passage. The jet accelerates at the restriction and dissipates downstream. Place the outlet station far enough downstream for velocity to be comparable to the inlet value. If shaft work and external heat transfer are negligible, the measured states share the same specific enthalpy. Temperature can still change substantially.

$$h_2=h_1,\qquad x^*=\frac{h_2-h_f(P)}{h_g(P)-h_f(P)}$$

- $h_1,h_2$ — Inlet and outlet enthalpy (kJ/kg)
- $h_f,h_g$ — Saturated liquid and vapour enthalpy (kJ/kg)
- $P$ — Absolute outlet pressure (kPa)
- $x^*$ — Dome coordinate, quality only inside [0,1] (–)

At a fixed subcritical pressure the saturation endpoints bound mixtures of liquid and vapour. A mass-weighted enthalpy produces the lever rule. The fraction obtained is a mass fraction, so even a small quality can correspond to a large vapour volume. The vapour and liquid have very different specific volumes. A downstream separator must accommodate the volumetric rates.

The lab interpolates saturated water properties at 25 kPa intervals from 50 to 300 kPa. The pressure is absolute. Keep the raw coordinate outside the dome as a phase diagnostic. A coordinate above one implies superheat and a negative coordinate implies compressed liquid. Only the split calculation assigns the entire flow to one phase. At exactly saturated conditions pressure and temperature alone still leave the mixture fraction undetermined.

### Derivation

**Account for pressure work**

For one kilogram crossing a steady control volume, conservation of energy gives q − w = Δh + Δ(V²/2) + gΔz. Here q is heat supplied, w is shaft work delivered and V is velocity. Express all terms in the same energy units. Combine pressure work with internal energy at each station to form h. With negligible heat, work, elevation and speed changes, the remaining equation is h₂ = h₁.

**Eliminate the liquid flow**

Let M be total feed and G the vapour rate. Conservation of mass leaves M − G as liquid. At equilibrium and common pressure, Mh₂ = (M − G)h_f + Gh_g. Collect the terms in G and divide by the positive latent increment to obtain G/M = (h₂ − h_f)/(h_g − h_f). This equality describes a mass fraction only when both outlet rates are nonnegative.

**Calculate pressure sensitivity**

Along an isenthalpic change within the mixture region, differentiate h₂ = (1 − x)h_f + xh_g with respect to pressure. Rearrangement gives dx/dP = −[(1 − x)dh_f/dP + x dh_g/dP]/(h_g − h_f). Both endpoint slopes are positive over the lesson range, so quality falls as pressure increases. At a tabulated node use one-sided slopes for the piecewise linear approximation.

Cancel the steady mass flow from the adiabatic valve enthalpy balance. If velocities matter, add their kinetic energy difference in consistent units before using a property table.

Inside the dome write h₂ = (1 − x)hf + xhg. Subtract hf and divide by the positive latent enthalpy. Vapour flow equals x times the feed and liquid takes the remainder.

For an intermediate pressure interpolate each endpoint separately using the pressure fraction between adjacent nodes. Then form the ratio. Verify near a phase boundary with a direct property call because a small interpolation error can reverse the classification.

### When does an apparent vapour quality lose its meaning?

Throttle water at an inlet enthalpy of 2,700 kJ/kg with negligible heat exchange and changes in kinetic and potential energy. At 200 kPa absolute the approximate saturated liquid and vapour enthalpies are 504.7 and 2,706.2 kJ/kg. The mixture rule gives (2,700 − 504.7) ÷ (2,706.2 − 504.7) = 0.9972. Reduce outlet pressure to 100 kPa. The bounds become 417.5 and 2,674.9 kJ/kg, so the same arithmetic gives 1.011. That result diagnoses an invalid phase assumption. Clipping it to unity would discard approximately 25.1 kJ/kg of superheat above saturated vapour. Evaluate the single-phase state using pressure and enthalpy instead. Near a saturation boundary, repeat the classification at both ends of the enthalpy uncertainty interval. A measurement band spanning the boundary warrants two possible phase interpretations even if a nominal result prints four decimal places.

**Allow the flash vessel to lose heat**

Return to 5 kg/s entering at 700 kJ/kg and a vessel pressure of 150 kPa. Suppose the vessel shell loses 45 kW while external work and velocity changes remain negligible. The mean enthalpy available to both outlets becomes 700 − 45/5 = 691 kJ/kg. Keep the valve itself adiabatic. The loss occurs inside the enlarged boundary.

**Determine the separated flow**

The equilibrium vapour rate is 5 × (691 − 467.13)/(2,693.11 − 467.13) = 0.503 kg/s. This leaves 4.497 kg/s of liquid. Suppose one percent of that liquid leaves as entrained droplets. The overhead meter then sees about 0.503 + 0.045 = 0.548 kg/s of total mass.

**Check the heater credit**

The vapour mass fraction of the overhead is now approximately 0.503/0.548 = 0.918. If the entire overhead condenses or drains to saturated liquid at the same pressure, only the vapour supplies latent duty. Treating the droplets as dry steam overstates that duty by 0.045 × 2,226 ≈ 100 kW. Compare the overhead measurement with an independent water-side heat balance.

### A temperature reading on the saturation line

A pressure-reducing station has a thermowell just downstream of the valve. Operators see the saturation temperature and report dry steam. A saturated mixture at the same pressure gives the same reading. Verify gauge versus absolute pressure, identify the location of the pressure tap and estimate heat exchange between taps. Obtain inlet enthalpy from an independently specified state. Then check the downstream state against both saturation enthalpies at the measured pressure. If the uncertainty band crosses a saturation endpoint, retain the competing phase assignments and request another observation before sizing a downstream heater.

### Check your reasoning

**A throttle passes steam at 2,300 kJ/kg. At discharge take saturated liquid and vapour enthalpies of 420 and 2,680 kJ/kg. How much vapour leaves at 5 kg/s? Assume negligible heat, work and velocity changes.**

- The steady energy balance gives outlet enthalpy 2,300 kJ/kg. Latent enthalpy = 2,680 − 420 = 2260 kJ/kg.
- Quality = (2,300 − 420) ÷ 2,260 = 0.832.
- Vapour flow = 5 × 1,880 ÷ 2,260 = 4.16 kg/s. Liquid flow is 0.84 kg/s.

A saturation-temperature reading alone cannot reveal the liquid loading.

**Using the same illustrative saturation bounds of 420 and 2,680 kJ/kg, should an outlet at 2,710 kJ/kg be reported as 100% quality?**

- Distance above the vapour boundary = 2,710 − 2,680 = 30 kJ/kg.
- The formal two-phase ratio is (2,710 − 420) ÷ (2,680 − 420) = 1.013.
- At 2 kg/s, clipping the state to saturated vapour discards 2 × 30 = 60 kW.

Use the superheated branch. Quality has no two-phase meaning at this state.

**At a valve the steam speed rises from 20 to 140 m/s. If inlet enthalpy is 2,700 kJ/kg, is constant enthalpy accurate to 5 kJ/kg? Neglect heat, shaft work and elevation change.**

- Kinetic energy rises by (140² − 20²) ÷ 2 = 9600 J/kg.
- Convert to 9.6 kJ/kg and subtract from the inlet static enthalpy.
- Outlet static enthalpy = 2,700 − 9.6 = 2690.4 kJ/kg. The correction is 1.92 times the tolerance.

Use stagnation enthalpy or select measurement stations where velocities are comparable.

**Find unclipped dome coordinate (–).**

Outlet absolute pressure 250 kPa · Inlet enthalpy 2400 kJ/kg · Total flow 2 kg/s

#### 1. Saturated liquid

Read saturated liquid enthalpy at the absolute outlet pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(250\,\mathrm{kPa})
$$

$$
h_f\approx 535.345\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $250\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the saturated vapour endpoint at the same pressure. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(250\,\mathrm{kPa})
$$

$$
h_g\approx 2716.49\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $250\,\mathrm{kPa}$

#### 3. Unclipped dome coordinate

Throttling preserves enthalpy. Interpret this coordinate as quality only within the saturation dome.

$$
x^*=\frac{h_1-h_f}{h_g-h_f}
$$

$$
x^*=\frac{2400-535.345}{2716.49-535.345}
$$

$$
x^*\approx 0.854897
$$

$h_1$ · Inlet enthalpy · $2400\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $535.344993\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2716.48955\,\mathrm{kJ/kg}$

At fixed enthalpy, the pressure changes both ends of the saturation interval. Recompute both before interpreting the coordinate as a vapour fraction.

**Find vapour mass flow (kg/s).**

Outlet absolute pressure 100 kPa · Inlet enthalpy 2320 kJ/kg · Total flow 3 kg/s

#### 1. Saturated liquid

Read saturated liquid enthalpy at the absolute outlet pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(100\,\mathrm{kPa})
$$

$$
h_f\approx 417.504\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $100\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the saturated vapour endpoint at the same pressure. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(100\,\mathrm{kPa})
$$

$$
h_g\approx 2674.95\,\mathrm{kJ/kg}
$$

$P$ · Outlet absolute pressure · $100\,\mathrm{kPa}$

#### 3. Unclipped dome coordinate

Throttling preserves enthalpy. Interpret this coordinate as quality only within the saturation dome.

$$
x^*=\frac{h_1-h_f}{h_g-h_f}
$$

$$
x^*=\frac{2320-417.5039}{2674.948-417.5039}
$$

$$
x^*\approx 0.842766
$$

$h_1$ · Inlet enthalpy · $2320\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $417.503911\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2674.94768\,\mathrm{kJ/kg}$

#### 4. Vapour mass flow

Limit the vapour fraction to the physical interval from zero to one.

$$
\dot{m}_v=\dot{m}\,\min\left(1,\,\max\left(0,\,x^*\right)\right)
$$

$$
\dot{m}_v=3\times \min\left(1,\,\max\left(0,\,0.8427657\right)\right)
$$

$$
\dot{m}_v\approx 2.5283\,\mathrm{kg/s}
$$

$\dot{m}$ · Total flow · $3\,\mathrm{kg/s}$  
$x^*$ · Unclipped dome coordinate · $0.842765661$

Inside the dome each increment of inlet enthalpy supplies latent heat. At either endpoint further heating or cooling changes the state without extending the phase fraction beyond its physical bounds.

### Study task

Choose ten water pressures between two tabulated nodes. Compare interpolated saturation enthalpies with independent property-library calls and report where the uncertainty in phase assignment is greatest.

A state table that flags phase ambiguity and invalid extrapolation.

[CoolProp · Fluid states and saturation calls](https://coolprop.org/coolprop/HighLevelAPI.html) · [NIST Chemistry WebBook · Thermophysical properties](https://webbook.nist.gov/chemistry/fluid/)

## ESF04 · Entropy generation and lost work

How much work does a finite temperature difference consume?

### A heat exchanger that closes perfectly can still waste work

A dairy plant uses a hot return loop to warm clean wash water before a final heater. A commissioning test records 300 K at the cold inlet and 330 K at the cold outlet. On the other side the return enters at 360 K and leaves at 330 K. Each stream carries 20 kW for every kelvin of temperature change. Both sets of measurements give 600 kW of heat transfer, yet an engineer reviewing opportunities for power recovery asks where nearly 50 kW of work potential went.

First sketch the exchanger with its actual flow directions. The two 330 K readings are outlets at opposite ends of the equipment. Each is paired locally with an inlet on the other side. The hot inlet sees cold water leaving at 330 K, and the hot outlet sees cold water entering at 300 K. Both local driving differences are 30 K. Placing the two outlets together on the sketch would falsely suggest a zero terminal difference and an impossibly large surface. The temperature readings alone do not establish which points touch across the wall.

![At equal heat capacity rates the two temperature profiles stay 30 K apart. Sum the signed entropy changes of both streams before multiplying by the environmental temperature.](ESF04_equipment.svg)

At equal heat capacity rates the two temperature profiles stay 30 K apart. Sum the signed entropy changes of both streams before multiplying by the environmental temperature.

### Follow a small quantity of heat through the wall

Consider a short element of area passing a positive heat rate dQ from a local hot bulk temperature T_h to a cold bulk temperature T_c. Assume neither stream changes pressure appreciably and neglect axial conduction. The hot fluid loses entropy at a rate dQ/T_h, while the cold fluid gains dQ/T_c. Because the receiving temperature is lower, each kilowatt brings more entropy to the cold stream than it removes from the hot stream. The difference dQ(1/T_c − 1/T_h) is generated during transfer through the films and wall.

This argument clarifies why an arithmetic temperature difference alone gives an incomplete picture. The local generation per unit heat is (T_h − T_c)/(T_hT_c). A 30 K difference between 330 and 300 K generates about 0.303 W/K per kilowatt transferred. The same gap between 630 and 600 K generates about 0.079 W/K per kilowatt. At the higher temperature level, a fixed gap consumes a smaller share of the heat’s potential to do work. Use absolute temperatures in both denominators.

![A bypass around the exchanger. The cold branch reaches 340 K before mixing with bypass water at 300 K. The two thermowells sample different streams.](ESF04_detail.svg)

A bypass around the exchanger. The cold branch reaches 340 K before mixing with bypass water at 300 K. The two thermowells sample different streams.

**What conductance follows from the branch temperatures?**

This test changes the branch heat capacity rate from the equal-flow example. The cold branch carries 15 kW/K. Assume an insulated counterflow exchanger, constant heat capacities and perfect mixing at the return tee.

#### 1. Compute the mixed temperature

With the bypass carrying one quarter of the heat capacity rate, the exchanger branch carries the remaining three quarters.

$$
T_m=(1-b)T_b+bT_i
$$

$$
T_m=0.75(340)+0.25(300)
$$

$$
T_m=330\,\mathrm{K}
$$



#### 2. Check the heat balance

Total flow belongs with the mixed reading. The hot stream falls from 360 to 330 K and independently gives 600 kW. The branch alone gives 15 × 40 = 600 kW.

$$
Q=C_{\rm total}(T_m-T_i)
$$

$$
Q=20(330-300)
$$

$$
Q=600\,\mathrm{kW}
$$



#### 3. Use local terminal differences

The hot end sees 360 − 340 = 20 K, while the cold end sees 330 − 300 = 30 K. Using the mixed temperature would incorrectly assign 20 kW/K to this exchanger.

$$
UA=Q\frac{\ln(\Delta T_2/\Delta T_1)}{\Delta T_2-\Delta T_1}
$$

$$
UA=600\frac{\ln(30/20)}{30-20}
$$

$$
UA\approx24.33\,\mathrm{kW/K}
$$



### Reconstruct the measured loss from the two streams

The capacity rate C is the mass flow multiplied by specific heat. For an incompressible fluid of constant specific heat at negligible pressure change, heating through dT produces an entropy-rate change C dT/T. Integrating the cold side gives 20 ln(330/300) = 1.9062 kW/K. Integrating the hot side in its own flow direction gives 20 ln(330/360) = −1.7402 kW/K. The small difference between these two much larger quantities deserves more precision than either individual displayed value may suggest.

The sum is 0.16598 kW/K. At an environmental temperature of 298 K this represents 49.46 kW of destroyed work potential. One could reconstruct the same result by subtracting the exergy gained by the wash water from the exergy lost by the hot return. The heat duty remains 600 kW. The 49.46 kW should never be entered as a further heat leak in the energy balance. Its value measures how much less work could be obtained after the irreversible exchange for the specified environment.

![Read the hot stream from right to left. The terminal differences are both 30 K.](ESF04_study.svg)

Read the hot stream from right to left. The terminal differences are both 30 K.

### Specify which temperatures can actually change

In the lesson experiment the cold inlet and required duty stay fixed. Lowering the approach from 30 to 15 K moves the required hot inlet from 360 to 345 K and its outlet from 330 to 315 K. The new lost work is about 25.86 kW at 298 K ambient. A lower-temperature heat source has become capable of supplying the same wash-water service. The required exchanger conductance has increased from 20 to 40 kW/K. This combination could support using a cooler return loop while preserving the hotter stream for another process.

What if the installed return loop must still enter at 360 K? Holding both inlet temperatures, both capacity rates and the 600 kW duty fixes the two outlet temperatures. There is no remaining freedom to prescribe a smaller gap. More area would change the heat transferred unless a controller altered a flow, bypass or source temperature. Include any mixing downstream of that bypass when calculating the total generation. An apparent reduction within the exchanger can be offset by irreversibility introduced elsewhere in the network.

### Use the second law to plan a better test

The entropy calculation subtracts two similar quantities. At the cold outlet, the local sensitivity of its stream entropy rate to temperature is C/T = 20/330 = 0.0606 kW/K per kelvin. A 0.5 K error in that reading alone would move the estimated total by about 0.0303 kW/K, nearly 18% of the original value. The same sensor bias also changes calculated cold duty by 10 kW. Compare the two independent duties before interpreting small changes in exergy destruction.

For a retrofit trial, calibrate paired temperature sensors together and report their differential uncertainty. Measure all four temperatures and both flows during the same stable operating window. Use the duty mismatch to investigate a heat leak or a biased probe, then estimate entropy generation from the reconciled states. Repeat across the expected load range. Selecting a heat source requires both a credible work-potential comparison and evidence that the exchanger can achieve the promised outlet temperature under the actual constraints.

### Separate thermal irreversibility from hydraulic loss

Consider a heat exchanger transferring 600 kW at a uniform 30 K gap. Its conductance is 20 kW/K. Halving the gap at the same duty doubles the required conductance. If overall conductance per square metre is unchanged, this doubles the area. As the temperature gap tends toward zero, the thermal entropy generation approaches zero while the required area grows without bound.

This limit alone cannot select the exchanger. A more restrictive passage can increase the pressure drop. At 0.02 m³/s, an extra 100 kPa requires 2 kW of hydraulic power or about 2.86 kW at the shaft for 70% pump efficiency. Compare this penalty with the decrease in lost work before recommending the tighter approach. Record which stream pressures were assumed constant in the thermal comparison.

### Compare the worked cases

The cold entropy gain exceeds the magnitude lost by the hot stream. Multiplying that difference by 298 K converts irreversibility into lost work.

Tighter approach brings the streams closer to reversible heat transfer even with more duty. Conductance must exceed three times the first design, so price additional area.

**Case A**

Terminal difference 30 K · Exchanged heat 600 kW · Each heat capacity rate 20 kW/K · Cold inlet 300 K · Environment 298 K

#### 1. Cold outlet

The cold stream gains the full heat duty.

$$
T_{co}=T_{ci}+\frac{Q}{C}
$$

$$
T_{co}=300+\frac{600}{20}
$$

$$
T_{co}=330\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $300\,\mathrm{K}$  
$Q$ · Exchanged heat · $600\,\mathrm{kW}$  
$C$ · Each heat capacity rate · $20\,\mathrm{kW/K}$

#### 2. Hot inlet

The hot inlet is one terminal difference above the cold outlet.

$$
T_{hi}=T_{co}+\Delta{T}
$$

$$
T_{hi}=330+30
$$

$$
T_{hi}=360\,\mathrm{K}
$$

$T_{co}$ · Cold outlet · $330\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $30\,\mathrm{K}$

#### 3. Hot outlet

Equal heat capacity rates make the two terminal gaps identical.

$$
T_{ho}=T_{ci}+\Delta{T}
$$

$$
T_{ho}=300+30
$$

$$
T_{ho}=330\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $300\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $30\,\mathrm{K}$

#### 4. Cold entropy gain

Use absolute temperatures in the logarithm.

$$
\dot{S}_c=C\,\ln\left(\frac{T_{co}}{T_{ci}}\right)
$$

$$
\dot{S}_c=20\times \ln\left(\frac{330}{300}\right)
$$

$$
\dot{S}_c\approx 1.9062\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $20\,\mathrm{kW/K}$  
$T_{co}$ · Cold outlet · $330\,\mathrm{K}$  
$T_{ci}$ · Cold inlet · $300\,\mathrm{K}$

#### 5. Hot entropy change

Keep the negative sign of the entropy change as the stream cools.

$$
\dot{S}_h=C\,\ln\left(\frac{T_{ho}}{T_{hi}}\right)
$$

$$
\dot{S}_h=20\times \ln\left(\frac{330}{360}\right)
$$

$$
\dot{S}_h\approx -1.74023\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $20\,\mathrm{kW/K}$  
$T_{ho}$ · Hot outlet · $330\,\mathrm{K}$  
$T_{hi}$ · Hot inlet · $360\,\mathrm{K}$

#### 6. Entropy generation

Sum both signed changes across the insulated boundary.

$$
\dot{S}_g=\dot{S}_c+\dot{S}_h
$$

$$
\dot{S}_g=1.906204+\left(-1.740228\right)
$$

$$
\dot{S}_g\approx 0.165976\,\mathrm{kW/K}
$$

$\dot{S}_c$ · Cold entropy gain · $1.9062036\,\mathrm{kW/K}$  
$\dot{S}_h$ · Hot entropy change · $-1.74022754\,\mathrm{kW/K}$

#### 7. Lost work

Multiply the entropy generation rate by the environmental temperature.

$$
\dot{W}_l=T_0\,\dot{S}_g
$$

$$
\dot{W}_l=298\times 0.1659761
$$

$$
\dot{W}_l\approx 49.4609\,\mathrm{kW}
$$

$T_0$ · Environment · $298\,\mathrm{K}$  
$\dot{S}_g$ · Entropy generation · $0.165976056\,\mathrm{kW/K}$

#### 8. Required conductance

With both terminal differences equal, the log-mean difference equals either one.

$$
UA=\frac{Q}{\Delta{T}}
$$

$$
UA=\frac{600}{30}
$$

$$
UA=20\,\mathrm{kW/K}
$$

$Q$ · Exchanged heat · $600\,\mathrm{kW}$  
$\Delta{T}$ · Terminal difference · $30\,\mathrm{K}$

**Case B**

Terminal difference 12 K · Exchanged heat 880 kW · Each heat capacity rate 16 kW/K · Cold inlet 295 K · Environment 290 K

#### 1. Cold outlet

The cold stream gains the full heat duty.

$$
T_{co}=T_{ci}+\frac{Q}{C}
$$

$$
T_{co}=295+\frac{880}{16}
$$

$$
T_{co}=350\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $295\,\mathrm{K}$  
$Q$ · Exchanged heat · $880\,\mathrm{kW}$  
$C$ · Each heat capacity rate · $16\,\mathrm{kW/K}$

#### 2. Hot inlet

The hot inlet is one terminal difference above the cold outlet.

$$
T_{hi}=T_{co}+\Delta{T}
$$

$$
T_{hi}=350+12
$$

$$
T_{hi}=362\,\mathrm{K}
$$

$T_{co}$ · Cold outlet · $350\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $12\,\mathrm{K}$

#### 3. Hot outlet

Equal heat capacity rates make the two terminal gaps identical.

$$
T_{ho}=T_{ci}+\Delta{T}
$$

$$
T_{ho}=295+12
$$

$$
T_{ho}=307\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $295\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $12\,\mathrm{K}$

#### 4. Cold entropy gain

Use absolute temperatures in the logarithm.

$$
\dot{S}_c=C\,\ln\left(\frac{T_{co}}{T_{ci}}\right)
$$

$$
\dot{S}_c=16\times \ln\left(\frac{350}{295}\right)
$$

$$
\dot{S}_c\approx 2.73532\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $16\,\mathrm{kW/K}$  
$T_{co}$ · Cold outlet · $350\,\mathrm{K}$  
$T_{ci}$ · Cold inlet · $295\,\mathrm{K}$

#### 5. Hot entropy change

Keep the negative sign of the entropy change as the stream cools.

$$
\dot{S}_h=C\,\ln\left(\frac{T_{ho}}{T_{hi}}\right)
$$

$$
\dot{S}_h=16\times \ln\left(\frac{307}{362}\right)
$$

$$
\dot{S}_h\approx -2.63674\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $16\,\mathrm{kW/K}$  
$T_{ho}$ · Hot outlet · $307\,\mathrm{K}$  
$T_{hi}$ · Hot inlet · $362\,\mathrm{K}$

#### 6. Entropy generation

Sum both signed changes across the insulated boundary.

$$
\dot{S}_g=\dot{S}_c+\dot{S}_h
$$

$$
\dot{S}_g=2.735325+\left(-2.636743\right)
$$

$$
\dot{S}_g\approx 0.0985813\,\mathrm{kW/K}
$$

$\dot{S}_c$ · Cold entropy gain · $2.73532477\,\mathrm{kW/K}$  
$\dot{S}_h$ · Hot entropy change · $-2.63674343\,\mathrm{kW/K}$

#### 7. Lost work

Multiply the entropy generation rate by the environmental temperature.

$$
\dot{W}_l=T_0\,\dot{S}_g
$$

$$
\dot{W}_l=290\times 0.09858134
$$

$$
\dot{W}_l\approx 28.5886\,\mathrm{kW}
$$

$T_0$ · Environment · $290\,\mathrm{K}$  
$\dot{S}_g$ · Entropy generation · $0.0985813425\,\mathrm{kW/K}$

#### 8. Required conductance

With both terminal differences equal, the log-mean difference equals either one.

$$
UA=\frac{Q}{\Delta{T}}
$$

$$
UA=\frac{880}{12}
$$

$$
UA\approx 73.3333\,\mathrm{kW/K}
$$

$Q$ · Exchanged heat · $880\,\mathrm{kW}$  
$\Delta{T}$ · Terminal difference · $12\,\mathrm{K}$

### What drives the loss of useful work?

The two heat capacity rates change together. At fixed duty, a larger capacity rate shortens each temperature excursion. It also shifts the absolute temperature range. Compare the effect of halving the approach with that of doubling both capacity rates.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF04_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Terminal difference (K) · 30 → 15

Each heat capacity rate (kW/K) · 20 → 20

Lost work (kW) · 49.4609 → 25.8569

[Map data](ESF04_map.csv)

### Predict the outcome

Will changing only ambient temperature alter entropy generation here?

The stream states determine generation. Only the conversion to lost work changes when ambient temperature moves independently.

### Core equations

The hot stream loses entropy as it cools. The cold stream acquires entropy as it warms. For an insulated exchanger carrying no shaft work the energy gained by one equals the energy lost by the other. The entropy changes do not cancel because the same heat passes between different absolute temperatures.

$$\dot S_g=C\ln\frac{T_{ho}}{T_{hi}}+C\ln\frac{T_{co}}{T_{ci}},\qquad \dot W_l=T_0\dot S_g$$

- $\dot S_g$ — Entropy generation rate (kW/K)
- $C$ — Heat capacity rate of each stream (kW/K)
- $T_{hi},T_{ho}$ — Hot inlet and outlet (K)
- $T_{ci},T_{co}$ — Cold inlet and outlet (K)
- $T_0$ — Ambient temperature (K)
- $\dot W_l$ — Lost work rate (kW)

Consider equal heat-capacity rates in counterflow. The temperature difference stays constant along the exchanger. At a fixed duty and cold inlet, raising the hot temperature translates the entire hot profile upward. The hot stream then loses less entropy for each unit of energy transferred. The cold entropy gain is unchanged. This isolates the irreversibility due to the finite driving force.

A tighter approach sacrifices conductance margin. With constant overall coefficient, halving the approach doubles the required area. The reversible limit demands unbounded area at nonzero duty. Pressure drop, fouling, phase changes and the capital cost of surface are excluded. The lost work here is relative to a specified environment and does not imply that an actual turbine could recover the full amount.

### Derivation

**Parametrize position by heat transferred**

Let B be cold inlet temperature, D the common terminal difference, C the shared capacity rate and q the cumulative heat rate measured from the cold inlet. The cold temperature is B + q/C. Walking in the same spatial direction means moving upstream on the hot side, whose temperature rises as B + D + q/C. Their difference remains D at every position for constant equal capacity rates.

**Integrate the local generation**

Sum the elemental entropy production from q = 0 to the total duty Q. The integral of 1/(B + q/C) is C ln(B + q/C). Subtract the corresponding hot contribution and evaluate the endpoints. With H = Q/C, the result is C ln[(B + H)(B + D)/(B(B + D + H))]. The logarithm acts on a dimensionless ratio of absolute temperatures.

**Expose the limiting behaviour**

Expand the numerator and denominator inside the logarithm. Their difference is HD, giving C ln[1 + HD/(B(B + D + H))]. Positive duty and approach guarantee positive generation. For small D the leading term is QD/[B(B + H)]. Cutting an already small gap in half therefore roughly halves this loss while doubling the conductance needed to preserve Q.

Apply Q = CΔT to both streams. Add the specified approach to the cold outlet to find the hot inlet and to the cold inlet to find the hot outlet.

Integrate ds = cp dT/T along each stream at negligible pressure change. Multiplying by mass flow produces the two logarithms. The absence of an external heat flux makes their sum equal to internal generation.

Multiply by ambient temperature to express the loss as power. In the limit of zero approach the logarithms cancel. At the same time UA = Q/approach diverges, explaining the conflict between reversibility and equipment size.

### Can a cold stream gain more entropy than the hot stream loses?

Replace the two constant-temperature reservoirs in a heat-transfer estimate with finite flowing streams. Let the hot stream cool from 420 to 360 K at a heat-capacity rate of 2 kW/K. A cold stream warms from 300 to 340 K at 3 kW/K. Both sides exchange 120 kW. With negligible pressure changes and no environmental heat leak, the hot entropy change is 2 ln(360/420) = −0.3083 kW/K and the cold change is 3 ln(340/300) = 0.3755 kW/K. Their sum is 0.0672 kW/K. At 300 K ambient, the lost work rate is approximately 20.2 kW. Treating each stream as an infinite reservoir at its inlet temperature would instead give 120 × (1/300 − 1/420) = 0.1143 kW/K. Integrating over changing temperatures matters even when both models transfer precisely the same duty.

**Hold the two inlet temperatures fixed**

Consider a new return loop at 390 K facing water at 300 K. Both capacity rates are 20 kW/K. For equal-rate counterflow the terminal difference is 90 − Q/20. With conductance UA, solve Q = UA(90 − Q/20) to obtain Q = 1,800 UA/(20 + UA) in kW when UA is in kW/K.

**Compare three exchanger sizes**

At UA values of 10, 20 and 40 kW/K the transferred duties are 600, 900 and 1,200 kW. The hot and cold outlet pairs are respectively (360, 330), (345, 345) and (330, 360) K. The last pair is feasible in counterflow. The two terminal gaps are still 30 K.

**Interpret the nonmonotonic result**

At 300 K ambient the corresponding lost work rates are 91.6, 103.0 and 91.6 kW. The product of the two outlet temperatures reaches its maximum when the temperatures are equal, so their combined entropy does too. A disconnected exchanger would generate no transfer entropy yet recover no heat. Compare delivered duty and downstream heating requirements before selecting a size.

### A negative entropy budget

A recovered-heat exchanger appears to destroy negative exergy during a product change. Hot-side flow data arrive in one-minute averages, while the downstream resistance thermometer has a long lag. Check that both data sets describe the same material passing through the exchanger. Estimate residence time from holdup and flow, then compare steady windows before and after the transition. Use absolute temperatures for entropy terms and account for pressure losses when material. If heat crosses the insulation, include the temperature of that boundary. A persistently negative generation rate warrants a model or instrumentation investigation.

### Check your reasoning

**A 300 kW duty moves between ideal reservoirs at 450 K and 360 K. How much available work is destroyed at a 300 K reference temperature?**

- The hot reservoir loses 300 ÷ 450 = 0.667 kW/K.
- The cold reservoir gains 300 ÷ 360 = 0.833 kW/K. Net generation is 0.1667 kW/K.
- Destroyed work potential = 300 × (300 ÷ 360 − 300 ÷ 450) = 50 kW.

All 300 kW crosses the exchanger. The 50 kW measures the lost opportunity to produce work.

**In an insulated exchanger, hot and cold capacity rates are both 10 kW/K. The hot stream cools from 400 to 370 K and the cold stream warms from 300 to 330 K. Does equal heat imply zero entropy production?**

- Both duties are 10 × 30 = 300 kW.
- Hot entropy change = 10 ln(370/400) = -0.780 kW/K. Cold entropy change = 10 ln(330/300) = 0.953 kW/K.
- Sum the changes using full precision. Generation = 0.1735 kW/K.

Finite temperature differences generate entropy even with perfect energy closure.

**With a fixed 200 kW transfer from a 400 K reservoir, the receiving reservoir rises from 340 to 380 K between two designs. Does halving the driving force describe this change?**

- The temperature gap falls from 60 to 20 K, a reduction of 66.7%.
- Initial generation = 200 × (1/340 − 1/400) = 0.08824 kW/K.
- Final generation = 200 × (1/380 − 1/400) = 0.02632 kW/K. At fixed U, required area grows by 3 times.

The smaller gap reduces irreversibility but triples area in this isothermal comparison. Screen both capital cost and work potential.

**Find lost work (kW).**

Terminal difference 73 K · Exchanged heat 600 kW · Each heat capacity rate 20 kW/K · Cold inlet 300 K · Environment 298 K

#### 1. Cold outlet

The cold stream gains the full heat duty.

$$
T_{co}=T_{ci}+\frac{Q}{C}
$$

$$
T_{co}=300+\frac{600}{20}
$$

$$
T_{co}=330\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $300\,\mathrm{K}$  
$Q$ · Exchanged heat · $600\,\mathrm{kW}$  
$C$ · Each heat capacity rate · $20\,\mathrm{kW/K}$

#### 2. Hot inlet

The hot inlet is one terminal difference above the cold outlet.

$$
T_{hi}=T_{co}+\Delta{T}
$$

$$
T_{hi}=330+73
$$

$$
T_{hi}=403\,\mathrm{K}
$$

$T_{co}$ · Cold outlet · $330\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $73\,\mathrm{K}$

#### 3. Hot outlet

Equal heat capacity rates make the two terminal gaps identical.

$$
T_{ho}=T_{ci}+\Delta{T}
$$

$$
T_{ho}=300+73
$$

$$
T_{ho}=373\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $300\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $73\,\mathrm{K}$

#### 4. Cold entropy gain

Use absolute temperatures in the logarithm.

$$
\dot{S}_c=C\,\ln\left(\frac{T_{co}}{T_{ci}}\right)
$$

$$
\dot{S}_c=20\times \ln\left(\frac{330}{300}\right)
$$

$$
\dot{S}_c\approx 1.9062\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $20\,\mathrm{kW/K}$  
$T_{co}$ · Cold outlet · $330\,\mathrm{K}$  
$T_{ci}$ · Cold inlet · $300\,\mathrm{K}$

#### 5. Hot entropy change

Keep the negative sign of the entropy change as the stream cools.

$$
\dot{S}_h=C\,\ln\left(\frac{T_{ho}}{T_{hi}}\right)
$$

$$
\dot{S}_h=20\times \ln\left(\frac{373}{403}\right)
$$

$$
\dot{S}_h\approx -1.54716\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $20\,\mathrm{kW/K}$  
$T_{ho}$ · Hot outlet · $373\,\mathrm{K}$  
$T_{hi}$ · Hot inlet · $403\,\mathrm{K}$

#### 6. Entropy generation

Sum both signed changes across the insulated boundary.

$$
\dot{S}_g=\dot{S}_c+\dot{S}_h
$$

$$
\dot{S}_g=1.906204+\left(-1.547163\right)
$$

$$
\dot{S}_g\approx 0.359041\,\mathrm{kW/K}
$$

$\dot{S}_c$ · Cold entropy gain · $1.9062036\,\mathrm{kW/K}$  
$\dot{S}_h$ · Hot entropy change · $-1.54716285\,\mathrm{kW/K}$

#### 7. Lost work

Multiply the entropy generation rate by the environmental temperature.

$$
\dot{W}_l=T_0\,\dot{S}_g
$$

$$
\dot{W}_l=298\times 0.3590408
$$

$$
\dot{W}_l\approx 106.994\,\mathrm{kW}
$$

$T_0$ · Environment · $298\,\mathrm{K}$  
$\dot{S}_g$ · Entropy generation · $0.35904075\,\mathrm{kW/K}$

A wider thermal gap drives a larger entropy increase per unit of heat transferred. Multiplying by ambient temperature converts that entropy generation into lost work.

**Find required conductance (kW/K).**

Terminal difference 12 K · Exchanged heat 840 kW · Each heat capacity rate 16 kW/K · Cold inlet 295 K · Environment 290 K

#### 1. Cold outlet

The cold stream gains the full heat duty.

$$
T_{co}=T_{ci}+\frac{Q}{C}
$$

$$
T_{co}=295+\frac{840}{16}
$$

$$
T_{co}=347.5\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $295\,\mathrm{K}$  
$Q$ · Exchanged heat · $840\,\mathrm{kW}$  
$C$ · Each heat capacity rate · $16\,\mathrm{kW/K}$

#### 2. Hot inlet

The hot inlet is one terminal difference above the cold outlet.

$$
T_{hi}=T_{co}+\Delta{T}
$$

$$
T_{hi}=347.5+12
$$

$$
T_{hi}=359.5\,\mathrm{K}
$$

$T_{co}$ · Cold outlet · $347.5\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $12\,\mathrm{K}$

#### 3. Hot outlet

Equal heat capacity rates make the two terminal gaps identical.

$$
T_{ho}=T_{ci}+\Delta{T}
$$

$$
T_{ho}=295+12
$$

$$
T_{ho}=307\,\mathrm{K}
$$

$T_{ci}$ · Cold inlet · $295\,\mathrm{K}$  
$\Delta{T}$ · Terminal difference · $12\,\mathrm{K}$

#### 4. Cold entropy gain

Use absolute temperatures in the logarithm.

$$
\dot{S}_c=C\,\ln\left(\frac{T_{co}}{T_{ci}}\right)
$$

$$
\dot{S}_c=16\times \ln\left(\frac{347.5}{295}\right)
$$

$$
\dot{S}_c\approx 2.62063\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $16\,\mathrm{kW/K}$  
$T_{co}$ · Cold outlet · $347.5\,\mathrm{K}$  
$T_{ci}$ · Cold inlet · $295\,\mathrm{K}$

#### 5. Hot entropy change

Keep the negative sign of the entropy change as the stream cools.

$$
\dot{S}_h=C\,\ln\left(\frac{T_{ho}}{T_{hi}}\right)
$$

$$
\dot{S}_h=16\times \ln\left(\frac{307}{359.5}\right)
$$

$$
\dot{S}_h\approx -2.52586\,\mathrm{kW/K}
$$

$C$ · Each heat capacity rate · $16\,\mathrm{kW/K}$  
$T_{ho}$ · Hot outlet · $307\,\mathrm{K}$  
$T_{hi}$ · Hot inlet · $359.5\,\mathrm{K}$

#### 6. Entropy generation

Sum both signed changes across the insulated boundary.

$$
\dot{S}_g=\dot{S}_c+\dot{S}_h
$$

$$
\dot{S}_g=2.620629+\left(-2.525863\right)
$$

$$
\dot{S}_g\approx 0.0947661\,\mathrm{kW/K}
$$

$\dot{S}_c$ · Cold entropy gain · $2.62062894\,\mathrm{kW/K}$  
$\dot{S}_h$ · Hot entropy change · $-2.52586287\,\mathrm{kW/K}$

#### 7. Lost work

Multiply the entropy generation rate by the environmental temperature.

$$
\dot{W}_l=T_0\,\dot{S}_g
$$

$$
\dot{W}_l=290\times 0.09476607
$$

$$
\dot{W}_l\approx 27.4822\,\mathrm{kW}
$$

$T_0$ · Environment · $290\,\mathrm{K}$  
$\dot{S}_g$ · Entropy generation · $0.0947660655\,\mathrm{kW/K}$

#### 8. Required conductance

With both terminal differences equal, the log-mean difference equals either one.

$$
UA=\frac{Q}{\Delta{T}}
$$

$$
UA=\frac{840}{12}
$$

$$
UA=70\,\mathrm{kW/K}
$$

$Q$ · Exchanged heat · $840\,\mathrm{kW}$  
$\Delta{T}$ · Terminal difference · $12\,\mathrm{K}$

With both terminal gaps fixed, conductance must scale with duty. A fixed overall coefficient would require the same proportional change in area.

### Study task

Estimate both sensor delays from a controlled step dataset. Compare the fraction of negative apparent entropy-generation rates before and after alignment, separating steady operation from transitions.

A second-law check and a bound on recoverable work.

[MIT OpenCourseWare · Thermodynamics and Climate Change](https://ocw.mit.edu/courses/res-2-008-thermodynamics-and-climate-change-summer-2020/mitres-2-008su22_book.pdf) · [NIST Chemistry WebBook · Thermophysical properties](https://webbook.nist.gov/chemistry/fluid/)

## ESF05 · Physical and chemical exergy

Why can a small hot stream be more valuable than a large warm one?

### Which stream should the plant reserve for high-temperature work?

A food ingredients plant can collect 200 kW of heat from a hot process at 650 K or 1,000 kW from a condenser at 330 K. The environmental reference is 300 K. A designer seeking the largest thermal duty favours the condenser. An engineer considering a work-producing cycle wants to know how much of each duty could become mechanical output. For a first comparison, suppose each process releases heat at its stated temperature and can maintain that temperature throughout the transfer.

An ideal engine receiving heat at 650 K could convert at most 1 − 300/650 of that heat to work, giving 107.7 kW. The much larger condenser duty offers only 90.9 kW on the same basis. A user needing heat at 360 K cannot draw it directly from the 330 K condenser. A wash stream entering at 290 K might nevertheless absorb much of that low-temperature duty. Assess temperature compatibility, the quantity needed and the value of the displaced service alongside the calculated work potential.

![The furnace destroys work potential during conversion. Finite-temperature delivery destroys more. The stack still carries exergy as it crosses the boundary.](ESF05_equipment.svg)

The furnace destroys work potential during conversion. Finite-temperature delivery destroys more. The stack still carries exergy as it crosses the boundary.

### Define precisely what the environment can supply

Imagine bringing a flowing material to the environmental temperature and pressure through ideal reversible equipment. The stream can produce work by expanding, by exchanging heat through reversible engines, or by both mechanisms. To calculate the physical contribution, specify a reference stream of identical composition at the environmental temperature and pressure. Subtract the reference enthalpy and subtract the ambient temperature times the entropy difference. This construction makes a stream at that reference state carry zero physical exergy, irrespective of the numerical origins used in its property tables.

Composition may still differ from the surroundings. A fuel stream arriving at ambient temperature and pressure can release useful energy through reaction. Even nonreacting gases can have work potential when their concentration differs from that of a reference mixture. Recovering it in principle may require selective membranes and reversible mixing. In the lesson, a specified ratio converts lower heating value into chemical exergy for a hypothetical fuel. That ratio summarizes a chemical reference calculation. Applying it to another fuel or a different reference environment would require fresh justification.

![Exergy on each side of a wall. The two control surfaces carry identical heat rates. Their different temperatures determine their reversible work limits.](ESF05_detail.svg)

Exergy on each side of a wall. The two control surfaces carry identical heat rates. Their different temperatures determine their reversible work limits.

**Does an entropy balance give the same loss of work potential?**

Return to the 298 K reference of case A. For this delivery step, assume no heat leakage and no work exchange. Treat 500 K and 360 K as the temperatures at the selected hot and cold boundaries. Exclude the upstream combustor.

#### 1. Price the incoming heat in work units

The environment defines the sink of a reversible engine. Only the fraction above that reference can become work.

$$
B_h=Q(1-T_0/T_h)
$$

$$
B_h=1000\left(1-\frac{298}{500}\right)
$$

$$
B_h=404\,\mathrm{kW}
$$



#### 2. Value the process heat

The process receives all the energy at a lower work fraction. The exergy decrease is 404 − 172.22 = 231.78 kW.

$$
B_c=Q(1-T_0/T_c)
$$

$$
B_c=1000\left(1-\frac{298}{360}\right)
$$

$$
B_c\approx172.22\,\mathrm{kW}
$$



#### 3. Check the second law

The cold reservoir gains entropy and the hot reservoir loses entropy. Multiplying their net gain by the environmental temperature gives the same destruction rate.

$$
D=T_0Q\left(\frac1{T_c}-\frac1{T_h}\right)
$$

$$
D=298(1000)\left(\frac1{360}-\frac1{500}\right)
$$

$$
D\approx231.78\,\mathrm{kW}
$$



### Trace the work potential across a heater and a user

Consider a heater delivering 1,000 kW at 500 K to a distribution stage that supplies the user at 360 K. Set ambient temperature to 300 K, heater efficiency to 80% and the chemical exergy ratio to 1.04. The fuel supplies 1,250 kW on a lower heating value basis and 1,300 kW of chemical exergy. The two values answer different questions. Lower heating value specifies heat release under a chosen product-water convention. Chemical exergy measures the ideal useful work available relative to the chosen chemical environment.

The heater exports 400 kW of thermal exergy at 500 K. Its other 250 kW of energy leaves through an equivalent 370 K thermal outlet that carries 47.30 kW of exergy. The remaining 852.70 kW of fuel exergy is destroyed in the first stage. Only 166.67 kW of work potential reaches the 360 K user, so delivery destroys a further 233.33 kW. Add the two destructions, the export and the useful product. They recover the original 1,300 kW within rounding. Useful exergy efficiency is 12.82%, despite 80% thermal efficiency.

![Case A. Only the first two bars represent destroyed exergy.](ESF05_study.svg)

Case A. Only the first two bars represent destroyed exergy.

### Recognize an improvement that moves the loss

A project team proposes raising delivery temperature at the heater from 500 to 600 K, with the same fuel rate, total heat duty and final user temperature. Supply exergy increases to 500 kW. The first stage now destroys 752.70 kW, a reduction of 100 kW. That result could make the project attractive in a review limited to the heater. Follow the hotter supply to the user. Delivery now destroys 333.33 kW, precisely absorbing the apparent improvement upstream.

The combined destruction is unchanged because every external exergy flow is fixed. To change the outcome, alter an external requirement or recover an additional service. One possibility is to route the high-temperature supply through a process requiring hotter heat before it reaches the lower-temperature user. The first user consumes part of the energy, so the second may need supplemental heat. Rebalance both services before claiming a saving. Another possibility is reducing fuel consumption by recovering genuine exhaust energy into the feed while retaining the same final process output.

### Interpret a low-temperature opportunity near equilibrium

A finite liquid stream returning only slightly warmer than the surroundings has much less work potential than its sensible energy suggests. Let its temperature exceed ambient by θ and assume constant capacity rate C. Cooling to ambient releases Cθ of heat. Its physical exergy at ambient pressure is C[θ − T₀ ln(1 + θ/T₀)]. A series expansion gives approximately Cθ²/(2T₀) when θ is small. Sensible heat falls linearly with the temperature excess, while work potential falls approximately with its square.

For a return at 310 K, ambient at 300 K and C = 10 kW/K, the stream carries 100 kW of sensible heat above ambient but only about 1.63 kW of physical exergy. A temperature measurement error of 1 K matters disproportionately to the latter estimate. Measure the sink temperature and approach requirement before commissioning a work-recovery study. A low-temperature user may justify a simple exchanger where an engine would face very little theoretical output even before accounting for its own irreversibility.

### Move a stack stream across the boundary

Suppose 100 kW of heat equivalent leaves an idealized process at a constant 400 K, with the environment at 300 K. Reversible conversion could in principle yield 25 kW. If the stack crosses the process boundary first, the 25 kW leaves as exergy. If the boundary includes equilibration with the surroundings and no work is captured, that same potential is destroyed within the enlarged system.

A unit ranking is sensitive to this accounting choice. Keep the reference temperature, pressure and chemical environment consistent from one item to the next. A stream cooled all the way to ambient temperature may retain pressure or chemical exergy. Record those omitted terms explicitly before treating a residual as avoidable destruction. The recoverable fraction will also depend on the actual sink temperature.

### Compare the worked cases

Most work potential disappears during fuel conversion. Recovering exported stack exergy alone cannot remove the dominant internal destruction.

The hotter intermediate supply increases the second-stage loss. The user still receives heat at 360 K, so the final quality of the service does not increase.

**Case A**

Supply temperature 500 K · Reference temperature 298 K · Delivered heat 1000 kW · Fuel chemical exergy per LHV 1.04 – · Heater efficiency 80 %

#### 1. Chemical exergy input

Recover fuel input from heater efficiency, then apply the chemical exergy factor.

$$
B_F=\frac{Q\,\beta}{\eta}
$$

$$
B_F=\frac{1000\times 1.04}{0.8}
$$

$$
B_F=1300\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1000\,\mathrm{kW}$  
$\beta$ · Fuel chemical exergy per LHV · $1.04$  
$\eta$ · Heater efficiency · $80\% = 0.8$

#### 2. Heat exergy at supply

The reversible work fraction depends on the absolute supply temperature.

$$
B_Q=Q\,\left(1-\frac{T_0}{T}\right)
$$

$$
B_Q=1000\times \left(1-\frac{298}{500}\right)
$$

$$
B_Q=404\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1000\,\mathrm{kW}$  
$T_0$ · Reference temperature · $298\,\mathrm{K}$  
$T$ · Supply temperature · $500\,\mathrm{K}$

#### 3. Heat exergy at user 360 K

Revalue the same heat at the user temperature of 360 K.

$$
B_u=Q\,\left(1-\frac{T_0}{360}\right)
$$

$$
B_u=1000\times \left(1-\frac{298}{360}\right)
$$

$$
B_u\approx 172.222\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1000\,\mathrm{kW}$  
$T_0$ · Reference temperature · $298\,\mathrm{K}$

#### 4. Exported stack exergy

Value the remaining thermal export at the 370 K stack reference.

$$
B_s=\left(\frac{Q}{\eta}-Q\right)\,\left(1-\frac{T_0}{370}\right)
$$

$$
B_s=\left(\frac{1000}{0.8}-1000\right)\times \left(1-\frac{298}{370}\right)
$$

$$
B_s\approx 48.6486\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1000\,\mathrm{kW}$  
$\eta$ · Heater efficiency · $80\% = 0.8$  
$T_0$ · Reference temperature · $298\,\mathrm{K}$

#### 5. First-stage destruction

Subtract both useful supply exergy and stack export from the chemical input.

$$
D_1=B_F-B_Q-B_s
$$

$$
D_1=1300-404-48.64865
$$

$$
D_1\approx 847.351\,\mathrm{kW}
$$

$B_F$ · Chemical exergy input · $1300\,\mathrm{kW}$  
$B_Q$ · Heat exergy at supply · $404\,\mathrm{kW}$  
$B_s$ · Exported stack exergy · $48.6486486\,\mathrm{kW}$

#### 6. Delivery destruction

Delivery to the cooler user destroys part of the supply work potential.

$$
D_2=B_Q-B_u
$$

$$
D_2=404-172.2222
$$

$$
D_2\approx 231.778\,\mathrm{kW}
$$

$B_Q$ · Heat exergy at supply · $404\,\mathrm{kW}$  
$B_u$ · Heat exergy at user 360 K · $172.222222\,\mathrm{kW}$

#### 7. Exergetic efficiency

Use the final service at 360 K as the product.

$$
\eta_{II}=\frac{B_u}{B_F}
$$

$$
\eta_{II}=\frac{172.2222}{1300}
$$

$$
\eta_{II}\approx 0.132479\;=\;13.2479\,\%
$$

$B_u$ · Heat exergy at user 360 K · $172.222222\,\mathrm{kW}$  
$B_F$ · Chemical exergy input · $1300\,\mathrm{kW}$

**Case B**

Supply temperature 630 K · Reference temperature 305 K · Delivered heat 1200 kW · Fuel chemical exergy per LHV 1.07 – · Heater efficiency 90 %

#### 1. Chemical exergy input

Recover fuel input from heater efficiency, then apply the chemical exergy factor.

$$
B_F=\frac{Q\,\beta}{\eta}
$$

$$
B_F=\frac{1200\times 1.07}{0.9}
$$

$$
B_F\approx 1426.67\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$\beta$ · Fuel chemical exergy per LHV · $1.07$  
$\eta$ · Heater efficiency · $90\% = 0.9$

#### 2. Heat exergy at supply

The reversible work fraction depends on the absolute supply temperature.

$$
B_Q=Q\,\left(1-\frac{T_0}{T}\right)
$$

$$
B_Q=1200\times \left(1-\frac{305}{630}\right)
$$

$$
B_Q\approx 619.048\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$T_0$ · Reference temperature · $305\,\mathrm{K}$  
$T$ · Supply temperature · $630\,\mathrm{K}$

#### 3. Heat exergy at user 360 K

Revalue the same heat at the user temperature of 360 K.

$$
B_u=Q\,\left(1-\frac{T_0}{360}\right)
$$

$$
B_u=1200\times \left(1-\frac{305}{360}\right)
$$

$$
B_u\approx 183.333\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$T_0$ · Reference temperature · $305\,\mathrm{K}$

#### 4. Exported stack exergy

Value the remaining thermal export at the 370 K stack reference.

$$
B_s=\left(\frac{Q}{\eta}-Q\right)\,\left(1-\frac{T_0}{370}\right)
$$

$$
B_s=\left(\frac{1200}{0.9}-1200\right)\times \left(1-\frac{305}{370}\right)
$$

$$
B_s\approx 23.4234\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$\eta$ · Heater efficiency · $90\% = 0.9$  
$T_0$ · Reference temperature · $305\,\mathrm{K}$

#### 5. First-stage destruction

Subtract both useful supply exergy and stack export from the chemical input.

$$
D_1=B_F-B_Q-B_s
$$

$$
D_1=1426.667-619.0476-23.42342
$$

$$
D_1\approx 784.196\,\mathrm{kW}
$$

$B_F$ · Chemical exergy input · $1426.66667\,\mathrm{kW}$  
$B_Q$ · Heat exergy at supply · $619.047619\,\mathrm{kW}$  
$B_s$ · Exported stack exergy · $23.4234234\,\mathrm{kW}$

#### 6. Delivery destruction

Delivery to the cooler user destroys part of the supply work potential.

$$
D_2=B_Q-B_u
$$

$$
D_2=619.0476-183.3333
$$

$$
D_2\approx 435.714\,\mathrm{kW}
$$

$B_Q$ · Heat exergy at supply · $619.047619\,\mathrm{kW}$  
$B_u$ · Heat exergy at user 360 K · $183.333333\,\mathrm{kW}$

#### 7. Exergetic efficiency

Use the final service at 360 K as the product.

$$
\eta_{II}=\frac{B_u}{B_F}
$$

$$
\eta_{II}=\frac{183.3333}{1426.667}
$$

$$
\eta_{II}\approx 0.128505\;=\;12.8505\,\%
$$

$B_u$ · Heat exergy at user 360 K · $183.333333\,\mathrm{kW}$  
$B_F$ · Chemical exergy input · $1426.66667\,\mathrm{kW}$

### How much exergy disappears in delivery?

Follow a line of constant ambient temperature. Raising the intermediate temperature increases the exergy supplied to the exchanger. The 360 K user cannot make use of that extra work potential. Locate the compensation in the conversion loss on the other side of the boundary.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF05_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Supply temperature (K) · 500 → 650

Reference temperature (K) · 298 → 298

Delivery destruction (kW) · 231.778 → 369.316

[Map data](ESF05_map.csv)

### Predict the outcome

Will a hotter supply improve the overall exergetic efficiency at fixed user duty?

The user temperature, heat rate and fuel input are fixed. A higher supply merely moves destruction from the heater to delivery in this model.

### Core equations

Energy conservation treats a kilowatt of heat like a kilowatt of shaft power. Work potential depends on how much of that heat could be converted to work before equilibrium with the environment. A reference environment fixes both temperature and composition. Physical stream exergy compares states at fixed composition. Chemical exergy then accounts for equilibration of the species with the reference environment.

$$e_p=(h-h_0)-T_0(s-s_0),\qquad B_Q=Q(1-T_0/T)$$

- $e_p$ — Specific physical exergy (kJ/kg)
- $h,h_0$ — Stream and reference enthalpies (kJ/kg)
- $s,s_0$ — Stream and reference entropies (kJ/(kg K))
- $T_0,T$ — Environment and heat boundary (K)
- $Q$ — Thermal duty (kW)
- $B_Q$ — Thermal exergy rate (kW)

For a stream with negligible speed and elevation, the physical contribution is its enthalpy change from the dead state less ambient temperature times its entropy change. Apply the heat-reservoir factor only to heat crossing an isothermal boundary. For a cooling fluid, integrate that factor over the falling temperature or use the property difference. A single inlet temperature overstates recoverable work.

Here fuel chemical exergy is supplied as a synthetic multiple of its lower heating value. The heater delivers an isothermal duty, then a second stage degrades that duty to 360 K. Represent the remaining fuel energy as heat exported at 370 K. This is an equivalent thermal outlet, with no combustion-product mixing calculation. Increasing supply temperature raises work potential there but also increases destruction downstream when the user stays at 360 K.

### Derivation

**Derive the stream contribution**

Take one kilogram of flowing material reversibly to its environmental temperature and pressure at fixed composition. Let q₀ be heat received from the environment and w the useful work delivered. With negligible speed and elevation changes, the steady energy balance gives w = h − h₀ + q₀. Reversibility gives q₀ = T₀(s₀ − s). Substitution recovers physical flow exergy. Any entropy production reduces attainable work by T₀ times that production.

**Derive the transfer contribution**

Treat an isothermal heat source separately from a material flow. If its duty Q crosses the boundary at temperature T, it brings entropy Q/T. A reversible converter must reject that same entropy to the environment, requiring a heat rejection T₀Q/T. Subtract this rejection from the incoming duty. The difference Q(1 − T₀/T) is a work rate whenever Q is measured in kW.

**Close the combined account**

Write the chemical input as βQ/η, where β is the given exergy ratio and η is heater efficiency. The equivalent stack duty is Q(1/η − 1). Subtract its exergy and Q(1 − T₀/360) from the chemical input. The intermediate supply temperature cancels. Summing the two calculated destruction rates must reproduce this independent expression at every setting of the supply-temperature control.

Take the difference between the steady energy balance and T₀ times the entropy balance. A stream contributes h − T₀s. Referencing this combination to its ambient value gives physical exergy.

A reversible engine taking Q at T must reject QT₀/T to the environment to close entropy. Subtraction gives its maximum work BQ. The same derivation applies to the equivalent thermal outlet.

Subtract supply and exported exergy from fuel exergy to isolate heater destruction. Subtract user exergy from supply exergy to isolate delivery destruction. Sum the two and check that only external flows remain.

### How much work remains in a cooling stream?

A hot stream cools reversibly from 500 to 350 K at a constant heat-capacity rate of 2 kW/K. Its 300 kW heat release would have a work potential of 120 kW if every unit arrived at 500 K and the environment were at 300 K. The stream actually cools, so the reversible engine must accept heat at successively lower temperatures. Integrating the local work fraction gives 2 × [(500 − 350) − 300 ln(500/350)] = 86.0 kW. The remaining physical exergy at 350 K is still about 7.5 kW relative to 300 K. If the outlet leaves the plant, that residual crosses the boundary. It belongs in the exported exergy account. Assigning it directly to internal destruction would conceal whether a downstream heat user could recover some of it.

**Isolate a composition effect**

Consider a hypothetical binary mixture of ideal, nonreacting gases at 300 K and the environmental pressure. Both components have mole fraction 0.5 in the feed, while the reference mixture contains 0.2 and 0.8. The physical exergy vanishes. To test the remaining work potential, compare the partial pressures of each component with its environmental partial pressure.

**Evaluate the reversible mixing work**

For an ideal gas at constant temperature, integrating molar volume RT/P against pressure gives RT times the logarithm of the pressure ratio. With selective reversible exchange, the mixture contribution per kilomole is RT[0.5 ln(0.5/0.2) + 0.5 ln(0.5/0.8)]. The bracket equals ln(1.25) = 0.22314. Using R = 8.314 kJ/(kmol K) gives 556.6 kJ/kmol.

**Distinguish a ceiling from a project**

At 0.20 kmol/s the available mixing work is about 111.3 kW. Uncontrolled mixing with the reference environment produces no shaft output and dissipates this opportunity. A practical recovery scheme would require selective transport and finite driving forces. The calculation establishes why ambient temperature and pressure alone cannot establish zero total exergy.

### Where the exhaust goes matters

A plant report ranks the boiler as the largest source of irreversibility by charging all stack exergy to destruction. At a boundary around the boiler, exhaust still carries physical and possibly chemical exergy. Place the boundary at an identified sampling plane. Measure composition, temperature, pressure and flow there. Match the fuel chemical-exergy convention to the chosen environment and distinguish reference-state shifts from hardware changes. If the boundary expands to include recovery equipment, transfer the exhaust stream internally. A ranking made with different dead states or product definitions across units can misdirect the next retrofit.

### Check your reasoning

**Two reservoirs provide 1 MW each at 350 K and 500 K. With ambient at 300 K, is their reversible work potential equal?**

- For isothermal heat, multiply duty by 1 − T₀/T. At 350 K the factor is 0.1429.
- The cooler source offers 1,000 × (1 − 300/350) = 142.9 kW.
- The hotter source offers 1,000 × (1 − 300/500) = 400 kW, or 2.8 times as much.

The higher-temperature source has greater work potential. Actual recovery needs a feasible sink and a finite heat-transfer area.

**A steady unit receives 900 kW of fuel exergy. Useful products carry 500 kW, exhaust carries 140 kW and other external transfers are negligible. Is destruction 400 kW?**

- The difference between input and useful output is 900 − 500 = 400 kW.
- Subtract exergy still leaving in the exhaust. Destruction = 400 − 140 = 260 kW.
- At T₀ = 300 K this implies generation of 260 ÷ 300 = 0.867 kW/K.

Treat the 140 kW as an exported resource subject to recovery limits. Including it in destruction would exaggerate internal irreversibility.

**For a stream, h − h₀ = 600 kJ/kg and s − s₀ = 1.6 kJ/(kg·K) at T₀ = 300 K. Chemical exergy adds 40 kJ/kg. How much is missed at 3 kg/s if composition is ignored?**

- Physical contribution = 600 − 300 × 1.6 = 120 kJ/kg.
- Combined contribution = 120 + 40 = 160 kJ/kg, or 480 kW.
- The omitted contribution is 3 × 40 = 120 kW, or 25% of the total.

The 25% error is avoidable when the chemical term and physical properties share a consistent environment.

**Find heat exergy at supply (kW).**

Supply temperature 635 K · Reference temperature 298 K · Delivered heat 1000 kW · Fuel chemical exergy per LHV 1.04 – · Heater efficiency 80 %

#### 1. Chemical exergy input

Recover fuel input from heater efficiency, then apply the chemical exergy factor.

$$
B_F=\frac{Q\,\beta}{\eta}
$$

$$
B_F=\frac{1000\times 1.04}{0.8}
$$

$$
B_F=1300\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1000\,\mathrm{kW}$  
$\beta$ · Fuel chemical exergy per LHV · $1.04$  
$\eta$ · Heater efficiency · $80\% = 0.8$

#### 2. Heat exergy at supply

The reversible work fraction depends on the absolute supply temperature.

$$
B_Q=Q\,\left(1-\frac{T_0}{T}\right)
$$

$$
B_Q=1000\times \left(1-\frac{298}{635}\right)
$$

$$
B_Q\approx 530.709\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1000\,\mathrm{kW}$  
$T_0$ · Reference temperature · $298\,\mathrm{K}$  
$T$ · Supply temperature · $635\,\mathrm{K}$

A hotter source raises the fraction of a fixed heat flow that could ideally become work.

**Find delivery destruction (kW).**

Supply temperature 630 K · Reference temperature 307 K · Delivered heat 1200 kW · Fuel chemical exergy per LHV 1.07 – · Heater efficiency 90 %

#### 1. Chemical exergy input

Recover fuel input from heater efficiency, then apply the chemical exergy factor.

$$
B_F=\frac{Q\,\beta}{\eta}
$$

$$
B_F=\frac{1200\times 1.07}{0.9}
$$

$$
B_F\approx 1426.67\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$\beta$ · Fuel chemical exergy per LHV · $1.07$  
$\eta$ · Heater efficiency · $90\% = 0.9$

#### 2. Heat exergy at supply

The reversible work fraction depends on the absolute supply temperature.

$$
B_Q=Q\,\left(1-\frac{T_0}{T}\right)
$$

$$
B_Q=1200\times \left(1-\frac{307}{630}\right)
$$

$$
B_Q\approx 615.238\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$T_0$ · Reference temperature · $307\,\mathrm{K}$  
$T$ · Supply temperature · $630\,\mathrm{K}$

#### 3. Heat exergy at user 360 K

Revalue the same heat at the user temperature of 360 K.

$$
B_u=Q\,\left(1-\frac{T_0}{360}\right)
$$

$$
B_u=1200\times \left(1-\frac{307}{360}\right)
$$

$$
B_u\approx 176.667\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$T_0$ · Reference temperature · $307\,\mathrm{K}$

#### 4. Exported stack exergy

Value the remaining thermal export at the 370 K stack reference.

$$
B_s=\left(\frac{Q}{\eta}-Q\right)\,\left(1-\frac{T_0}{370}\right)
$$

$$
B_s=\left(\frac{1200}{0.9}-1200\right)\times \left(1-\frac{307}{370}\right)
$$

$$
B_s\approx 22.7027\,\mathrm{kW}
$$

$Q$ · Delivered heat · $1200\,\mathrm{kW}$  
$\eta$ · Heater efficiency · $90\% = 0.9$  
$T_0$ · Reference temperature · $307\,\mathrm{K}$

#### 5. First-stage destruction

Subtract both useful supply exergy and stack export from the chemical input.

$$
D_1=B_F-B_Q-B_s
$$

$$
D_1=1426.667-615.2381-22.7027
$$

$$
D_1\approx 788.726\,\mathrm{kW}
$$

$B_F$ · Chemical exergy input · $1426.66667\,\mathrm{kW}$  
$B_Q$ · Heat exergy at supply · $615.238095\,\mathrm{kW}$  
$B_s$ · Exported stack exergy · $22.7027027\,\mathrm{kW}$

#### 6. Delivery destruction

Delivery to the cooler user destroys part of the supply work potential.

$$
D_2=B_Q-B_u
$$

$$
D_2=615.2381-176.6667
$$

$$
D_2\approx 438.571\,\mathrm{kW}
$$

$B_Q$ · Heat exergy at supply · $615.238095\,\mathrm{kW}$  
$B_u$ · Heat exergy at user 360 K · $176.666667\,\mathrm{kW}$

The ambient reference changes the work potential of both heat streams. The difference is the exergy destroyed during transfer.

### Study task

Recalculate the same equipment ranking at three ambient temperatures. Hold the physical states fixed, then repeat with measured seasonal states. Attribute any rank reversal to reference choice or actual operating changes.

An exergy balance and a ranked list of improvement targets.

[MIT OpenCourseWare · Thermodynamics and Climate Change](https://ocw.mit.edu/courses/res-2-008-thermodynamics-and-climate-change-summer-2020/mitres-2-008su22_book.pdf) · [NIST Chemistry WebBook · Methane thermochemistry](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=1)

## ESF06 · Combustion and heating values

How much heat does wet methane actually release?

### Follow two water streams through the same furnace

A food plant burns methane to heat a wash circuit. A contractor proposes a flue gas condenser and estimates the extra duty from the fuel meter. A second estimate uses the amount collected in the condensate tank. The two predictions disagree even on a steady production day. To find the reason, trace hydrogen through the furnace, then trace every route by which liquid or vapour crosses the proposed exchanger. The mass of water produced by the reaction is only one part of the accounting.

For this idealized case imagine a separately metered liquid stream joining the fuel at the boundary. This lets us vary water loading without changing the methane molecule. Real sources of moisture can include humid intake air and a wet secondary fuel. They enter at different temperatures and physical states. A liquid arriving at the reference temperature contributes zero sensible heat on the chosen water basis. A vapour stream arriving at that temperature already carries latent energy. Treating these two feeds alike can make imported steam appear to be a fuel saving.

![Burning one kilogram of methane makes 2.25 kg of water. Feed moisture enters separately. Only the fraction condensed returns its latent contribution in the model.](ESF06_equipment.svg)

Burning one kilogram of methane makes 2.25 kg of water. Feed moisture enters separately. Only the fraction condensed returns its latent contribution in the model.

### Reconstruct the dry exhaust from one carbon atom

Use a basis of one kilomole of CH₄ and let λ denote supplied oxygen divided by stoichiometric demand. For complete oxidation the single carbon atom leaves in CO₂. Four hydrogen atoms require two molecules of H₂O. These products contain four oxygen atoms, so the reaction consumes two O₂ molecules. A supply of 2λ kilomoles leaves 2(λ − 1) unused. Dry air brings along 7.52λ kilomoles of nitrogen under the laboratory convention. The dry outlet therefore contains 9.52λ − 1 kilomoles.

An analyser reporting a dry oxygen fraction y measures 2(λ − 1)/(9.52λ − 1). Solving for λ gives (2 − y)/(2 − 9.52y). At y = 0.04587 the inferred air ratio is about 1.25. This inversion relies on the assumed fuel and complete conversion. If air enters through a leaking duct downstream, that same reading can occur at a lower burner air ratio. Two sample locations and a carbon balance provide a more discriminating test than a single precise oxygen reading.

![Condensate recovery. Count reaction water and feed moisture before dividing the measured drain flow by the total water available.](ESF06_detail.svg)

Condensate recovery. Count reaction water and feed moisture before dividing the measured drain flow by the total water available.

**How much does half condensation add to the case A heat release?**

Use the dry methane rate from case A. In this test the drain collects 110 kg/h at steady state. Assume all liquid is recovered, no liquid accumulates and sensible heat corrections are excluded.

#### 1. Count the water entering the recovery unit

Each kilogram of methane produces 2.25 kg of reaction water. The feed carries another 40 kg/h that also enters the flue gas.

$$
\dot m_w=2.25\dot m_f+\dot m_{\rm feed,w}
$$

$$
\dot m_w=2.25(80)+40
$$

$$
\dot m_w=220\,\mathrm{kg/h}
$$



#### 2. Calculate the condensed fraction

The reaction-only denominator would give 61.11%. Measure the remaining water in the stack if an independent check is available.

$$
c=\frac{\dot m_{\rm drain}}{\dot m_w}
$$

$$
c=\frac{110}{220}
$$

$$
c=0.50=50\%
$$



#### 3. Recover the latent energy

Convert MJ/h to kW. The idealized 1,084 kW reference then rises to 1,158.56 kW. Useful exchanger duty also depends on outlet temperatures and losses.

$$
\Delta\dot Q=\frac{\dot m_{\rm drain}L}{3.6}
$$

$$
\Delta\dot Q=\frac{110(2.44)}{3.6}
$$

$$
\Delta\dot Q\approx74.56\,\mathrm{kW}
$$



### Put enthalpy on a common reference

Imagine cooling the products all the way back to the initial temperature, with every water molecule ending as liquid. The heat delivered along that hypothetical path is the higher heating value of the dry methane when the added water also began as liquid. Now reverse one operation. Evaporate exactly the water that actually leaves the reference boundary as vapour. The energy consumed in this reversal reduces the recoverable heat. Enthalpy is a state function, so the calculation does not require droplets to follow this route in the real furnace.

At 96 kg/h methane and 24 kg/h liquid, the wet feed rate is 120 kg/h. Complete reaction generates another 216 kg/h of water. With all 240 kg/h leaving as vapour, the reference release is 96 × 55.49 − 240 × 2.44 = 4,741.44 MJ/h, or 1,317.07 kW. Divide by 120 kg/h to obtain 39.512 MJ/kg wet. A purchase contract priced per kilogram of dry methane and a weigh scale reporting wet tonnes require different denominators even though the furnace receives exactly the same energy.

![Even full condensation leaves a wet-mass denominator penalty.](ESF06_study.svg)

Even full condensation leaves a wet-mass denominator penalty.

### Find the point where cooling begins to recover liquid

The heat exchanger first cools a mixture of permanent gases and water vapour. Before condensation, the water mole fraction stays approximately constant at fixed pressure. Condensation begins when the saturation pressure at the local surface temperature falls below the vapour partial pressure. Additional air dilutes the vapour, lowering its partial pressure. This creates an important link between excess air and latent heat recovery even though the ideal chemical release at a specified condensation fraction has no air term.

As the gas cools, liquid drains away and the vapour fraction decreases. A calculation that uses the inlet dew point for the entire exchanger misses this changing driving force. When the return water is too warm, an installed condenser may deliver mostly sensible heat. When a cold wash stream is available only briefly, sizing on the lowest recorded inlet temperature can greatly overstate annual recovery. Match gas and water records by time and compare the resulting heat profile with the actual demand for preheated water.

### Distinguish recovered heat from water collection

A tank level provides a mass measurement only after accounting for drainage, holdup, makeup and any wash water entering the system. During a load change the vessel can fill while the exchanger is cooling down, then continue draining after the burner rate falls. Use integrated flows over a period with comparable starting and ending liquid inventories. Measure the water-side temperature rise and flow independently. The heat absorbed there includes sensible cooling of the gas and liquid as well as condensation.

In the limiting case of full condensation, the wet-feed reference calculation returns the entire dry-fuel higher heating value per kilogram of methane. Any finite-temperature outlet in equilibrium with liquid still carries some vapour. Use the full-condensation result as an upper reference and compute a feasible fraction from the intended outlet conditions. A useful investment comparison then subtracts fan and pump costs and considers the hours when a receiving process can accept the recovered heat.

### Check what the oxygen analyser excludes

For every mole of methane burned with 20% excess dry air, the feed supplies 2.4 mol of oxygen and 9.024 mol of nitrogen on the assumed air basis. Complete combustion leaves 0.4 mol of oxygen, 1 mol of carbon dioxide and 2 mol of water. The dry oxygen fraction is 0.4 divided by 10.424, about 3.84%. The wet fraction is 0.4 divided by 12.424, about 3.22%.

Adding water to the feed increases the wet denominator again, even at identical stoichiometry. Check whether the sampling line removes condensate before comparing the analyser with the calculation. The reference heating value assumes specified product states. Estimating actual furnace duty additionally requires the sensible enthalpy of the departing nitrogen, residual oxygen, water and carbon dioxide at measured stack conditions.

### Compare the worked cases

The water carried with the methane absorbs latent energy. At 80 kg/h dry fuel, multiplying by 1.5 converts to the wet feed before evaluating duty.

Full condensation restores the dry HHV contribution. The extra water still lowers the heat released per kilogram of wet feed.

**Case A**

Excess dry air 15 % · Feed moisture 0.5 kg/kg CH₄ · Exhaust water condensed 0 % · Dry methane 80 kg/h

#### 1. Oxygen supplied

Complete combustion needs two moles of oxygen per mole of methane. Apply excess air to that requirement.

$$
n_{\mathrm{O_2}}=\nu_{\mathrm{O_2}}\,\left(1+e\right)
$$

$$
n_{\mathrm{O_2}}=2\times \left(1+0.15\right)
$$

$$
n_{\mathrm{O_2}}=2.3\,\mathrm{kmol\,O_2/kmol\,CH_4}
$$

$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$e$ · Excess dry air · $15\% = 0.15$

#### 2. Nitrogen supplied

Dry air carries 3.76 moles of nitrogen per mole of supplied oxygen.

$$
n_{\mathrm{N_2}}=r_{\mathrm{air}}\,n_{\mathrm{O_2}}
$$

$$
n_{\mathrm{N_2}}=3.76\times 2.3
$$

$$
n_{\mathrm{N_2}}=8.648\,\mathrm{kmol\,N_2/kmol\,CH_4}
$$

$r_{\mathrm{air}}$ · Nitrogen to oxygen ratio in dry air · $3.76\,\mathrm{kmol\,N_2/kmol\,O_2}$  
$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.3\,\mathrm{kmol\,O_2/kmol\,CH_4}$

#### 3. Water in the exhaust before condensation

Convert reaction water to a mass basis, then add the liquid entering with the fuel.

$$
w_t=\frac{\nu_{\mathrm{H_2O}}\,M_{\mathrm{H_2O}}}{M_{\mathrm{CH_4}}}+w
$$

$$
w_t=\frac{2\times 18}{16}+0.5
$$

$$
w_t=2.75\,\mathrm{kg\,water/kg\,CH_4}
$$

$\nu_{\mathrm{H_2O}}$ · Water formed by complete combustion · $2\,\mathrm{kmol\,H_2O/kmol\,CH_4}$  
$M_{\mathrm{H_2O}}$ · Water molar mass · $18\,\mathrm{kg/kmol}$  
$M_{\mathrm{CH_4}}$ · Methane molar mass · $16\,\mathrm{kg/kmol}$  
$w$ · Feed moisture · $0.5\,\mathrm{kg/kg\,CH_4}$

#### 4. Oxygen in dry flue gas

Count only carbon dioxide, nitrogen and unused oxygen in the dry exhaust. One mole of methane yields one mole of carbon dioxide.

$$
y_{\mathrm{O_2,dry}}=\frac{n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}{1+n_{\mathrm{N_2}}+n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}
$$

$$
y_{\mathrm{O_2,dry}}=\frac{2.3-2}{1+8.648+2.3-2}
$$

$$
y_{\mathrm{O_2,dry}}\approx 0.0301568\;=\;3.01568\,\%
$$

$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.3\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$n_{\mathrm{N_2}}$ · Nitrogen supplied · $8.648\,\mathrm{kmol\,N_2/kmol\,CH_4}$

#### 5. Higher heating value

Add the latent heat of the reaction water to the dry lower heating value.

$$
H_H=H_L+w_r\,L
$$

$$
H_H=50+2.25\times 2.44
$$

$$
H_H=55.49\,\mathrm{MJ/kg\,CH_4}
$$

$H_L$ · Lower heating value · $50\,\mathrm{MJ/kg\,CH_4}$  
$w_r$ · Water formed by reaction · $2.25\,\mathrm{kg/kg\,CH_4}$  
$L$ · Latent heat of water · $2.44\,\mathrm{MJ/kg\,water}$

#### 6. Heat release per kilogram of wet feed

Deduct the latent heat carried out by uncondensed water. Divide by the total wet feed per kilogram of dry methane.

$$
H_w=\frac{H_H-w_t\,\left(1-c\right)\,L}{1+w}
$$

$$
H_w=\frac{55.49-2.75\times \left(1-0\right)\times 2.44}{1+0.5}
$$

$$
H_w=32.52\,\mathrm{MJ/kg\,wet\,feed}
$$

$H_H$ · Higher heating value · $55.49\,\mathrm{MJ/kg\,CH_4}$  
$w_t$ · Product water · $2.75\,\mathrm{kg\,water/kg\,CH_4}$  
$c$ · Exhaust water condensed · $0\% = 0$  
$L$ · Latent heat of water · $2.44\,\mathrm{MJ/kg\,water}$  
$w$ · Feed moisture · $0.5\,\mathrm{kg/kg\,CH_4}$

#### 7. Total heat release rate

Multiply by the wet feed rate. Divide MJ/h by 3.6 to obtain kW. The wet feed rate is 120 kg/h.

$$
\dot{Q}=\frac{H_w\,\dot{m}_f\,\left(1+w\right)}{3.6}
$$

$$
\dot{Q}=\frac{32.52\times 80\times \left(1+0.5\right)}{3.6}
$$

$$
\dot{Q}=1084\,\mathrm{kW}
$$

$H_w$ · Heat release per wet feed · $32.52\,\mathrm{MJ/kg\,wet\,feed}$  
$\dot{m}_f$ · Dry methane · $80\,\mathrm{kg/h}$  
$w$ · Feed moisture · $0.5\,\mathrm{kg/kg\,CH_4}$

#### 8. Wet flue flow before condensation

Add the masses of methane, feed water and dry air before removing any condensate.

$$
\dot{m}_g=\dot{m}_f\,\left(1+w+\frac{n_{\mathrm{O_2}}\,M_{\mathrm{O_2}}+n_{\mathrm{N_2}}\,M_{\mathrm{N_2}}}{M_{\mathrm{CH_4}}}\right)
$$

$$
\dot{m}_g=80\times \left(1+0.5+\frac{2.3\times 32+8.648\times 28}{16}\right)
$$

$$
\dot{m}_g=1698.72\,\mathrm{kg/h}
$$

$\dot{m}_f$ · Dry methane · $80\,\mathrm{kg/h}$  
$w$ · Feed moisture · $0.5\,\mathrm{kg/kg\,CH_4}$  
$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.3\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$M_{\mathrm{O_2}}$ · Oxygen molar mass · $32\,\mathrm{kg/kmol}$  
$n_{\mathrm{N_2}}$ · Nitrogen supplied · $8.648\,\mathrm{kmol\,N_2/kmol\,CH_4}$  
$M_{\mathrm{N_2}}$ · Nitrogen molar mass · $28\,\mathrm{kg/kmol}$  
$M_{\mathrm{CH_4}}$ · Methane molar mass · $16\,\mathrm{kg/kmol}$

**Case B**

Excess dry air 40 % · Feed moisture 1.2 kg/kg CH₄ · Exhaust water condensed 100 % · Dry methane 120 kg/h

#### 1. Oxygen supplied

Complete combustion needs two moles of oxygen per mole of methane. Apply excess air to that requirement.

$$
n_{\mathrm{O_2}}=\nu_{\mathrm{O_2}}\,\left(1+e\right)
$$

$$
n_{\mathrm{O_2}}=2\times \left(1+0.4\right)
$$

$$
n_{\mathrm{O_2}}=2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}
$$

$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$e$ · Excess dry air · $40\% = 0.4$

#### 2. Nitrogen supplied

Dry air carries 3.76 moles of nitrogen per mole of supplied oxygen.

$$
n_{\mathrm{N_2}}=r_{\mathrm{air}}\,n_{\mathrm{O_2}}
$$

$$
n_{\mathrm{N_2}}=3.76\times 2.8
$$

$$
n_{\mathrm{N_2}}=10.528\,\mathrm{kmol\,N_2/kmol\,CH_4}
$$

$r_{\mathrm{air}}$ · Nitrogen to oxygen ratio in dry air · $3.76\,\mathrm{kmol\,N_2/kmol\,O_2}$  
$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}$

#### 3. Water in the exhaust before condensation

Convert reaction water to a mass basis, then add the liquid entering with the fuel.

$$
w_t=\frac{\nu_{\mathrm{H_2O}}\,M_{\mathrm{H_2O}}}{M_{\mathrm{CH_4}}}+w
$$

$$
w_t=\frac{2\times 18}{16}+1.2
$$

$$
w_t=3.45\,\mathrm{kg\,water/kg\,CH_4}
$$

$\nu_{\mathrm{H_2O}}$ · Water formed by complete combustion · $2\,\mathrm{kmol\,H_2O/kmol\,CH_4}$  
$M_{\mathrm{H_2O}}$ · Water molar mass · $18\,\mathrm{kg/kmol}$  
$M_{\mathrm{CH_4}}$ · Methane molar mass · $16\,\mathrm{kg/kmol}$  
$w$ · Feed moisture · $1.2\,\mathrm{kg/kg\,CH_4}$

#### 4. Oxygen in dry flue gas

Count only carbon dioxide, nitrogen and unused oxygen in the dry exhaust. One mole of methane yields one mole of carbon dioxide.

$$
y_{\mathrm{O_2,dry}}=\frac{n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}{1+n_{\mathrm{N_2}}+n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}
$$

$$
y_{\mathrm{O_2,dry}}=\frac{2.8-2}{1+10.528+2.8-2}
$$

$$
y_{\mathrm{O_2,dry}}\approx 0.0648929\;=\;6.48929\,\%
$$

$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$n_{\mathrm{N_2}}$ · Nitrogen supplied · $10.528\,\mathrm{kmol\,N_2/kmol\,CH_4}$

#### 5. Higher heating value

Add the latent heat of the reaction water to the dry lower heating value.

$$
H_H=H_L+w_r\,L
$$

$$
H_H=50+2.25\times 2.44
$$

$$
H_H=55.49\,\mathrm{MJ/kg\,CH_4}
$$

$H_L$ · Lower heating value · $50\,\mathrm{MJ/kg\,CH_4}$  
$w_r$ · Water formed by reaction · $2.25\,\mathrm{kg/kg\,CH_4}$  
$L$ · Latent heat of water · $2.44\,\mathrm{MJ/kg\,water}$

#### 6. Heat release per kilogram of wet feed

Deduct the latent heat carried out by uncondensed water. Divide by the total wet feed per kilogram of dry methane.

$$
H_w=\frac{H_H-w_t\,\left(1-c\right)\,L}{1+w}
$$

$$
H_w=\frac{55.49-3.45\times \left(1-1\right)\times 2.44}{1+1.2}
$$

$$
H_w\approx 25.2227\,\mathrm{MJ/kg\,wet\,feed}
$$

$H_H$ · Higher heating value · $55.49\,\mathrm{MJ/kg\,CH_4}$  
$w_t$ · Product water · $3.45\,\mathrm{kg\,water/kg\,CH_4}$  
$c$ · Exhaust water condensed · $100\% = 1$  
$L$ · Latent heat of water · $2.44\,\mathrm{MJ/kg\,water}$  
$w$ · Feed moisture · $1.2\,\mathrm{kg/kg\,CH_4}$

#### 7. Total heat release rate

Multiply by the wet feed rate. Divide MJ/h by 3.6 to obtain kW. The wet feed rate is 264 kg/h.

$$
\dot{Q}=\frac{H_w\,\dot{m}_f\,\left(1+w\right)}{3.6}
$$

$$
\dot{Q}=\frac{25.22273\times 120\times \left(1+1.2\right)}{3.6}
$$

$$
\dot{Q}\approx 1849.67\,\mathrm{kW}
$$

$H_w$ · Heat release per wet feed · $25.2227273\,\mathrm{MJ/kg\,wet\,feed}$  
$\dot{m}_f$ · Dry methane · $120\,\mathrm{kg/h}$  
$w$ · Feed moisture · $1.2\,\mathrm{kg/kg\,CH_4}$

#### 8. Wet flue flow before condensation

Add the masses of methane, feed water and dry air before removing any condensate.

$$
\dot{m}_g=\dot{m}_f\,\left(1+w+\frac{n_{\mathrm{O_2}}\,M_{\mathrm{O_2}}+n_{\mathrm{N_2}}\,M_{\mathrm{N_2}}}{M_{\mathrm{CH_4}}}\right)
$$

$$
\dot{m}_g=120\times \left(1+1.2+\frac{2.8\times 32+10.528\times 28}{16}\right)
$$

$$
\dot{m}_g=3146.88\,\mathrm{kg/h}
$$

$\dot{m}_f$ · Dry methane · $120\,\mathrm{kg/h}$  
$w$ · Feed moisture · $1.2\,\mathrm{kg/kg\,CH_4}$  
$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$M_{\mathrm{O_2}}$ · Oxygen molar mass · $32\,\mathrm{kg/kmol}$  
$n_{\mathrm{N_2}}$ · Nitrogen supplied · $10.528\,\mathrm{kmol\,N_2/kmol\,CH_4}$  
$M_{\mathrm{N_2}}$ · Nitrogen molar mass · $28\,\mathrm{kg/kmol}$  
$M_{\mathrm{CH_4}}$ · Methane molar mass · $16\,\mathrm{kg/kmol}$

### When does moisture dominate the fuel rating?

Hold the recovered fraction at 100%. Additional moisture still increases the mass handled per unit of methane. Read along a line of constant moisture to isolate the benefit of condensation. Sensible flue losses remain outside this comparison.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF06_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Feed moisture (kg/kg CH₄) · 0.5 → 1

Exhaust water condensed (%) · 0 → 100

Heat release per wet feed (MJ/kg wet) · 32.52 → 27.745

[Map data](ESF06_map.csv)

### Predict the outcome

Why does excess air move the oxygen reading while reference heat stays fixed?

The ideal balance returns the extra oxygen and nitrogen at the reference temperature. A real stack discharges them hot, which introduces a sensible loss.

### Core equations

A calorimeter defines a reaction by specifying both initial and final states. Burning methane to liquid water at a reference temperature recovers more heat than burning the same methane to water vapour at that temperature. The difference comes from condensing water made by reaction. Water carried into a burner with the fuel introduces a second contribution.

$$H_H=H_L+2.25L,\qquad H_w=\frac{H_H-(2.25+w)(1-c)L}{1+w}$$

- $H_H,H_L$ — Dry higher and lower heating values (MJ/kg dry)
- $L$ — Water latent heat (MJ/kg water)
- $w$ — Liquid carried per dry fuel (kg/kg dry)
- $c$ — Condensed fraction (–)
- $H_w$ — Heat per wet feed (MJ/kg wet)

Start with one kilomole of dry methane. Carbon requires one kilomole of carbon dioxide and hydrogen requires two of water. The oxygen balance therefore consumes two kilomoles of oxygen. Each kilomole of oxygen in the idealized dry air brings 3.76 of nitrogen. Excess air leaves unused oxygen in the dry sample. It increases flue mass even when the ideal reference heat of reaction is unchanged.

Use rounded molecular weights of 16, 18, 32 and 28 kg/kmol for methane, water, oxygen and nitrogen. Assume 50 MJ/kg dry methane LHV and 2.44 MJ/kg latent heat at the reference temperature. Added liquid dilutes the feed and consumes vaporization energy when water exits as vapour. The lab varies the recovered fraction of all exhaust water independently of excess air. It omits sensible stack losses, dissociation and incomplete combustion.

### Derivation

**Convert dry inventory to a wet analysis**

Write w as kilograms of liquid added per kilogram of methane. The 16 kg reaction basis brings 16w/18 kilomoles of feed water. Before condensation the total water inventory is B = 2 + 16w/18 kilomoles. Add B to the dry inventory D = 9.52λ − 1 to obtain the wet total. The oxygen fraction falls by the factor D/(D + B) when expressed on this wet basis.

**Relate the concentration change to physical removal**

Let c denote the fraction of all water removed as liquid. The dry gas inventory remains D while the wet gas leaving now contains D + (1 − c)B kilomoles. The water partial pressure is P(1 − c)B/[D + (1 − c)B]. For a saturated outlet, solve this expression for remaining vapour using the outlet saturation pressure and absolute total pressure.

**Separate chemical release from the recovery increment**

Expand the laboratory expression on a dry-mass basis to obtain H = 50 − 2.44w + 2.44c(2.25 + w) in MJ/kg methane. The first two terms describe discharge entirely as vapour. The last term is the reference gain from liquid recovery. Differentiating at fixed w gives 2.44(2.25 + w) MJ/kg per unit increase in c. The available sink constrains how far that increase can go. When c = 1 the w terms cancel before conversion back to the wet basis.

Divide the product water mass of 36 kg by 16 kg methane. The resulting 2.25 kg water per kilogram dry fuel accounts for the difference between dry heating values.

Start at the all-liquid reference. Multiply total water by the uncondensed fraction, then subtract the corresponding latent heat once. Divide by the total wet mass 1 + w.

Convert the rate to kW by multiplying by the wet feed in kg/h and dividing by 3.6 MJ/kWh. With zero moisture and no condensation the result must return the LHV basis.

### Can dry-stack oxygen conceal a fuel moisture penalty?

Consider two deliveries containing the same 1 kg of dry combustible material. One is dry, while the other carries 0.25 kg of liquid water. Moisture on the wet basis is 0.25 ÷ 1.25 = 20%. Suppose the dry fuel releases 20 MJ/kg on a lower heating value basis and vaporizing the extra water costs 2.44 MJ/kg at the chosen reference temperature. The wet batch then offers about 20 − 0.25 × 2.44 = 19.39 MJ before sensible stack losses. Per kilogram delivered this is 19.39 ÷ 1.25 = 15.51 MJ/kg. At the same air supplied per kilogram of dry fuel, complete combustion can leave identical dry exhaust oxygen fractions. The added water disappears in dry gas analysis. Monitor moisture independently and make sure a reported as-received heating value has not already accounted for the vaporization penalty.

**Test a claim of half the exhaust water recovered**

Take the 96 kg/h methane case with w = 0.25 and 25% excess dry air. The supplier proposes recovering half the water while discharging saturated gas at 50 °C and 101.325 kPa. On the one-kilomole basis there are 10.9 kmol dry products and 40/18 = 2.2222 kmol water. The inlet partial pressure is about 17.16 kPa.

**Compute the moisture that must remain**

Use a rounded steam-table saturation pressure of 12.35 kPa at 50 °C. For ideal gases the outlet retains 10.9 × 12.35/(101.325 − 12.35) = 1.513 kmol vapour. That is 27.23 kg per reaction basis. Only 40 − 27.23 = 12.77 kg condenses, giving roughly 31.9% recovery.

**Translate the discrepancy into a heat budget**

The plant burns six kilomoles of methane per hour. The calculated condensate flow is 76.6 kg/h, yielding 76.6 × 2.44/3.6 = 51.9 kW of reference latent credit. Half recovery would credit 81.3 kW. The discrepancy is about 29.4 kW before sensible terms. A colder gas outlet or another dehumidification mechanism would be needed to support the claim. The condensation fraction can be measured independently by comparing dry-gas-normalized humidity at the inlet and outlet over the same collection interval.

### A shipment with more water

A biomass dryer shows a sudden fall in efficiency after a new fuel shipment. The fuel weigh belt reports wet mass while the certificate gives heating value per kilogram of dry solids. Composite the moisture samples over the same interval as the weigh belt. Record whether water from combustion leaves as vapour or liquid and verify whether the calorimeter result already includes incoming moisture. Check the oxygen analyser’s dry or wet basis against the elemental balance. Before investigating the burner, compare energy input on a consistent as-fired basis and measure the actual water removed from product.

### Check your reasoning

**One kmol of methane burns completely with 20% excess dry air. Use 3.76 kmol N₂ per kmol O₂. Is the dry exhaust oxygen fraction 20%?**

- Supply 2 × 1.20 = 2.4 kmol O₂. The excess is 0.4 kmol.
- Nitrogen = 2.4 × 3.76 = 9.024 kmol. Dry products total 1 + 0.4 + 9.024 = 10.424 kmol.
- Dry oxygen fraction = 0.4 ÷ 10.424 = 3.84%. Including 2 kmol water gives 3.22% wet.

Excess air measures supply relative to theory. The analyser measures a fraction of the resulting mixture.

**A 100 kg wet charge contains 30% water by mass. Dry fuel LHV is 18 MJ/kg. Evaporating feed moisture costs 2.4 MJ/kg under the assumed reference. Is 1,800 MJ available?**

- Dry mass = 100 × (1 − 0.30) = 70 kg.
- Dry contribution = 70 × 18 = 1260 MJ. Moisture penalty = 30 × 2.4 = 72 MJ.
- Net charge energy = 1,260 − 72 = 1188 MJ, or 11.88 MJ/kg as fired.

Charge feed moisture only once. Using a measured as-fired LHV and subtracting the same penalty again would understate input.

**A fuel releases 50 MJ/kg on an LHV basis and forms 2.25 kg of water per kilogram of fuel. Use 2.44 MJ/kg latent enthalpy. A condensing unit delivers 51 MJ/kg. Does this violate conservation?**

- Condensation credit = 2.25 × 2.44 = 5.49 MJ/kg of fuel.
- HHV = 50 + 5.49 = 55.49 MJ/kg.
- Efficiencies are 51 ÷ 50 = 102% LHV and 51 ÷ 55.49 = 91.91% HHV.

A condensing unit can exceed 100% on an LHV convention. Label the basis before comparing units.

**Find dry oxygen (%).**

Excess dry air 64 % · Feed moisture 0.5 kg/kg CH₄ · Exhaust water condensed 0 % · Dry methane 80 kg/h

#### 1. Oxygen supplied

Complete combustion needs two moles of oxygen per mole of methane. Apply excess air to that requirement.

$$
n_{\mathrm{O_2}}=\nu_{\mathrm{O_2}}\,\left(1+e\right)
$$

$$
n_{\mathrm{O_2}}=2\times \left(1+0.64\right)
$$

$$
n_{\mathrm{O_2}}=3.28\,\mathrm{kmol\,O_2/kmol\,CH_4}
$$

$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$e$ · Excess dry air · $64\% = 0.64$

#### 2. Nitrogen supplied

Dry air carries 3.76 moles of nitrogen per mole of supplied oxygen.

$$
n_{\mathrm{N_2}}=r_{\mathrm{air}}\,n_{\mathrm{O_2}}
$$

$$
n_{\mathrm{N_2}}=3.76\times 3.28
$$

$$
n_{\mathrm{N_2}}=12.3328\,\mathrm{kmol\,N_2/kmol\,CH_4}
$$

$r_{\mathrm{air}}$ · Nitrogen to oxygen ratio in dry air · $3.76\,\mathrm{kmol\,N_2/kmol\,O_2}$  
$n_{\mathrm{O_2}}$ · Oxygen supplied · $3.28\,\mathrm{kmol\,O_2/kmol\,CH_4}$

#### 3. Water in the exhaust before condensation

Convert reaction water to a mass basis, then add the liquid entering with the fuel.

$$
w_t=\frac{\nu_{\mathrm{H_2O}}\,M_{\mathrm{H_2O}}}{M_{\mathrm{CH_4}}}+w
$$

$$
w_t=\frac{2\times 18}{16}+0.5
$$

$$
w_t=2.75\,\mathrm{kg\,water/kg\,CH_4}
$$

$\nu_{\mathrm{H_2O}}$ · Water formed by complete combustion · $2\,\mathrm{kmol\,H_2O/kmol\,CH_4}$  
$M_{\mathrm{H_2O}}$ · Water molar mass · $18\,\mathrm{kg/kmol}$  
$M_{\mathrm{CH_4}}$ · Methane molar mass · $16\,\mathrm{kg/kmol}$  
$w$ · Feed moisture · $0.5\,\mathrm{kg/kg\,CH_4}$

#### 4. Oxygen in dry flue gas

Count only carbon dioxide, nitrogen and unused oxygen in the dry exhaust. One mole of methane yields one mole of carbon dioxide.

$$
y_{\mathrm{O_2,dry}}=\frac{n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}{1+n_{\mathrm{N_2}}+n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}
$$

$$
y_{\mathrm{O_2,dry}}=\frac{3.28-2}{1+12.3328+3.28-2}
$$

$$
y_{\mathrm{O_2,dry}}\approx 0.0875944\;=\;8.75944\,\%
$$

$n_{\mathrm{O_2}}$ · Oxygen supplied · $3.28\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$n_{\mathrm{N_2}}$ · Nitrogen supplied · $12.3328\,\mathrm{kmol\,N_2/kmol\,CH_4}$

The oxygen left after combustion grows with excess air. The added nitrogen also enlarges the dry flue gas denominator.

**Find heat release per wet feed (MJ/kg wet).**

Excess dry air 40 % · Feed moisture 1.6 kg/kg CH₄ · Exhaust water condensed 100 % · Dry methane 120 kg/h

#### 1. Oxygen supplied

Complete combustion needs two moles of oxygen per mole of methane. Apply excess air to that requirement.

$$
n_{\mathrm{O_2}}=\nu_{\mathrm{O_2}}\,\left(1+e\right)
$$

$$
n_{\mathrm{O_2}}=2\times \left(1+0.4\right)
$$

$$
n_{\mathrm{O_2}}=2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}
$$

$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$e$ · Excess dry air · $40\% = 0.4$

#### 2. Nitrogen supplied

Dry air carries 3.76 moles of nitrogen per mole of supplied oxygen.

$$
n_{\mathrm{N_2}}=r_{\mathrm{air}}\,n_{\mathrm{O_2}}
$$

$$
n_{\mathrm{N_2}}=3.76\times 2.8
$$

$$
n_{\mathrm{N_2}}=10.528\,\mathrm{kmol\,N_2/kmol\,CH_4}
$$

$r_{\mathrm{air}}$ · Nitrogen to oxygen ratio in dry air · $3.76\,\mathrm{kmol\,N_2/kmol\,O_2}$  
$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}$

#### 3. Water in the exhaust before condensation

Convert reaction water to a mass basis, then add the liquid entering with the fuel.

$$
w_t=\frac{\nu_{\mathrm{H_2O}}\,M_{\mathrm{H_2O}}}{M_{\mathrm{CH_4}}}+w
$$

$$
w_t=\frac{2\times 18}{16}+1.6
$$

$$
w_t=3.85\,\mathrm{kg\,water/kg\,CH_4}
$$

$\nu_{\mathrm{H_2O}}$ · Water formed by complete combustion · $2\,\mathrm{kmol\,H_2O/kmol\,CH_4}$  
$M_{\mathrm{H_2O}}$ · Water molar mass · $18\,\mathrm{kg/kmol}$  
$M_{\mathrm{CH_4}}$ · Methane molar mass · $16\,\mathrm{kg/kmol}$  
$w$ · Feed moisture · $1.6\,\mathrm{kg/kg\,CH_4}$

#### 4. Oxygen in dry flue gas

Count only carbon dioxide, nitrogen and unused oxygen in the dry exhaust. One mole of methane yields one mole of carbon dioxide.

$$
y_{\mathrm{O_2,dry}}=\frac{n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}{1+n_{\mathrm{N_2}}+n_{\mathrm{O_2}}-\nu_{\mathrm{O_2}}}
$$

$$
y_{\mathrm{O_2,dry}}=\frac{2.8-2}{1+10.528+2.8-2}
$$

$$
y_{\mathrm{O_2,dry}}\approx 0.0648929\;=\;6.48929\,\%
$$

$n_{\mathrm{O_2}}$ · Oxygen supplied · $2.8\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$\nu_{\mathrm{O_2}}$ · Stoichiometric oxygen demand · $2\,\mathrm{kmol\,O_2/kmol\,CH_4}$  
$n_{\mathrm{N_2}}$ · Nitrogen supplied · $10.528\,\mathrm{kmol\,N_2/kmol\,CH_4}$

#### 5. Higher heating value

Add the latent heat of the reaction water to the dry lower heating value.

$$
H_H=H_L+w_r\,L
$$

$$
H_H=50+2.25\times 2.44
$$

$$
H_H=55.49\,\mathrm{MJ/kg\,CH_4}
$$

$H_L$ · Lower heating value · $50\,\mathrm{MJ/kg\,CH_4}$  
$w_r$ · Water formed by reaction · $2.25\,\mathrm{kg/kg\,CH_4}$  
$L$ · Latent heat of water · $2.44\,\mathrm{MJ/kg\,water}$

#### 6. Heat release per kilogram of wet feed

Deduct the latent heat carried out by uncondensed water. Divide by the total wet feed per kilogram of dry methane.

$$
H_w=\frac{H_H-w_t\,\left(1-c\right)\,L}{1+w}
$$

$$
H_w=\frac{55.49-3.85\times \left(1-1\right)\times 2.44}{1+1.6}
$$

$$
H_w\approx 21.3423\,\mathrm{MJ/kg\,wet\,feed}
$$

$H_H$ · Higher heating value · $55.49\,\mathrm{MJ/kg\,CH_4}$  
$w_t$ · Product water · $3.85\,\mathrm{kg\,water/kg\,CH_4}$  
$c$ · Exhaust water condensed · $100\% = 1$  
$L$ · Latent heat of water · $2.44\,\mathrm{MJ/kg\,water}$  
$w$ · Feed moisture · $1.6\,\mathrm{kg/kg\,CH_4}$

Full condensation recovers the latent component in this idealized balance. Additional water still dilutes each kilogram of wet feed.

### Study task

Use five fuel batches to compare a dry-basis model with an as-fired model. Regress each residual against measured moisture. A remaining slope suggests a missing latent or sensible term.

A consistent fuel comparison on higher and lower heating value bases.

[NIST Chemistry WebBook · Methane thermochemistry](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=1) · [NIST Chemistry WebBook · Thermophysical properties](https://webbook.nist.gov/chemistry/fluid/)

## ESF07 · Boiler performance and stack losses

Can the boiler pass a direct test and fail a loss audit?

### Read a steam test as an energy inventory

At a cannery the morning steam test gives a lower efficiency than the afternoon test, although the stack temperature barely moves. The morning period includes a rise in drum pressure. Some fuel energy has gone into heating metal and water that remain inside the boiler. That energy may reappear as steam during a later pressure decline. A comparison of two short windows can therefore reward the period that draws down stored energy and penalize the one that builds it.

Start with a physical boundary around the boiler and its integral heat recovery surfaces. Mark the fuel and air inlets, feedwater entry, steam export, liquid purge and gas outlet. Include the drum inventory and the metal inside the casing. For a test of duration τ, net input energy minus all transfers out equals the change in stored energy. Dividing by τ makes the inventory term a power. Choose windows with matched pressure and liquid inventory or estimate this term before calling the discrepancy a loss.

![Meter the steam and feed enthalpy for the direct test. The alternative test deducts stack, blowdown and casing losses. The unallocated remainder is a diagnostic residual.](ESF07_equipment.svg)

Meter the steam and feed enthalpy for the direct test. The alternative test deducts stack, blowdown and casing losses. The unallocated remainder is a diagnostic residual.

### Why the feedwater meter belongs in the balance

Every kilogram of liquid entering carries enthalpy acquired upstream. A plant with a hot condensate return can export steam using less firing than a plant supplied with cold makeup at identical pressure and flow. This is a meaningful site advantage. To isolate boiler performance, subtract incoming enthalpy before dividing by purchased energy. If the feed meter is upstream of a deaerator that receives separate steam, the steam entering that vessel must also appear in the selected balance.

Liquid purge complicates even a steady test. A blowdown ratio of 5% of exported steam gives 0.09 kg/s of purge at 1.8 kg/s steam. Feed then totals 1.89 kg/s. The fraction purged on a feed basis is 0.09/1.89 = 4.76%. A conductivity calculation may report this latter fraction. Substitution without converting the denominator creates a systematic discrepancy, especially at high purge rates. A measured feed excess can also include a rise in drum inventory or another liquid branch.

![Two oxygen sampling points. A downstream reading includes any air drawn into the duct between the two samples. The two air ratios use the lesson approximation.](ESF07_detail.svg)

Two oxygen sampling points. A downstream reading includes any air drawn into the duct between the two samples. The two air ratios use the lesson approximation.

**How much leakage would explain a rise from 4% to 6% oxygen?**

Take one kmol of upstream dry gas as a basis. Assume well-mixed gas, a common dry basis and oxygen entering only through the identified air path. Paired readings alone cannot rule out analyser bias.

#### 1. Estimate the upstream air ratio

The lesson uses a simplified oxygen relation for excess air. Apply it where the composition still represents the furnace exit.

$$
\lambda_1=\frac{y_a}{y_a-y_1}
$$

$$
\lambda_1=\frac{0.21}{0.21-0.04}
$$

$$
\lambda_1\approx1.235
$$



#### 2. Test the downstream interpretation

The apparent ratio includes air that did not support combustion. A larger value at this probe alone does not identify the burner setting.

$$
\lambda_2=\frac{y_a}{y_a-y_2}
$$

$$
\lambda_2=\frac{0.21}{0.21-0.06}
$$

$$
\lambda_2=1.400
$$



#### 3. Close the dry oxygen balance

For air addition a, the downstream dry amount becomes 1 + a. Rearrange the mixing balance to express leakage per kmol of upstream dry gas.

$$
a=\frac{y_2-y_1}{y_a-y_2}
$$

$$
a=\frac{0.06-0.04}{0.21-0.06}
$$

$$
a\approx0.1333\,\mathrm{kmol/kmol}
$$



### Infer a gas heat flow from a concentration

A thermocouple reports temperature. Converting its reading to lost power requires the mass of exhaust passing per second and the integral of heat capacity from the reference state. In the laboratory a single mean heat capacity replaces that integral. The model first estimates how much diluting air accompanies a fixed fuel flow. Increasing dry oxygen raises the inferred mass to be heated. Equal outlet temperatures can consequently correspond to different exhaust losses.

The approximate relation 21/(21 − O₂%) is useful for a first estimate. The exact dry methane balance in ESF06 gives a different answer because combustion changes the dry gas mole count. At 4% oxygen the shortcut gives 1.235, while complete methane combustion with the stated nitrogen ratio gives about 1.2105. Compare the inferred mass rates before debating small changes in exchanger efficiency. If the sample is wet, the oxygen concentration must first be converted to the dry convention. Water also contributes to the exhaust heat capacity.

![A crossing indicates agreement between estimates. It does not establish instrument accuracy.](ESF07_study.svg)

A crossing indicates agreement between estimates. It does not establish instrument accuracy.

### Locate a discrepancy by changing one assumption

The nominal laboratory residual is close to 100 kW. Suppose the entire residual arose from an understated steam flow while the purge ratio remained fixed. Each additional kilogram per second would add 2,438 kW of steam duty and 0.05 × 423 = 21.15 kW of purge loss. Closing the residual would require an increase of roughly 0.0406 kg/s. That estimate gives the instrumentation team a scale against which to compare meter accuracy, density compensation and zero drift.

Alternatively, suppose feedwater enthalpy were overstated. Both the calculated steam rise and the calculated purge rise would be too small. With a total feed flow of 1.89 kg/s, closing 100 kW by this mechanism alone requires a reduction of about 52.9 kJ/kg in the assumed inlet enthalpy. For liquid water this corresponds to about 12.6 K at 4.2 kJ/(kg K). The same residual can arise through either mechanism. An independent temperature survey can discriminate between them at modest cost.

### Choose a retrofit test that can detect the expected result

Consider a flue exchanger expected to recover 60 kW. A boiler balance with a typical discrepancy of 100 kW may still detect a change smaller than that discrepancy if the dominant bias repeats in both tests. Conversely, two apparently close balances provide weak evidence when the same biased steam transmitter appears in both calculations. Keep the measurement plan tied to the expected effect. For a small recovery project, metering water flow and temperature change across the new exchanger can provide a more direct observation.

At low load, the assumed constant 100 kW casing allowance becomes a larger fraction of purchased fuel. The laboratory fixes fuel input at 5 MW. Moving only the steam control therefore tests measurement consistency at that firing rate. It does not predict a complete turndown curve. To make that prediction, vary firing, air flow and surface loss together, allow for cycling and assess whether the useful steam duty and delivery pressure remain comparable over the test period.

### Distinguish a changing inventory from a missing loss

A steam drum supplies a sudden load increase. During the first five minutes its stored energy falls by 90 MJ. The temporary contribution to exported duty is 300 kW, even if the burner has yet to respond. At 5 MW fuel input that contribution shifts a direct efficiency calculation by six percentage points. A stack measurement over the same period cannot by itself explain this difference.

Choose a time interval with comparable pressure, water level and temperature at the two ends, or estimate the stored-energy correction. Integrate fuel and exported steam energy before taking the ratio. Changing feedwater conditions require time-matched enthalpies. If a discrepancy survives that correction, repeat the calculation with plausible instrument biases and test whether the uncertainty interval includes zero.

### Compare the worked cases

About 100 kW remains unexplained. A positive gap can indicate additional radiation, an underestimated stack loss or underreported steam.

The exhaust carries away more energy at higher temperature and oxygen. The remaining gap calls for a synchronized test before accepting either efficiency estimate.

**Case A**

Stack temperature 175 °C · Dry flue oxygen 4 % · Blowdown per steam 5 % · Feed enthalpy 340 kJ/kg · Steam flow 1.8 kg/s

#### 1. Approx. air ratio

Estimate the actual to theoretical air ratio from the dry oxygen fraction.

$$
\lambda=\frac{0.21}{0.21-y}
$$

$$
\lambda=\frac{0.21}{0.21-0.04}
$$

$$
\lambda\approx 1.23529
$$

$y$ · Dry flue oxygen · $4\% = 0.04$

#### 2. Wet exhaust

Include 0.1 kg/s of fuel and the actual combustion air at 17.2 kg per kg fuel for stoichiometric operation.

$$
\dot{m}_g=0.1\,\left(1+17.2\,\lambda\right)
$$

$$
\dot{m}_g=0.1\times \left(1+17.2\times 1.235294\right)
$$

$$
\dot{m}_g\approx 2.22471\,\mathrm{kg/s}
$$

$\lambda$ · Approx. air ratio · $1.23529412$

#### 3. Stack sensible loss

Use a mean gas heat capacity of 1.12 kJ/(kg K) above the 25 °C reference.

$$
L_g=\dot{m}_g\,1.12\,\left(T_g-25\right)
$$

$$
L_g=2.224706\times 1.12\times \left(175-25\right)
$$

$$
L_g\approx 373.751\,\mathrm{kW}
$$

$\dot{m}_g$ · Wet exhaust · $2.22470588\,\mathrm{kg/s}$  
$T_g$ · Stack temperature · $175\,{}^\circ\mathrm{C}$

#### 4. Blowdown loss

The blowdown rate is a fraction of steam production. Account for the enthalpy already in the feed.

$$
L_b=m_s\,b\,\left(763-h_w\right)
$$

$$
L_b=1.8\times 0.05\times \left(763-340\right)
$$

$$
L_b=38.07\,\mathrm{kW}
$$

$m_s$ · Steam flow · $1.8\,\mathrm{kg/s}$  
$b$ · Blowdown per steam · $5\% = 0.05$  
$h_w$ · Feed enthalpy · $340\,\mathrm{kJ/kg}$

#### 5. Direct efficiency

Compare the net steam duty at 2,778 kJ/kg with the 5,000 kW fuel input.

$$
\eta_D=\frac{m_s\,\left(2778-h_w\right)}{5000}
$$

$$
\eta_D=\frac{1.8\times \left(2778-340\right)}{5000}
$$

$$
\eta_D=0.87768\;=\;87.768\,\%
$$

$m_s$ · Steam flow · $1.8\,\mathrm{kg/s}$  
$h_w$ · Feed enthalpy · $340\,\mathrm{kJ/kg}$

#### 6. Loss-based efficiency

Subtract stack, blowdown and 100 kW of casing losses from the fuel budget.

$$
\eta_I=1-\frac{L_g+L_b+100}{5000}
$$

$$
\eta_I=1-\frac{373.7506+38.07+100}{5000}
$$

$$
\eta_I\approx 0.897636\;=\;89.7636\,\%
$$

$L_g$ · Stack sensible loss · $373.750588\,\mathrm{kW}$  
$L_b$ · Blowdown loss · $38.07\,\mathrm{kW}$

#### 7. Unallocated heat

Convert the difference between efficiency fractions back to a heat rate.

$$
Q_r=\left(\eta_I-\eta_D\right)\,5000
$$

$$
Q_r=\left(0.8976359-0.87768\right)\times 5000
$$

$$
Q_r\approx 99.7794\,\mathrm{kW}
$$

$\eta_I$ · Loss-based efficiency · $89.76359\% = 0.897635882$  
$\eta_D$ · Direct efficiency · $87.768\% = 0.87768$

#### 8. Implied useful heat

The product is the enthalpy rise above the incoming feedwater.

$$
Q_u=m_s\,\left(2778-h_w\right)
$$

$$
Q_u=1.8\times \left(2778-340\right)
$$

$$
Q_u=4388.4\,\mathrm{kW}
$$

$m_s$ · Steam flow · $1.8\,\mathrm{kg/s}$  
$h_w$ · Feed enthalpy · $340\,\mathrm{kJ/kg}$

**Case B**

Stack temperature 220 °C · Dry flue oxygen 6 % · Blowdown per steam 8 % · Feed enthalpy 260 kJ/kg · Steam flow 1.65 kg/s

#### 1. Approx. air ratio

Estimate the actual to theoretical air ratio from the dry oxygen fraction.

$$
\lambda=\frac{0.21}{0.21-y}
$$

$$
\lambda=\frac{0.21}{0.21-0.06}
$$

$$
\lambda=1.4
$$

$y$ · Dry flue oxygen · $6\% = 0.06$

#### 2. Wet exhaust

Include 0.1 kg/s of fuel and the actual combustion air at 17.2 kg per kg fuel for stoichiometric operation.

$$
\dot{m}_g=0.1\,\left(1+17.2\,\lambda\right)
$$

$$
\dot{m}_g=0.1\times \left(1+17.2\times 1.4\right)
$$

$$
\dot{m}_g=2.508\,\mathrm{kg/s}
$$

$\lambda$ · Approx. air ratio · $1.4$

#### 3. Stack sensible loss

Use a mean gas heat capacity of 1.12 kJ/(kg K) above the 25 °C reference.

$$
L_g=\dot{m}_g\,1.12\,\left(T_g-25\right)
$$

$$
L_g=2.508\times 1.12\times \left(220-25\right)
$$

$$
L_g\approx 547.747\,\mathrm{kW}
$$

$\dot{m}_g$ · Wet exhaust · $2.508\,\mathrm{kg/s}$  
$T_g$ · Stack temperature · $220\,{}^\circ\mathrm{C}$

#### 4. Blowdown loss

The blowdown rate is a fraction of steam production. Account for the enthalpy already in the feed.

$$
L_b=m_s\,b\,\left(763-h_w\right)
$$

$$
L_b=1.65\times 0.08\times \left(763-260\right)
$$

$$
L_b=66.396\,\mathrm{kW}
$$

$m_s$ · Steam flow · $1.65\,\mathrm{kg/s}$  
$b$ · Blowdown per steam · $8\% = 0.08$  
$h_w$ · Feed enthalpy · $260\,\mathrm{kJ/kg}$

#### 5. Direct efficiency

Compare the net steam duty at 2,778 kJ/kg with the 5,000 kW fuel input.

$$
\eta_D=\frac{m_s\,\left(2778-h_w\right)}{5000}
$$

$$
\eta_D=\frac{1.65\times \left(2778-260\right)}{5000}
$$

$$
\eta_D=0.83094\;=\;83.094\,\%
$$

$m_s$ · Steam flow · $1.65\,\mathrm{kg/s}$  
$h_w$ · Feed enthalpy · $260\,\mathrm{kJ/kg}$

#### 6. Loss-based efficiency

Subtract stack, blowdown and 100 kW of casing losses from the fuel budget.

$$
\eta_I=1-\frac{L_g+L_b+100}{5000}
$$

$$
\eta_I=1-\frac{547.7472+66.396+100}{5000}
$$

$$
\eta_I\approx 0.857171\;=\;85.7171\,\%
$$

$L_g$ · Stack sensible loss · $547.7472\,\mathrm{kW}$  
$L_b$ · Blowdown loss · $66.396\,\mathrm{kW}$

#### 7. Unallocated heat

Convert the difference between efficiency fractions back to a heat rate.

$$
Q_r=\left(\eta_I-\eta_D\right)\,5000
$$

$$
Q_r=\left(0.8571714-0.83094\right)\times 5000
$$

$$
Q_r\approx 131.157\,\mathrm{kW}
$$

$\eta_I$ · Loss-based efficiency · $85.71714\% = 0.85717136$  
$\eta_D$ · Direct efficiency · $83.094\% = 0.83094$

#### 8. Implied useful heat

The product is the enthalpy rise above the incoming feedwater.

$$
Q_u=m_s\,\left(2778-h_w\right)
$$

$$
Q_u=1.65\times \left(2778-260\right)
$$

$$
Q_u=4154.7\,\mathrm{kW}
$$

$m_s$ · Steam flow · $1.65\,\mathrm{kg/s}$  
$h_w$ · Feed enthalpy · $260\,\mathrm{kJ/kg}$

### Where does the loss account close?

Find the transition from positive to negative unallocated heat. A negative value means the chosen losses and metered output claim more heat than the fuel supplies. Verify dry oxygen sampling and the stack temperature reference before assigning a cause.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF07_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Stack temperature (°C) · 175 → 250

Dry flue oxygen (%) · 4 → 8

Unallocated heat (kW) · 99.7794 → -251.842

[Map data](ESF07_map.csv)

### Predict the outcome

What if direct efficiency exceeds 100%?

Under the stated noncondensing assumptions the readings are inconsistent. Check steam flow, fuel basis and the observation window. Never clip the reading to force closure.

### Core equations

Two teams observe the same unit. One measures what reaches the steam header. Another estimates what escapes in the exhaust, purge and casing. The first method relies heavily on steam metering. The second depends on gas flow and temperature estimates. Their difference is useful precisely because the dominant measurements differ.

$$\eta_D=\frac{m_s(h_s-h_w)}{F},\qquad \eta_I=1-\frac{L_g+L_b+L_c}{F}$$

- $\eta_D,\eta_I$ — Direct and loss-based efficiency (fraction)
- $m_s$ — Exported steam flow (kg/s)
- $h_s,h_w$ — Steam and feedwater enthalpy (kJ/kg)
- $F$ — Fuel power (kW)
- $L_g,L_b,L_c$ — Stack, purge and casing losses (kW)

For a dry, noncondensing screening balance take 0.1 kg/s methane at 50,000 kJ/kg LHV, steam enthalpy 2,778 kJ/kg and saturated blowdown enthalpy 763 kJ/kg. Fix casing loss at 100 kW. Infer an approximate air ratio from dry oxygen and assume 17.2 kg of theoretical air per kilogram fuel. A wet-gas heat capacity of 1.12 kJ/(kg K) converts the stack rise above 25 °C to loss.

Blowdown is defined per kilogram of exported steam. Every kilogram of purge enters as feedwater first. Counting its entire outlet enthalpy ignores that incoming energy. The indirect efficiency here estimates the duty left for the steam after these losses. The direct test uses actual metered production, allowing inconsistent measurements to remain visible. The oxygen shortcut loses accuracy when air infiltration occurs after combustion.

### Derivation

**Integrate the inventory term**

Let F be chemical input power and S the rate of change in stored energy averaged over a test. With combustion reactants at the reference temperature, the simplified first law gives F + mᵥhᵥ = mₛhₛ + mbhᵦ + Lg + Lc + S. Here mᵥ is feed rate. If liquid mass also accumulates, integrated feed need not equal the combined outlets.

**Eliminate feed at steady mass**

For constant inventory put mᵥ = mₛ + mb and mb = bmₛ, with b the purge ratio as a fraction. The water duty per kilogram of steam becomes A = hₛ − hᵥ + b(hᵦ − hᵥ). At steady energy inventory the steam rate compatible with the gas and casing account is (F − Lg − Lc)/A. This gives an independent estimate of the meter reading.

**Identify the residual sensitivities**

Write the signed residual as R = F − Lg − Lc − mₛA. With fixed gas and casing losses, ∂R/∂mₛ = −A while ∂R/∂hᵥ = mₛ(1 + b). The derivatives have different units and opposite signs. Multiply each by its own plausible instrument error to compare effects in kW. If firing is uncertain, its effect on estimated exhaust flow must also enter. For the nominal steam and purge values A is 2,459.15 kJ/kg and the inferred flow is approximately 1.841 kg/s.

Write inlet water flow as steam plus purge. Move its enthalpy to the outlet terms. This gives steam flow times steam rise and purge flow times liquid rise.

Estimate wet exhaust from fuel plus theoretical air multiplied by 21/(21 − dry oxygen percent). Multiply by heat capacity and temperature rise. Add the casing allowance and purge loss.

Subtract measured steam duty from available duty. Positive gap means unassigned energy. Negative gap means counted outputs exceed available fuel. Investigate reference states and instruments before adjusting either estimate.

### Can two correct efficiency calculations disagree?

Take a boiler using 10 MW of fuel on a higher heating value basis. Steam delivered above the feedwater enthalpy accounts for 8.0 MW. A blowdown stream carries another 0.3 MW above that same feedwater reference, and stack plus casing losses are 1.7 MW. A direct steam-only calculation gives 80%. Subtracting only stack and casing losses gives 83%, which credits the blowdown as if its enthalpy served the intended steam load. Include the 0.3 MW loss and both methods give 80%. Now recover 0.2 MW from blowdown for a separate process user. The expanded boundary can credit 8.2 MW of useful output if the other data hold. If that heat instead preheats the boiler feedwater inside the expanded boundary, recalculate purchased fuel at equal steam duty. Crediting both the fuel reduction and an exported heat service would double-count the recovery.

**Decide whether the residual is distinguishable from zero**

Take the reference 5 MW test. The measured steam duty is 4,388.40 kW, calculated stack loss 373.75 kW, purge 38.07 kW and casing 100 kW. The residual is 99.78 kW. For this extension take fuel as fixed and assume independent estimates of the four output terms, including a separately metered purge.

**Build a conditional uncertainty interval**

Assume standard uncertainties of 1% of steam duty, 10% of stack loss, 5% of purge loss and 15 kW for the casing. The combined standard deviation is the square root of 43.884² + 37.375² + 1.9035² + 15², approximately 59.59 kW. Independence allows the variances to add despite the subtraction in the balance.

**Select the next measurement**

An approximate normal 95% interval is 99.78 ± 1.96 × 59.59, or −17.0 to 216.6 kW. Zero lies within it. The steam duty contributes just over half the variance. Check that channel first. If a shared feedwater temperature enters both duty estimates, recompute their covariance before treating this interval as a plant result. For scale, a nominal 60 kW improvement lies inside the uncertainty of this single test. A paired before-and-after protocol can suppress persistent bias.

### The economizer changed the boundary

After an economizer retrofit, a team measures feedwater enthalpy downstream of the economizer but includes the entire fuel bill. This subtracts the recovered duty when calculating useful heat. Mark inlet and outlet taps on the flow diagram and identify every blowdown or bypass stream. Pair stack temperature with oxygen and gas flow over the same stable interval. Compare the sum of individually measured losses with the difference between fuel input and exported steam duty. Keep the discrepancy visible until the meter bases, ambient reference and leakage paths have been checked.

### Check your reasoning

**A unit supplies 2 kg/s of steam at 2,800 kJ/kg from water at 400 kJ/kg. Fuel input is 6 MW. What error follows from treating steam enthalpy as the useful increment?**

- Enthalpy rise = 2,800 − 400 = 2400 kJ/kg.
- Useful duty = 2 × 2,400 = 4800 kW. Efficiency = 4,800 ÷ 6,000 = 80%.
- Ignoring incoming enthalpy gives 5,600 ÷ 6,000 = 93.33%, an overstatement of 13.33 percentage points.

Only the enthalpy increase belongs to this boiler duty.

**At constant dry gas flow of 8 kg/s and mean heat capacity 1.1 kJ/(kg·K), stack temperature drops from 220 to 170 °C. Added fan demand is 35 kW. Is the gross saving also the net site-energy change?**

- Temperature reduction = 220 − 170 = 50 K.
- Gas sensible loss falls by 8 × 1.1 × 50 = 440 kW.
- If the entire reduction displaces fuel input, net site input falls by 440 − 35 = 405 kW.

The 405 kW estimate assumes equal useful output and unchanged other losses. Price electricity and fuel separately.

**Steam delivery is 4 MW from 5 MW of fuel. Measured stack and shell losses are 740 and 100 kW. Blowdown is 0.2 kg/s at 700 kJ/kg above feedwater. Is the loss account complete?**

- The direct gap is 5,000 − 4,000 = 1000 kW.
- Blowdown loss = 0.2 × 700 = 140 kW. Assigned losses = 740 + 100 + 140 = 980 kW.
- Residual = 1,000 − 980 = 20 kW, or 0.4% of fuel.

Retain a 20 kW closure residual and test it against measurement uncertainty before inventing another loss.

**Find loss-based efficiency (%).**

Stack temperature 240 °C · Dry flue oxygen 4 % · Blowdown per steam 5 % · Feed enthalpy 340 kJ/kg · Steam flow 1.8 kg/s

#### 1. Approx. air ratio

Estimate the actual to theoretical air ratio from the dry oxygen fraction.

$$
\lambda=\frac{0.21}{0.21-y}
$$

$$
\lambda=\frac{0.21}{0.21-0.04}
$$

$$
\lambda\approx 1.23529
$$

$y$ · Dry flue oxygen · $4\% = 0.04$

#### 2. Wet exhaust

Include 0.1 kg/s of fuel and the actual combustion air at 17.2 kg per kg fuel for stoichiometric operation.

$$
\dot{m}_g=0.1\,\left(1+17.2\,\lambda\right)
$$

$$
\dot{m}_g=0.1\times \left(1+17.2\times 1.235294\right)
$$

$$
\dot{m}_g\approx 2.22471\,\mathrm{kg/s}
$$

$\lambda$ · Approx. air ratio · $1.23529412$

#### 3. Stack sensible loss

Use a mean gas heat capacity of 1.12 kJ/(kg K) above the 25 °C reference.

$$
L_g=\dot{m}_g\,1.12\,\left(T_g-25\right)
$$

$$
L_g=2.224706\times 1.12\times \left(240-25\right)
$$

$$
L_g\approx 535.709\,\mathrm{kW}
$$

$\dot{m}_g$ · Wet exhaust · $2.22470588\,\mathrm{kg/s}$  
$T_g$ · Stack temperature · $240\,{}^\circ\mathrm{C}$

#### 4. Blowdown loss

The blowdown rate is a fraction of steam production. Account for the enthalpy already in the feed.

$$
L_b=m_s\,b\,\left(763-h_w\right)
$$

$$
L_b=1.8\times 0.05\times \left(763-340\right)
$$

$$
L_b=38.07\,\mathrm{kW}
$$

$m_s$ · Steam flow · $1.8\,\mathrm{kg/s}$  
$b$ · Blowdown per steam · $5\% = 0.05$  
$h_w$ · Feed enthalpy · $340\,\mathrm{kJ/kg}$

#### 5. Direct efficiency

Compare the net steam duty at 2,778 kJ/kg with the 5,000 kW fuel input.

$$
\eta_D=\frac{m_s\,\left(2778-h_w\right)}{5000}
$$

$$
\eta_D=\frac{1.8\times \left(2778-340\right)}{5000}
$$

$$
\eta_D=0.87768\;=\;87.768\,\%
$$

$m_s$ · Steam flow · $1.8\,\mathrm{kg/s}$  
$h_w$ · Feed enthalpy · $340\,\mathrm{kJ/kg}$

#### 6. Loss-based efficiency

Subtract stack, blowdown and 100 kW of casing losses from the fuel budget.

$$
\eta_I=1-\frac{L_g+L_b+100}{5000}
$$

$$
\eta_I=1-\frac{535.7092+38.07+100}{5000}
$$

$$
\eta_I\approx 0.865244\;=\;86.5244\,\%
$$

$L_g$ · Stack sensible loss · $535.709176\,\mathrm{kW}$  
$L_b$ · Blowdown loss · $38.07\,\mathrm{kW}$

Hotter exhaust carries more sensible enthalpy away at fixed gas flow. The loss method deducts that heat from the fuel input.

**Find unallocated heat (kW).**

Stack temperature 220 °C · Dry flue oxygen 8.2 % · Blowdown per steam 8 % · Feed enthalpy 260 kJ/kg · Steam flow 1.65 kg/s

#### 1. Approx. air ratio

Estimate the actual to theoretical air ratio from the dry oxygen fraction.

$$
\lambda=\frac{0.21}{0.21-y}
$$

$$
\lambda=\frac{0.21}{0.21-0.082}
$$

$$
\lambda\approx 1.64062
$$

$y$ · Dry flue oxygen · $8.2\% = 0.082$

#### 2. Wet exhaust

Include 0.1 kg/s of fuel and the actual combustion air at 17.2 kg per kg fuel for stoichiometric operation.

$$
\dot{m}_g=0.1\,\left(1+17.2\,\lambda\right)
$$

$$
\dot{m}_g=0.1\times \left(1+17.2\times 1.640625\right)
$$

$$
\dot{m}_g\approx 2.92188\,\mathrm{kg/s}
$$

$\lambda$ · Approx. air ratio · $1.640625$

#### 3. Stack sensible loss

Use a mean gas heat capacity of 1.12 kJ/(kg K) above the 25 °C reference.

$$
L_g=\dot{m}_g\,1.12\,\left(T_g-25\right)
$$

$$
L_g=2.921875\times 1.12\times \left(220-25\right)
$$

$$
L_g\approx 638.138\,\mathrm{kW}
$$

$\dot{m}_g$ · Wet exhaust · $2.921875\,\mathrm{kg/s}$  
$T_g$ · Stack temperature · $220\,{}^\circ\mathrm{C}$

#### 4. Blowdown loss

The blowdown rate is a fraction of steam production. Account for the enthalpy already in the feed.

$$
L_b=m_s\,b\,\left(763-h_w\right)
$$

$$
L_b=1.65\times 0.08\times \left(763-260\right)
$$

$$
L_b=66.396\,\mathrm{kW}
$$

$m_s$ · Steam flow · $1.65\,\mathrm{kg/s}$  
$b$ · Blowdown per steam · $8\% = 0.08$  
$h_w$ · Feed enthalpy · $260\,\mathrm{kJ/kg}$

#### 5. Direct efficiency

Compare the net steam duty at 2,778 kJ/kg with the 5,000 kW fuel input.

$$
\eta_D=\frac{m_s\,\left(2778-h_w\right)}{5000}
$$

$$
\eta_D=\frac{1.65\times \left(2778-260\right)}{5000}
$$

$$
\eta_D=0.83094\;=\;83.094\,\%
$$

$m_s$ · Steam flow · $1.65\,\mathrm{kg/s}$  
$h_w$ · Feed enthalpy · $260\,\mathrm{kJ/kg}$

#### 6. Loss-based efficiency

Subtract stack, blowdown and 100 kW of casing losses from the fuel budget.

$$
\eta_I=1-\frac{L_g+L_b+100}{5000}
$$

$$
\eta_I=1-\frac{638.1375+66.396+100}{5000}
$$

$$
\eta_I\approx 0.839093\;=\;83.9093\,\%
$$

$L_g$ · Stack sensible loss · $638.1375\,\mathrm{kW}$  
$L_b$ · Blowdown loss · $66.396\,\mathrm{kW}$

#### 7. Unallocated heat

Convert the difference between efficiency fractions back to a heat rate.

$$
Q_r=\left(\eta_I-\eta_D\right)\,5000
$$

$$
Q_r=\left(0.8390933-0.83094\right)\times 5000
$$

$$
Q_r=40.7665\,\mathrm{kW}
$$

$\eta_I$ · Loss-based efficiency · $83.90933\% = 0.8390933$  
$\eta_D$ · Direct efficiency · $83.094\% = 0.83094$

More residual oxygen implies more gas heated per unit of fuel. Counting that extra stack loss leaves less of the original discrepancy unexplained.

### Study task

Rebuild direct and indirect efficiencies for six operating loads. Shift only the feedwater boundary across the economizer and compare the change in discrepancy with independently measured recovered heat.

A boiler loss budget with a reconciliation of the two estimates.

[US Department of Energy · Steam system resources](https://www.energy.gov/eere/ito/steam-systems) · [NIST Chemistry WebBook · Methane thermochemistry](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=1)

## ESF08 · Rankine cycles and turbine extraction

What does a kilogram of extraction steam cost in lost shaft work?

### A mill sells heat as well as power

A paper mill runs a steam turbine beside a drying line. The electrical dispatcher wants more shaft output on a summer afternoon. The paper machine requires the same drying rate and a fixed supply pressure. One proposed change reduces process extraction. Another lowers exhaust pressure by increasing cooling water flow. Both can increase turbine work in a calculation. Only the second preserves the heating contract at unchanged steam throughput, and it imposes a separate requirement on the cooling system.

Draw the process heater as a customer of the cycle. Its useful heat is the enthalpy lost by extracted steam between the branch connection and the returning condensate. A flow measured upstream of a steam separator can include liquid that never enters the user. A temperature measured downstream of a return valve describes a different state from the one at the heater outlet. Attach every property value to a location before comparing two production schedules.

![All live steam crosses the high-pressure stage. Only 7.5 kg/s enters the second stage. The heater condensate returns through a pressure letdown to the condenser.](ESF08_equipment.svg)

All live steam crosses the high-pressure stage. Only 7.5 kg/s enters the second stage. The heater condensate returns through a pressure letdown to the condenser.

### Track entropy through the extraction plane

In the laboratory the inlet is superheated water vapour at 6 MPa and 480 °C. A reversible adiabatic path to 600 kPa identifies the greatest shaft work available from the first expansion for the specified outlet pressure. Internal friction and mixing generate entropy. At that same pressure a real adiabatic stage therefore delivers steam with more enthalpy than its reversible counterpart. This warmer branch carries additional energy into both the heater and the next stage.

Use the actual extraction enthalpy, approximately 2,871.64 kJ/kg, to locate the branch entropy. An ideal flow divider sends the same specific state into both paths. The mass split changes the extensive entropy flow in each branch. It does not introduce a new specific entropy. Starting the ideal second expansion at the original live-steam entropy would implicitly undo entropy generation upstream and increase the apparent enthalpy drop assigned to the low-pressure stage.

![Power forgone at extraction. The branch to the heater leaves before the low-pressure stage. Only the remaining mass receives the final expansion.](ESF08_detail.svg)

Power forgone at extraction. The branch to the heater leaves before the low-pressure stage. Only the remaining mass receives the final expansion.

**How much shaft power is forgone per additional kilowatt of process heat?**

Keep the extraction state, pump work and specific expansion work fixed at their case A values. The comparison is on a shaft basis before generator losses.

#### 1. Find the diverted flow

The higher extraction fraction reduces low-pressure admission by the same mass rate.

$$
\Delta\dot m_e=\dot m(b_2-b_1)
$$

$$
\Delta\dot m_e=10(0.35-0.25)
$$

$$
\Delta\dot m_e=1\,\mathrm{kg/s}
$$



#### 2. Find the shaft power forgone

Use the actual stage outlet enthalpy from case A. This loss is positive when the second operating point produces less power.

$$
W_{\rm lost}=\Delta\dot m_e(h_e-h_2)
$$

$$
W_{\rm lost}=1(2871.640-2329.036)
$$

$$
W_{\rm lost}\approx542.60\,\mathrm{kW}
$$



#### 3. Compare equal increments

The heater returns liquid at 670.4 kJ/kg. The measured power drop is consistent with the diversion even if the stage remains healthy.

$$
\frac{W_{\rm lost}}{\Delta Q_p}=\frac{h_e-h_2}{h_e-h_r}
$$

$$
\frac{W_{\rm lost}}{\Delta Q_p}=\frac{542.604}{2871.640-670.4}
$$

$$
\frac{W_{\rm lost}}{\Delta Q_p}\approx0.2465
$$



### Follow the condensate after the customer

At the process exit the example assumes liquid near saturation with enthalpy 670.4 kJ/kg. Passage through a short insulated return valve approximately preserves that enthalpy. At condenser pressure the saturation temperature is much lower. Part of the returning liquid flashes into vapour. Its latent energy comes from cooling the returning stream itself. A flash vessel can separate the phases, but separation alone cannot eliminate the remaining energy that must leave before the fluid reaches the condenser liquid state.

At 11 kPa the saturated endpoints are about 199.65 and 2,587.19 kJ/kg. The return therefore flashes to a vapour fraction of (670.4 − 199.65)/(2,587.19 − 199.65) ≈ 0.197. At 2.5 kg/s extraction this represents nearly 0.49 kg/s of flash vapour. A plant routing that vapour to another user would have a different condenser duty. The model routes the entire return to the condenser and charges the pump for the full circulating mass.

![Case A. Expansion segments join calculated states. Liquid return and the small pump rise are omitted.](ESF08_study.svg)

Case A. Expansion segments join calculated states. Liquid return and the small pump rise are omitted.

### Separate a change in state from a change in flow

The exhaust moisture fraction describes the thermodynamic state at the end of the expansion. The mass rate of liquid arriving there also depends on the branch flow. At fixed inlet conditions, condenser pressure and assumed efficiencies, doubling extraction from 20% to 40% reduces the flow through the last stage from 80% to 60% of admission. The calculated moisture fraction stays constant while the predicted liquid mass rate falls by one quarter. These quantities answer different questions about the exhaust.

A plant measurement can depart from this prediction when blade incidence, leakage or exhaust velocity changes. Near very low exhaust flow the stages may consume work through ventilation losses. Extending a constant-efficiency relation to vanishing flow hides that mechanism. Use the teaching model to estimate the first-order penalty for extraction. Obtain an operating map and measured condenser conditions to judge the low-flow limit and the feasibility of maintaining the intermediate pressure.

### Test the cooling side before selecting a vacuum

The condenser exchanges heat with a finite water stream. Lowering its absolute pressure lowers the condensing temperature. The water can absorb roughly the same heat and yet approach the steam temperature too closely at the warm end. A small terminal difference requires more conductance. The coldest nominal pressure can thus be unattainable even if the cooling pump supplies its rated flow. In addition, noncondensable gases can raise the measured total pressure above the partial pressure of the steam.

During a trial, record absolute exhaust pressure, cooling inlet and outlet temperatures, water flow and net generator output at matched extraction duty. Compare the cooling-side heat rate against the closed cycle balance. A large discrepancy suggests an omitted return stream, drift in the water measurements or a changing inventory. If both heat accounts agree but terminal performance deteriorates, investigate effective heat-transfer area and gas accumulation. Include pump and fan electricity in the final decision about additional vacuum.

### Price one additional kilogram of bleed steam

Take an extraction state at 2,870 kJ/kg, a turbine exhaust at 2,350 kJ/kg and process condensate returning at 670 kJ/kg. Diverting another 1 kg/s to the process adds 2,200 kW of heating and forgoes 520 kW of low-pressure shaft work. Holding live flow and state points fixed, each additional unit of heat costs approximately 0.236 units of shaft work.

That local exchange rate changes if the extraction pressure moves. Higher pressure can supply a hotter process, but it also removes steam earlier in the expansion. Check the temperature required at the far end of the steam distribution system. At zero bleed the plant approaches the condensing cycle. At full bleed the simple balance leaves zero downstream flow and cannot describe cooling or ventilation requirements of the final stages.

### Compare the worked cases

The first turbine sees all 10 kg/s. Only 7.5 kg/s enters the second turbine. Check the exhaust vapour fraction against a project-specific moisture requirement.

The larger extraction duty diverts flow before the LP stage. Compare net work per kilogram to separate the larger inlet rate from the change in expansion.

**Case A**

Condenser pressure 11 kPa · Extraction fraction 25 % · LP turbine efficiency 85 % · Live steam 10 kg/s

#### 1. Saturated liquid

Locate the saturated liquid at the condenser pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(11\,\mathrm{kPa})
$$

$$
h_f\approx 199.653\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $11\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the corresponding saturated vapour enthalpy. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(11\,\mathrm{kPa})
$$

$$
h_g\approx 2587.19\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $11\,\mathrm{kPa}$

#### 3. Liquid entropy

Read the saturated liquid entropy on the same reference basis. Use the saturation table for water.

$$
s_f=s_f(P)
$$

$$
s_f=s_f(11\,\mathrm{kPa})
$$

$$
s_f\approx 0.673723\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $11\,\mathrm{kPa}$

#### 4. Vapour entropy

Read the saturated vapour entropy at the same pressure. Use the saturation table for water.

$$
s_g=s_g(P)
$$

$$
s_g=s_g(11\,\mathrm{kPa})
$$

$$
s_g\approx 8.1154\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $11\,\mathrm{kPa}$

#### 5. Turbine inlet enthalpy

The boiler delivers superheated steam at 6 MPa and 480 °C.

$$
h_1=h(P_1,T_1)
$$

$$
h_1=h(6\,\mathrm{MPa},480\,{}^\circ\mathrm{C})
$$

$$
h_1\approx 3375.38\,\mathrm{kJ/kg}
$$



#### 6. Extraction enthalpy

Expand to 0.6 MPa using the fixed high-pressure stage efficiency of 85%. The isentropic outlet enthalpy at the extraction pressure is 2782.745 kJ/kg.

$$
h_e=h_1-\eta_{HP}(h_1-h_{es})
$$

$$
h_e=3375.376-0.85(3375.376-2782.745)
$$

$$
h_e\approx 2871.64\,\mathrm{kJ/kg}
$$

$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$

#### 7. Ideal exhaust quality

In the ideal low-pressure expansion the exhaust entropy equals the extraction entropy.

$$
x_{2s}=\frac{s_e-s_f}{s_g-s_f}
$$

$$
x_{2s}=\frac{7.012312-0.673723}{8.115398-0.673723}
$$

$$
x_{2s}\approx 0.851769
$$

$s_e$ · Entropy at extraction · $7.01231248\,\mathrm{kJ/(kg\,K)}$  
$s_f$ · Liquid entropy · $0.673722988\,\mathrm{kJ/(kg\,K)}$  
$s_g$ · Vapour entropy · $8.11539761\,\mathrm{kJ/(kg\,K)}$

#### 8. Ideal exhaust

Interpolate between saturated enthalpies using the ideal quality.

$$
h_{2s}=h_f+x_{2s}\,\left(h_g-h_f\right)
$$

$$
h_{2s}=199.6531+0.8517692\times \left(2587.189-199.6531\right)
$$

$$
h_{2s}\approx 2233.28\,\mathrm{kJ/kg}
$$

$h_f$ · Saturated liquid · $199.653113\,\mathrm{kJ/kg}$  
$x_{2s}$ · Ideal exhaust quality · $0.851769234$  
$h_g$ · Saturated vapour · $2587.18871\,\mathrm{kJ/kg}$

#### 9. Actual exhaust

Apply the low-pressure efficiency to the available isentropic enthalpy drop.

$$
h_2=h_e-\eta_t\,\left(h_e-h_{2s}\right)
$$

$$
h_2=2871.64-0.85\times \left(2871.64-2233.282\right)
$$

$$
h_2\approx 2329.04\,\mathrm{kJ/kg}
$$

$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$\eta_t$ · LP turbine efficiency · $85\% = 0.85$  
$h_{2s}$ · Ideal exhaust · $2233.28248\,\mathrm{kJ/kg}$

#### 10. Exhaust dome coordinate

Check that the coordinate lies inside the dome before reporting a moisture fraction.

$$
x_2^*=\frac{h_2-h_f}{h_g-h_f}
$$

$$
x_2^*=\frac{2329.036-199.6531}{2587.189-199.6531}
$$

$$
x_2^*\approx 0.891875
$$

$h_2$ · Actual exhaust · $2329.03606\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $199.653113\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2587.18871\,\mathrm{kJ/kg}$

#### 11. Pump duty

Pump the entire return flow to 6,000 kPa. Use 0.001 m³/kg and 80% pump efficiency.

$$
W_p=\frac{m\,0.001\,\left(6000-P\right)}{0.8}
$$

$$
W_p=\frac{10\times 0.001\times \left(6000-11\right)}{0.8}
$$

$$
W_p=74.8625\,\mathrm{kW}
$$

$m$ · Live steam · $10\,\mathrm{kg/s}$  
$P$ · Condenser pressure · $11\,\mathrm{kPa}$

#### 12. Net shaft output

The high-pressure stage sees all the steam. Only the unextracted fraction does further work.

$$
W_n=m\,\left(h_1-h_e+\left(1-b\right)\,\left(h_e-h_2\right)\right)-W_p
$$

$$
W_n=10\times \left(3375.376-2871.64+\left(1-0.25\right)\times \left(2871.64-2329.036\right)\right)-74.8625
$$

$$
W_n\approx 9032.03\,\mathrm{kW}
$$

$m$ · Live steam · $10\,\mathrm{kg/s}$  
$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$b$ · Extraction fraction · $25\% = 0.25$  
$h_2$ · Actual exhaust · $2329.03606\,\mathrm{kJ/kg}$  
$W_p$ · Pump duty · $74.8625\,\mathrm{kW}$

#### 13. Process heat to saturated return

The heater returns liquid at 670.4 kJ/kg. Only the extracted mass supplies this duty.

$$
Q_p=m\,b\,\left(h_e-670.4\right)
$$

$$
Q_p=10\times 0.25\times \left(2871.64-670.4\right)
$$

$$
Q_p\approx 5503.1\,\mathrm{kW}
$$

$m$ · Live steam · $10\,\mathrm{kg/s}$  
$b$ · Extraction fraction · $25\% = 0.25$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$

#### 14. Boiler heat

Pump work has already raised the feedwater enthalpy before the boiler.

$$
Q_b=m\,\left(h_1-h_f\right)-W_p
$$

$$
Q_b=10\times \left(3375.376-199.6531\right)-74.8625
$$

$$
Q_b\approx 31682.4\,\mathrm{kW}
$$

$m$ · Live steam · $10\,\mathrm{kg/s}$  
$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $199.653113\,\mathrm{kJ/kg}$  
$W_p$ · Pump duty · $74.8625\,\mathrm{kW}$

**Case B**

Condenser pressure 17 kPa · Extraction fraction 42 % · LP turbine efficiency 79 % · Live steam 13 kg/s

#### 1. Saturated liquid

Locate the saturated liquid at the condenser pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(17\,\mathrm{kPa})
$$

$$
h_f\approx 236.896\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the corresponding saturated vapour enthalpy. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(17\,\mathrm{kPa})
$$

$$
h_g\approx 2602.88\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 3. Liquid entropy

Read the saturated liquid entropy on the same reference basis. Use the saturation table for water.

$$
s_f=s_f(P)
$$

$$
s_f=s_f(17\,\mathrm{kPa})
$$

$$
s_f\approx 0.788203\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 4. Vapour entropy

Read the saturated vapour entropy at the same pressure. Use the saturation table for water.

$$
s_g=s_g(P)
$$

$$
s_g=s_g(17\,\mathrm{kPa})
$$

$$
s_g\approx 7.96356\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 5. Turbine inlet enthalpy

The boiler delivers superheated steam at 6 MPa and 480 °C.

$$
h_1=h(P_1,T_1)
$$

$$
h_1=h(6\,\mathrm{MPa},480\,{}^\circ\mathrm{C})
$$

$$
h_1\approx 3375.38\,\mathrm{kJ/kg}
$$



#### 6. Extraction enthalpy

Expand to 0.6 MPa using the fixed high-pressure stage efficiency of 85%. The isentropic outlet enthalpy at the extraction pressure is 2782.745 kJ/kg.

$$
h_e=h_1-\eta_{HP}(h_1-h_{es})
$$

$$
h_e=3375.376-0.85(3375.376-2782.745)
$$

$$
h_e\approx 2871.64\,\mathrm{kJ/kg}
$$

$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$

#### 7. Ideal exhaust quality

In the ideal low-pressure expansion the exhaust entropy equals the extraction entropy.

$$
x_{2s}=\frac{s_e-s_f}{s_g-s_f}
$$

$$
x_{2s}=\frac{7.012312-0.7882031}{7.963562-0.7882031}
$$

$$
x_{2s}\approx 0.867428
$$

$s_e$ · Entropy at extraction · $7.01231248\,\mathrm{kJ/(kg\,K)}$  
$s_f$ · Liquid entropy · $0.788203072\,\mathrm{kJ/(kg\,K)}$  
$s_g$ · Vapour entropy · $7.96356168\,\mathrm{kJ/(kg\,K)}$

#### 8. Ideal exhaust

Interpolate between saturated enthalpies using the ideal quality.

$$
h_{2s}=h_f+x_{2s}\,\left(h_g-h_f\right)
$$

$$
h_{2s}=236.8956+0.8674283\times \left(2602.875-236.8956\right)
$$

$$
h_{2s}\approx 2289.21\,\mathrm{kJ/kg}
$$

$h_f$ · Saturated liquid · $236.895573\,\mathrm{kJ/kg}$  
$x_{2s}$ · Ideal exhaust quality · $0.86742834$  
$h_g$ · Saturated vapour · $2602.87532\,\mathrm{kJ/kg}$

#### 9. Actual exhaust

Apply the low-pressure efficiency to the available isentropic enthalpy drop.

$$
h_2=h_e-\eta_t\,\left(h_e-h_{2s}\right)
$$

$$
h_2=2871.64-0.79\times \left(2871.64-2289.213\right)
$$

$$
h_2\approx 2411.52\,\mathrm{kJ/kg}
$$

$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$\eta_t$ · LP turbine efficiency · $79\% = 0.79$  
$h_{2s}$ · Ideal exhaust · $2289.21345\,\mathrm{kJ/kg}$

#### 10. Exhaust dome coordinate

Check that the coordinate lies inside the dome before reporting a moisture fraction.

$$
x_2^*=\frac{h_2-h_f}{h_g-h_f}
$$

$$
x_2^*=\frac{2411.523-236.8956}{2602.875-236.8956}
$$

$$
x_2^*\approx 0.919123
$$

$h_2$ · Actual exhaust · $2411.52296\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $236.895573\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2602.87532\,\mathrm{kJ/kg}$

#### 11. Pump duty

Pump the entire return flow to 6,000 kPa. Use 0.001 m³/kg and 80% pump efficiency.

$$
W_p=\frac{m\,0.001\,\left(6000-P\right)}{0.8}
$$

$$
W_p=\frac{13\times 0.001\times \left(6000-17\right)}{0.8}
$$

$$
W_p\approx 97.2238\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 12. Net shaft output

The high-pressure stage sees all the steam. Only the unextracted fraction does further work.

$$
W_n=m\,\left(h_1-h_e+\left(1-b\right)\,\left(h_e-h_2\right)\right)-W_p
$$

$$
W_n=13\times \left(3375.376-2871.64+\left(1-0.42\right)\times \left(2871.64-2411.523\right)\right)-97.22375
$$

$$
W_n\approx 9920.63\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$b$ · Extraction fraction · $42\% = 0.42$  
$h_2$ · Actual exhaust · $2411.52296\,\mathrm{kJ/kg}$  
$W_p$ · Pump duty · $97.22375\,\mathrm{kW}$

#### 13. Process heat to saturated return

The heater returns liquid at 670.4 kJ/kg. Only the extracted mass supplies this duty.

$$
Q_p=m\,b\,\left(h_e-670.4\right)
$$

$$
Q_p=13\times 0.42\times \left(2871.64-670.4\right)
$$

$$
Q_p\approx 12018.8\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$b$ · Extraction fraction · $42\% = 0.42$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$

#### 14. Boiler heat

Pump work has already raised the feedwater enthalpy before the boiler.

$$
Q_b=m\,\left(h_1-h_f\right)-W_p
$$

$$
Q_b=13\times \left(3375.376-236.8956\right)-97.22375
$$

$$
Q_b\approx 40703\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $236.895573\,\mathrm{kJ/kg}$  
$W_p$ · Pump duty · $97.22375\,\mathrm{kW}$

### How much power survives the extraction?

Move vertically at fixed condenser pressure to isolate extraction. Then move horizontally to change the low-pressure enthalpy drop. The cost in foregone shaft work per kilogram of process steam depends on both state points. This surface holds the live flow at 10 kg/s.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF08_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Condenser pressure (kPa) · 11 → 11

Extraction fraction (%) · 25 → 50

Net shaft output (kW) · 9032.03 → 7675.52

[Map data](ESF08_map.csv)

### Predict the outcome

Does increasing bleed change exhaust quality in this model?

The remaining steam follows the same prescribed expansion. Its mass changes while the idealized outlet state stays fixed. Actual blade efficiency may drift with flow.

### Core equations

Steam enters at 6 MPa and 480 °C. The first expansion to 600 kPa has an isentropic efficiency of 85%. Some steam then leaves to supply process heat. Only the remaining mass crosses the low-pressure blades. Reducing the pressure in the condenser increases the available expansion but can increase exhaust moisture and condenser duty.

$$W_t=m[(h_1-h_e)+(1-b)(h_e-h_2)],\quad Q_p=mb(h_e-h_r)$$

- $W_t$ — Turbine shaft power (kW)
- $m$ — Live steam rate (kg/s)
- $h_1,h_e,h_2$ — Inlet, extraction and exhaust enthalpy (kJ/kg)
- $b$ — Mass fraction extracted (–)
- $Q_p$ — Process heat (kW)
- $h_r$ — Process condensate enthalpy (kJ/kg)

Use a water-property model to locate the ideal first-stage outlet at inlet entropy. Apply efficiency to the enthalpy drop and recover the actual extraction entropy from pressure and enthalpy. Repeat the construction for the second stage using this new entropy. Extending the initial isentrope through both turbines would erase first-stage irreversibility.

Here extracted condensate leaves the process at 670.4 kJ/kg, then throttles and cools to the condenser liquid state. All feedwater returns through one pump with specific volume 0.001 m³/kg and efficiency 80%. The calculator interpolates water saturation endpoints at 2 kPa intervals. Report a dome coordinate above one as superheat. A moisture screen needs vendor limits and a separate off-design study.

### Derivation

**Close the extraction branch independently**

Denote the heater return enthalpy by hᵣ and the saturated condenser liquid enthalpy by hf. With extraction fraction b and inlet flow m, the heater supplies mb(hₑ − hᵣ). The return valve leaves hᵣ unchanged. Subsequent condensation and cooling require mb(hᵣ − hf). Their sum equals mb(hₑ − hf), showing where the extracted enthalpy ultimately goes.

**Combine both condenser inlets**

The exhaust branch contributes m(1 − b)(h₂ − hf). Add the return term and divide by m. The condenser duty per kilogram admitted is (1 − b)h₂ + bhᵣ − hf. Its derivative with respect to b at prescribed states is hᵣ − h₂. Increasing extraction reduces this duty because more flow returns as relatively cool condensate.

**Recover the cycle identity**

The feed pump adds specific work wₚ to the condenser liquid, so boiler input per kilogram is h₁ − hf − wₚ. Subtract process heat and condenser duty, both per kilogram admitted. The remaining expression is h₁ − hₑ + (1 − b)(hₑ − h₂) − wₚ. This is net shaft work. The return enthalpy cancels only when both heat transfers have been included. If the return is diverted around the condenser, replace its contribution with the enthalpy and pumping work of the alternative route.

Compute ideal exhaust quality from extraction entropy minus saturated liquid entropy divided by the saturation entropy gap. Interpolate enthalpy between the liquid and vapour endpoints.

Multiply the ideal second-stage drop by LP efficiency to obtain the actual drop. Multiply that drop by the mass left after extraction. The full inlet rate applies to the first stage.

Subtract pump work m v ΔP/η using kPa. For a specified process duty solve b = Qp/[m(he − hr)] first. Each added unit of process heat costs (he − h₂)/(he − hr) units of gross shaft power at fixed states.

### What work is sacrificed to extract process steam?

A turbine admits 10 kg/s and extracts 30% of that flow after its first stage. Suppose the measured specific work is 300 kJ/kg in the high-pressure stage and 500 kJ/kg in the remaining low-pressure expansion. The first stage makes 10 × 300 = 3,000 kW and the second makes 7 × 500 = 3,500 kW. Total gross shaft output is 6,500 kW. Applying the initial mass flow to both stages would give 8,000 kW, a 1,500 kW overestimate. If extracted steam supplies 2,100 kJ/kg of useful process heat above its return state, the heating service is 6,300 kW. The simple opportunity cost is 1,500 ÷ 6,300 = 0.238 kW of shaft work per kW of heat. A final comparison also needs the changed pumping duties, generator losses and the fuel required for separate heat production.

**Challenge the lower pressure with a summer cooling-water limit**

Keep admission at 10 kg/s, extraction at 25% and low-pressure efficiency at 85%. Compare 5 and 7 kPa absolute. The simulator gives 9,639.65 and 9,386.05 kW net shaft power respectively. At 5 kPa the apparent gain is approximately 254 kW. The process receives the same 5,503.10 kW in both cases.

**Calculate the warm-end temperature**

For 5 kPa, the condenser rejects 32,301.34 − 9,639.65 − 5,503.10 = 17,158.59 kW. With 500 kg/s of water entering at 22 °C and heat capacity 4.18 kJ/(kg K), the outlet reaches 30.21 °C. The 7 kPa case rejects about 17,156 kW and gives essentially the same water outlet.

**Screen the two operating points**

Water saturation temperatures from CoolProp are approximately 32.87 and 39.00 °C. The terminal margins are 2.66 and 8.79 K. A project requirement of 5 K excludes 5 kPa under these conditions. Carry 7 kPa into a conductance and auxiliary-power check. The electrical gain at the lower pressure cannot be claimed from turbine calculations alone. This screening criterion comes from the hypothetical project. A measured temperature difference by itself gives no assurance that the installed condenser has enough surface.

### A steam contract limits generation

A mill increases process extraction and sees less turbine output even though boiler flow is unchanged. The first stage still sees the whole flow. The last stages receive only the remainder. Align extraction mass, pressure, condenser pressure, feed-pump power and generator output to one period. Compare process demand at the contracted pressure and return condition, then locate the exhaust state using properties at the measured condenser pressure. Check how the extraction condensate returns to the cycle. Gross shaft work alone cannot establish either net electrical delivery or useful process heat.

### Check your reasoning

**A 10 kg/s turbine expands from 3,300 to 2,900 kJ/kg before extracting 30%. The rest reaches 2,400 kJ/kg. How much does a full-flow estimate overstate shaft power?**

- First stage = 10 × (3,300 − 2,900) = 4000 kW.
- Exhaust flow = 10 × 0.70 = 7 kg/s. Second stage = 7 × 500 = 3500 kW.
- Actual power = 7,500 kW. Full-flow estimate = 10 × 900 = 9000 kW, a difference of 1500 kW.

Only the unextracted flow earns the second enthalpy drop. Value the extracted heat separately.

**A liquid pump raises pressure by 8 MPa at 0.001 m³/kg and 80% isentropic efficiency. For 20 kg/s and 12 MW of turbine shaft power, what is net shaft output?**

- Ideal work = 0.001 × 8,000 kPa = 8 kJ/kg.
- Actual input = 8 ÷ 0.80 = 10 kJ/kg. Pump demand = 20 × 10 = 200 kW.
- Net output = 12,000 − 200 = 11800 kW.

Pump inefficiency raises shaft demand. Generator losses and other auxiliaries still separate this result from net electrical export.

**The exhaust has h = 2,250 kJ/kg at a pressure where hf = 190 and hg = 2,590 kJ/kg. A teaching specification requires at least 90% quality. Is the case feasible?**

- Latent enthalpy = 2,590 − 190 = 2400 kJ/kg.
- Quality = (2,250 − 190) ÷ 2,400 = 85.83%.
- Threshold enthalpy = 190 + 0.90 × 2,400 = 2350 kJ/kg, a 100 kJ/kg shortfall.

Reject this case against the stated exercise constraint. The threshold is specific to this example.

**Find net shaft output (kW).**

Condenser pressure 21 kPa · Extraction fraction 25 % · LP turbine efficiency 85 % · Live steam 10 kg/s

#### 1. Saturated liquid

Locate the saturated liquid at the condenser pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(21\,\mathrm{kPa})
$$

$$
h_f\approx 255.854\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $21\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the corresponding saturated vapour enthalpy. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(21\,\mathrm{kPa})
$$

$$
h_g\approx 2610.78\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $21\,\mathrm{kPa}$

#### 3. Liquid entropy

Read the saturated liquid entropy on the same reference basis. Use the saturation table for water.

$$
s_f=s_f(P)
$$

$$
s_f=s_f(21\,\mathrm{kPa})
$$

$$
s_f\approx 0.845295\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $21\,\mathrm{kPa}$

#### 4. Vapour entropy

Read the saturated vapour entropy at the same pressure. Use the saturation table for water.

$$
s_g=s_g(P)
$$

$$
s_g=s_g(21\,\mathrm{kPa})
$$

$$
s_g\approx 7.89034\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $21\,\mathrm{kPa}$

#### 5. Turbine inlet enthalpy

The boiler delivers superheated steam at 6 MPa and 480 °C.

$$
h_1=h(P_1,T_1)
$$

$$
h_1=h(6\,\mathrm{MPa},480\,{}^\circ\mathrm{C})
$$

$$
h_1\approx 3375.38\,\mathrm{kJ/kg}
$$



#### 6. Extraction enthalpy

Expand to 0.6 MPa using the fixed high-pressure stage efficiency of 85%. The isentropic outlet enthalpy at the extraction pressure is 2782.745 kJ/kg.

$$
h_e=h_1-\eta_{HP}(h_1-h_{es})
$$

$$
h_e=3375.376-0.85(3375.376-2782.745)
$$

$$
h_e\approx 2871.64\,\mathrm{kJ/kg}
$$

$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$

#### 7. Ideal exhaust quality

In the ideal low-pressure expansion the exhaust entropy equals the extraction entropy.

$$
x_{2s}=\frac{s_e-s_f}{s_g-s_f}
$$

$$
x_{2s}=\frac{7.012312-0.8452951}{7.890343-0.8452951}
$$

$$
x_{2s}\approx 0.875369
$$

$s_e$ · Entropy at extraction · $7.01231248\,\mathrm{kJ/(kg\,K)}$  
$s_f$ · Liquid entropy · $0.845295147\,\mathrm{kJ/(kg\,K)}$  
$s_g$ · Vapour entropy · $7.89034295\,\mathrm{kJ/(kg\,K)}$

#### 8. Ideal exhaust

Interpolate between saturated enthalpies using the ideal quality.

$$
h_{2s}=h_f+x_{2s}\,\left(h_g-h_f\right)
$$

$$
h_{2s}=255.854+0.8753691\times \left(2610.777-255.854\right)
$$

$$
h_{2s}\approx 2317.28\,\mathrm{kJ/kg}
$$

$h_f$ · Saturated liquid · $255.854016\,\mathrm{kJ/kg}$  
$x_{2s}$ · Ideal exhaust quality · $0.875369126$  
$h_g$ · Saturated vapour · $2610.77716\,\mathrm{kJ/kg}$

#### 9. Actual exhaust

Apply the low-pressure efficiency to the available isentropic enthalpy drop.

$$
h_2=h_e-\eta_t\,\left(h_e-h_{2s}\right)
$$

$$
h_2=2871.64-0.85\times \left(2871.64-2317.281\right)
$$

$$
h_2\approx 2400.43\,\mathrm{kJ/kg}
$$

$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$\eta_t$ · LP turbine efficiency · $85\% = 0.85$  
$h_{2s}$ · Ideal exhaust · $2317.28103\,\mathrm{kJ/kg}$

#### 10. Exhaust dome coordinate

Check that the coordinate lies inside the dome before reporting a moisture fraction.

$$
x_2^*=\frac{h_2-h_f}{h_g-h_f}
$$

$$
x_2^*=\frac{2400.435-255.854}{2610.777-255.854}
$$

$$
x_2^*\approx 0.91068
$$

$h_2$ · Actual exhaust · $2400.43483\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $255.854016\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2610.77716\,\mathrm{kJ/kg}$

#### 11. Pump duty

Pump the entire return flow to 6,000 kPa. Use 0.001 m³/kg and 80% pump efficiency.

$$
W_p=\frac{m\,0.001\,\left(6000-P\right)}{0.8}
$$

$$
W_p=\frac{10\times 0.001\times \left(6000-21\right)}{0.8}
$$

$$
W_p=74.7375\,\mathrm{kW}
$$

$m$ · Live steam · $10\,\mathrm{kg/s}$  
$P$ · Condenser pressure · $21\,\mathrm{kPa}$

#### 12. Net shaft output

The high-pressure stage sees all the steam. Only the unextracted fraction does further work.

$$
W_n=m\,\left(h_1-h_e+\left(1-b\right)\,\left(h_e-h_2\right)\right)-W_p
$$

$$
W_n=10\times \left(3375.376-2871.64+\left(1-0.25\right)\times \left(2871.64-2400.435\right)\right)-74.7375
$$

$$
W_n\approx 8496.66\,\mathrm{kW}
$$

$m$ · Live steam · $10\,\mathrm{kg/s}$  
$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$b$ · Extraction fraction · $25\% = 0.25$  
$h_2$ · Actual exhaust · $2400.43483\,\mathrm{kJ/kg}$  
$W_p$ · Pump duty · $74.7375\,\mathrm{kW}$

Raising back pressure shortens the low-pressure expansion. The modest reduction in pump work offsets only part of the turbine loss.

**Find process heat to saturated return (kW).**

Condenser pressure 17 kPa · Extraction fraction 48 % · LP turbine efficiency 79 % · Live steam 13 kg/s

#### 1. Saturated liquid

Locate the saturated liquid at the condenser pressure. Use the saturation table for water.

$$
h_f=h_f(P)
$$

$$
h_f=h_f(17\,\mathrm{kPa})
$$

$$
h_f\approx 236.896\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 2. Saturated vapour

Use the corresponding saturated vapour enthalpy. Use the saturation table for water.

$$
h_g=h_g(P)
$$

$$
h_g=h_g(17\,\mathrm{kPa})
$$

$$
h_g\approx 2602.88\,\mathrm{kJ/kg}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 3. Liquid entropy

Read the saturated liquid entropy on the same reference basis. Use the saturation table for water.

$$
s_f=s_f(P)
$$

$$
s_f=s_f(17\,\mathrm{kPa})
$$

$$
s_f\approx 0.788203\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 4. Vapour entropy

Read the saturated vapour entropy at the same pressure. Use the saturation table for water.

$$
s_g=s_g(P)
$$

$$
s_g=s_g(17\,\mathrm{kPa})
$$

$$
s_g\approx 7.96356\,\mathrm{kJ/(kg\,K)}
$$

$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 5. Turbine inlet enthalpy

The boiler delivers superheated steam at 6 MPa and 480 °C.

$$
h_1=h(P_1,T_1)
$$

$$
h_1=h(6\,\mathrm{MPa},480\,{}^\circ\mathrm{C})
$$

$$
h_1\approx 3375.38\,\mathrm{kJ/kg}
$$



#### 6. Extraction enthalpy

Expand to 0.6 MPa using the fixed high-pressure stage efficiency of 85%. The isentropic outlet enthalpy at the extraction pressure is 2782.745 kJ/kg.

$$
h_e=h_1-\eta_{HP}(h_1-h_{es})
$$

$$
h_e=3375.376-0.85(3375.376-2782.745)
$$

$$
h_e\approx 2871.64\,\mathrm{kJ/kg}
$$

$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$

#### 7. Ideal exhaust quality

In the ideal low-pressure expansion the exhaust entropy equals the extraction entropy.

$$
x_{2s}=\frac{s_e-s_f}{s_g-s_f}
$$

$$
x_{2s}=\frac{7.012312-0.7882031}{7.963562-0.7882031}
$$

$$
x_{2s}\approx 0.867428
$$

$s_e$ · Entropy at extraction · $7.01231248\,\mathrm{kJ/(kg\,K)}$  
$s_f$ · Liquid entropy · $0.788203072\,\mathrm{kJ/(kg\,K)}$  
$s_g$ · Vapour entropy · $7.96356168\,\mathrm{kJ/(kg\,K)}$

#### 8. Ideal exhaust

Interpolate between saturated enthalpies using the ideal quality.

$$
h_{2s}=h_f+x_{2s}\,\left(h_g-h_f\right)
$$

$$
h_{2s}=236.8956+0.8674283\times \left(2602.875-236.8956\right)
$$

$$
h_{2s}\approx 2289.21\,\mathrm{kJ/kg}
$$

$h_f$ · Saturated liquid · $236.895573\,\mathrm{kJ/kg}$  
$x_{2s}$ · Ideal exhaust quality · $0.86742834$  
$h_g$ · Saturated vapour · $2602.87532\,\mathrm{kJ/kg}$

#### 9. Actual exhaust

Apply the low-pressure efficiency to the available isentropic enthalpy drop.

$$
h_2=h_e-\eta_t\,\left(h_e-h_{2s}\right)
$$

$$
h_2=2871.64-0.79\times \left(2871.64-2289.213\right)
$$

$$
h_2\approx 2411.52\,\mathrm{kJ/kg}
$$

$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$\eta_t$ · LP turbine efficiency · $79\% = 0.79$  
$h_{2s}$ · Ideal exhaust · $2289.21345\,\mathrm{kJ/kg}$

#### 10. Exhaust dome coordinate

Check that the coordinate lies inside the dome before reporting a moisture fraction.

$$
x_2^*=\frac{h_2-h_f}{h_g-h_f}
$$

$$
x_2^*=\frac{2411.523-236.8956}{2602.875-236.8956}
$$

$$
x_2^*\approx 0.919123
$$

$h_2$ · Actual exhaust · $2411.52296\,\mathrm{kJ/kg}$  
$h_f$ · Saturated liquid · $236.895573\,\mathrm{kJ/kg}$  
$h_g$ · Saturated vapour · $2602.87532\,\mathrm{kJ/kg}$

#### 11. Pump duty

Pump the entire return flow to 6,000 kPa. Use 0.001 m³/kg and 80% pump efficiency.

$$
W_p=\frac{m\,0.001\,\left(6000-P\right)}{0.8}
$$

$$
W_p=\frac{13\times 0.001\times \left(6000-17\right)}{0.8}
$$

$$
W_p\approx 97.2238\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$P$ · Condenser pressure · $17\,\mathrm{kPa}$

#### 12. Net shaft output

The high-pressure stage sees all the steam. Only the unextracted fraction does further work.

$$
W_n=m\,\left(h_1-h_e+\left(1-b\right)\,\left(h_e-h_2\right)\right)-W_p
$$

$$
W_n=13\times \left(3375.376-2871.64+\left(1-0.48\right)\times \left(2871.64-2411.523\right)\right)-97.22375
$$

$$
W_n\approx 9561.74\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$h_1$ · Turbine inlet enthalpy · $3375.37593\,\mathrm{kJ/kg}$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$  
$b$ · Extraction fraction · $48\% = 0.48$  
$h_2$ · Actual exhaust · $2411.52296\,\mathrm{kJ/kg}$  
$W_p$ · Pump duty · $97.22375\,\mathrm{kW}$

#### 13. Process heat to saturated return

The heater returns liquid at 670.4 kJ/kg. Only the extracted mass supplies this duty.

$$
Q_p=m\,b\,\left(h_e-670.4\right)
$$

$$
Q_p=13\times 0.48\times \left(2871.64-670.4\right)
$$

$$
Q_p\approx 13735.7\,\mathrm{kW}
$$

$m$ · Live steam · $13\,\mathrm{kg/s}$  
$b$ · Extraction fraction · $48\% = 0.48$  
$h_e$ · Extraction enthalpy · $2871.63969\,\mathrm{kJ/kg}$

Every kilogram extracted surrenders its enthalpy down to the return state. The remaining steam alone can perform low-pressure expansion work.

### Study task

Fit separate stage efficiencies on low-extraction days. Predict generator output on high-extraction days and test the residual against exhaust flow before assuming constant efficiencies across the map.

Net shaft output at the specified process heat demand.

[NIST Chemistry WebBook · Thermophysical properties](https://webbook.nist.gov/chemistry/fluid/) · [CoolProp · Fluid states and saturation calls](https://coolprop.org/coolprop/HighLevelAPI.html)

## ESF09 · Brayton cycles and part-load operation

Why do peak efficiency and peak shaft work occur at different pressure ratios?

### A small drop in gross power can erase a large share of export

A gas turbine at a packaging plant drives its own air compressor and a generator on a common shaft. During a warm afternoon electrical export falls despite a nearly constant firing temperature. Before attributing the loss to the generator, compare the mechanical work on each side of the coupling. At the reference pressure ratio of twelve, expansion delivers about 629 kJ/kg while compression consumes 371 kJ/kg. Only about 258 kJ/kg reaches the shaft load before mechanical and electrical losses.

This subtraction amplifies small component changes. A 3% increase in compressor work at fixed gross output costs about 11 kJ/kg, or more than 4% of the original net work. At the same time, warmer air has lower density at a given inlet pressure. A machine with limited intake volume can admit less mass per second. The first mechanism changes work per kilogram. The second changes the number of kilograms processed. Diagnose them separately by matching ambient conditions and measuring or estimating mass flow.

![The turbine first pays the compressor load. Compare the remaining work with the heat added in the combustor. A pressure-ratio change affects both sides of the shaft balance.](ESF09_equipment.svg)

The turbine first pays the compressor load. Compare the remaining work with the heat added in the combustor. A pressure-ratio change affects both sides of the shaft balance.

### Relate the pressure ratio to an area on a temperature plot

For a calorically perfect gas the reversible compression path has constant entropy. Integrating the temperature contribution to entropy gives a logarithm of the absolute temperature ratio. The pressure contribution gives a logarithm of the pressure ratio with the opposite sign. Equating these terms produces the fractional exponent in the model. On a temperature–entropy diagram the ideal compression and expansion paths are vertical. The actual adiabatic paths end farther to the right because entropy is generated inside each machine.

The heat added at constant high pressure can be represented by the area under a reversible heating path between the same two states. Likewise a low-pressure cooling path closes the idealized cycle. For actual irreversible adiabatic compression, the area under a line connecting the inlet and outlet can be misleading. There is no incoming heat simply because entropy increased. Use enthalpy changes in the component balances. In the physical open machine, discharge to ambient and intake of fresh air replace the model’s heat-rejection step.

![Temperature correction at the compressor. The inlet thermometer sets the ideal discharge reference. The measured temperature rise must be compared at the same pressure ratio.](ESF09_detail.svg)

Temperature correction at the compressor. The inlet thermometer sets the ideal discharge reference. The measured temperature rise must be compared at the same pressure ratio.

**What efficiency would an analyst infer by reusing yesterday’s 300 K inlet reading?**

Use absolute stagnation temperatures and the same pressure ratio and corrected flow for the comparison. Use a constant heat capacity of 1.005 kJ/(kg K). The 320 K case changes the inlet while retaining the model efficiency.

#### 1. Construct the ideal discharge

For a constant heat capacity ratio the exponent is 2/7. Apply the pressure ratio to the current absolute inlet temperature.

$$
T_{2s}=T_1r_p^{2/7}
$$

$$
T_{2s}=320(12)^{2/7}
$$

$$
T_{2s}\approx650.86\,\mathrm{K}
$$



#### 2. Check the current efficiency

Use the ideal and measured rises above the same inlet temperature. The specific work rises because both temperature rises grow.

$$
\eta_c=\frac{T_{2s}-T_1}{T_2-T_1}
$$

$$
\eta_c=\frac{650.86-320}{713.88-320}
$$

$$
\eta_c\approx84.00\%
$$



#### 3. Test the stale sensor value

Reusing the old inlet for the ideal state and the measured rise creates a false efficiency penalty of about nine percentage points.

$$
\widehat\eta_c=\frac{T_{\rm old}(r_p^{2/7}-1)}{T_2-T_{\rm old}}
$$

$$
\widehat\eta_c=\frac{300(12^{2/7}-1)}{713.88-300}
$$

$$
\widehat\eta_c\approx74.94\%
$$



### Find the boundary of self-sustaining operation

At a pressure ratio near unity, both ideal temperature changes approach zero. Even with a large firing temperature the turbine then offers almost no useful shaft work because the gas has little pressure through which to expand. Raising the ratio initially helps. At large ratios the turbine exhaust can approach a temperature floor while the compression temperature rise continues to grow. Eventually the compressor absorbs all the turbine output. The heat input may still be positive at this second zero of net work.

A useful calculation factors the specific work into a term measuring the departure from unity and a term measuring the remaining margin between expansion and compression. That factorization reveals whether any useful range exists for the selected efficiencies and temperature ratio. An apparent negative generating efficiency beyond the crossing is a diagnostic. Such a state would require imported shaft work under the assumed conditions. Clipping it to zero would obscure the location of the crossing and flatten an important part of the comparison.

![The peak moves right as turbine inlet temperature rises at fixed component efficiencies.](ESF09_study.svg)

The peak moves right as turbine inlet temperature rises at fixed component efficiencies.

### Choose the objective before reading the peak

For a plant with a firm export commitment, the available mass flow and net work per kilogram determine whether the commitment can be met. For a plant purchasing limited fuel, electrical work per unit of fuel energy can dominate the decision. A third plant may use turbine exhaust in a dryer. Hot exhaust then has a value governed by its available temperature and the hours when the dryer operates. The same efficiency curve can lead to three different equipment choices.

Examine the reference model at pressure ratios of eight and sixteen. Net work falls from roughly 263 to 244 kJ/kg while thermal efficiency rises from 32.35% to 36.29%. The exhaust cools from 848 to 726 K. A thermal user requiring a high inlet temperature may lose a feasible heating service as the generator becomes more fuel efficient. Rebuild the process heating balance before assigning a financial value to that gain.

### Design a credible part-load comparison

A pressure ratio slider represents a family of thermodynamic states. In an installed unit the compressor and turbine must pass compatible flows at the same shaft speed or at speeds related through the coupling. Changing fuel input moves the operating point along a restricted path. Inlet guide vanes, bleed air and exhaust backpressure can all move that path. A proposed ratio and firing temperature may therefore identify a mathematical optimum outside the available machine map.

For a field comparison, group measurements by inlet temperature and absolute pressure, then compare corrected flow, speed and pressure ratio against the supplier map. Check whether exhaust temperature and fuel flow move together as expected. A higher exhaust temperature can reflect a lower expansion ratio or a reduction in turbine efficiency. Distinguish these with simultaneous pressure and shaft-power records. Repeat the energy balance with auxiliaries and generator conversion included before comparing calculated shaft output with the revenue meter.

### Examine the two ends of the pressure-ratio curve

At a pressure ratio of unity the idealized compressor and turbine do no work. Heating the air still requires fuel, so the cycle produces no useful output. As the ratio increases, turbine work grows but approaches a ceiling fixed by inlet temperature. Compressor work continues to grow. The stationary point of their difference identifies a work maximum only if the combustor still adds heat there.

For a plant delivering a fixed shaft duty, a decrease from 300 to 200 kJ/kg net work increases the air requirement for 6 MW from 20 to 30 kg/s. If the existing inlet cannot pass that flow, an apparently attractive efficiency point may be infeasible. A real part-load study also requires corrected speed and flow maps, component matching and pressure losses.

### Compare the worked cases

The analytical peak-work ratio lies below the selected pressure ratio. Reduce compression ratio slightly and check that net work rises.

At the higher ratio more shaft work returns to compression. The increased efficiency does not prove maximum specific output. Compare both optima on the same temperature basis.

**Case A**

Pressure ratio 12 – · Turbine inlet 1400 K · Compressor inlet 300 K · Compressor efficiency 84 % · Turbine efficiency 88 %

#### 1. Isentropic temperature ratio

For a heat capacity ratio of 1.4 the isentropic temperature exponent is 2/7.

$$
z={r_p}^{\frac{2}{7}}
$$

$$
z={12}^{\frac{2}{7}}
$$

$$
z\approx 2.03394
$$

$r_p$ · Pressure ratio · $12$

#### 2. Compressor outlet

Compressor losses increase the ideal temperature rise.

$$
T_2=T_1\,\left(1+\frac{z-1}{\eta_c}\right)
$$

$$
T_2=300\times \left(1+\frac{2.033937-1}{0.84}\right)
$$

$$
T_2\approx 669.263\,\mathrm{K}
$$

$T_1$ · Compressor inlet · $300\,\mathrm{K}$  
$z$ · Isentropic temperature ratio · $2.03393701$  
$\eta_c$ · Compressor efficiency · $84\% = 0.84$

#### 3. Exhaust temperature

Turbine losses reduce the temperature drop available for shaft work.

$$
T_4=T_3\,\left(1-\eta_t\,\left(1-\frac{1}{z}\right)\right)
$$

$$
T_4=1400\times \left(1-0.88\times \left(1-\frac{1}{2.033937}\right)\right)
$$

$$
T_4\approx 773.722\,\mathrm{K}
$$

$T_3$ · Turbine inlet · $1400\,\mathrm{K}$  
$\eta_t$ · Turbine efficiency · $88\% = 0.88$  
$z$ · Isentropic temperature ratio · $2.03393701$

#### 4. Compression

Use the assumed heat capacity of 1.005 kJ/(kg K) for the compression work.

$$
w_c=1.005\,\left(T_2-T_1\right)
$$

$$
w_c=1.005\times \left(669.2632-300\right)
$$

$$
w_c\approx 371.11\,\mathrm{kJ/kg}
$$

$T_2$ · Compressor outlet · $669.263218\,\mathrm{K}$  
$T_1$ · Compressor inlet · $300\,\mathrm{K}$

#### 5. Turbine work

The gross turbine output includes work sent back to the compressor.

$$
w_t=1.005\,\left(T_3-T_4\right)
$$

$$
w_t=1.005\times \left(1400-773.7218\right)
$$

$$
w_t\approx 629.41\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1400\,\mathrm{K}$  
$T_4$ · Exhaust temperature · $773.721807\,\mathrm{K}$

#### 6. Net work

Only the balance after compression is available to the external load.

$$
w=w_t-w_c
$$

$$
w=629.4096-371.1095
$$

$$
w\approx 258.3\,\mathrm{kJ/kg}
$$

$w_t$ · Turbine work · $629.409584\,\mathrm{kJ/kg}$  
$w_c$ · Compression · $371.109534\,\mathrm{kJ/kg}$

#### 7. Heat input

Heat addition starts at the actual compressor outlet temperature.

$$
q_{\mathrm{in}}=1.005\,\left(T_3-T_2\right)
$$

$$
q_{\mathrm{in}}=1.005\times \left(1400-669.2632\right)
$$

$$
q_{\mathrm{in}}\approx 734.39\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1400\,\mathrm{K}$  
$T_2$ · Compressor outlet · $669.263218\,\mathrm{K}$

#### 8. Thermal efficiency

Check for positive net output before describing the cycle as generating.

$$
\eta=\frac{w}{q_{\mathrm{in}}}
$$

$$
\eta=\frac{258.3001}{734.3905}
$$

$$
\eta\approx 0.35172\;=\;35.172\,\%
$$

$w$ · Net work · $258.300051\,\mathrm{kJ/kg}$  
$q_{\mathrm{in}}$ · Heat input · $734.390466\,\mathrm{kJ/kg}$

#### 9. Peak work pressure ratio

Set the pressure-ratio derivative of net work to zero while holding component efficiencies fixed.

$$
r_{p,*}={\left(\frac{T_3\,\eta_c\,\eta_t}{T_1}\right)}^{\frac{7}{4}}
$$

$$
r_{p,*}={\left(\frac{1400\times 0.84\times 0.88}{300}\right)}^{\frac{7}{4}}
$$

$$
r_{p,*}\approx 8.73163
$$

$T_3$ · Turbine inlet · $1400\,\mathrm{K}$  
$\eta_c$ · Compressor efficiency · $84\% = 0.84$  
$\eta_t$ · Turbine efficiency · $88\% = 0.88$  
$T_1$ · Compressor inlet · $300\,\mathrm{K}$

**Case B**

Pressure ratio 24 – · Turbine inlet 1480 K · Compressor inlet 310 K · Compressor efficiency 87 % · Turbine efficiency 92 %

#### 1. Isentropic temperature ratio

For a heat capacity ratio of 1.4 the isentropic temperature exponent is 2/7.

$$
z={r_p}^{\frac{2}{7}}
$$

$$
z={24}^{\frac{2}{7}}
$$

$$
z\approx 2.4794
$$

$r_p$ · Pressure ratio · $24$

#### 2. Compressor outlet

Compressor losses increase the ideal temperature rise.

$$
T_2=T_1\,\left(1+\frac{z-1}{\eta_c}\right)
$$

$$
T_2=310\times \left(1+\frac{2.479397-1}{0.87}\right)
$$

$$
T_2\approx 837.141\,\mathrm{K}
$$

$T_1$ · Compressor inlet · $310\,\mathrm{K}$  
$z$ · Isentropic temperature ratio · $2.47939699$  
$\eta_c$ · Compressor efficiency · $87\% = 0.87$

#### 3. Exhaust temperature

Turbine losses reduce the temperature drop available for shaft work.

$$
T_4=T_3\,\left(1-\eta_t\,\left(1-\frac{1}{z}\right)\right)
$$

$$
T_4=1480\times \left(1-0.92\times \left(1-\frac{1}{2.479397}\right)\right)
$$

$$
T_4\approx 667.566\,\mathrm{K}
$$

$T_3$ · Turbine inlet · $1480\,\mathrm{K}$  
$\eta_t$ · Turbine efficiency · $92\% = 0.92$  
$z$ · Isentropic temperature ratio · $2.47939699$

#### 4. Compression

Use the assumed heat capacity of 1.005 kJ/(kg K) for the compression work.

$$
w_c=1.005\,\left(T_2-T_1\right)
$$

$$
w_c=1.005\times \left(837.1415-310\right)
$$

$$
w_c\approx 529.777\,\mathrm{kJ/kg}
$$

$T_2$ · Compressor outlet · $837.141455\,\mathrm{K}$  
$T_1$ · Compressor inlet · $310\,\mathrm{K}$

#### 5. Turbine work

The gross turbine output includes work sent back to the compressor.

$$
w_t=1.005\,\left(T_3-T_4\right)
$$

$$
w_t=1.005\times \left(1480-667.5658\right)
$$

$$
w_t\approx 816.496\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1480\,\mathrm{K}$  
$T_4$ · Exhaust temperature · $667.565788\,\mathrm{K}$

#### 6. Net work

Only the balance after compression is available to the external load.

$$
w=w_t-w_c
$$

$$
w=816.4964-529.7772
$$

$$
w\approx 286.719\,\mathrm{kJ/kg}
$$

$w_t$ · Turbine work · $816.496383\,\mathrm{kJ/kg}$  
$w_c$ · Compression · $529.777162\,\mathrm{kJ/kg}$

#### 7. Heat input

Heat addition starts at the actual compressor outlet temperature.

$$
q_{\mathrm{in}}=1.005\,\left(T_3-T_2\right)
$$

$$
q_{\mathrm{in}}=1.005\times \left(1480-837.1415\right)
$$

$$
q_{\mathrm{in}}\approx 646.073\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1480\,\mathrm{K}$  
$T_2$ · Compressor outlet · $837.141455\,\mathrm{K}$

#### 8. Thermal efficiency

Check for positive net output before describing the cycle as generating.

$$
\eta=\frac{w}{q_{\mathrm{in}}}
$$

$$
\eta=\frac{286.7192}{646.0728}
$$

$$
\eta\approx 0.443788\;=\;44.3788\,\%
$$

$w$ · Net work · $286.719221\,\mathrm{kJ/kg}$  
$q_{\mathrm{in}}$ · Heat input · $646.072838\,\mathrm{kJ/kg}$

#### 9. Peak work pressure ratio

Set the pressure-ratio derivative of net work to zero while holding component efficiencies fixed.

$$
r_{p,*}={\left(\frac{T_3\,\eta_c\,\eta_t}{T_1}\right)}^{\frac{7}{4}}
$$

$$
r_{p,*}={\left(\frac{1480\times 0.87\times 0.92}{310}\right)}^{\frac{7}{4}}
$$

$$
r_{p,*}\approx 10.4439
$$

$T_3$ · Turbine inlet · $1480\,\mathrm{K}$  
$\eta_c$ · Compressor efficiency · $87\% = 0.87$  
$\eta_t$ · Turbine efficiency · $92\% = 0.92$  
$T_1$ · Compressor inlet · $310\,\mathrm{K}$

### Where is the maximum specific work?

For a fixed firing temperature move across the pressure-ratio axis. After the crest, extra compression consumes more work than the turbine gains. Compare the peak with the analytical optimum and then switch the live chart to thermal efficiency.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF09_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Pressure ratio · 12 → 24

Turbine inlet (K) · 1400 → 1400

Net work (kJ/kg) · 258.3 → 207.783

[Map data](ESF09_map.csv)

### Predict the outcome

Will hotter compressor inlet air improve the work optimum?

Warmer air raises compression work. The optimum pressure ratio falls because the marginal compression cost increases.

### Core equations

A gas turbine spends some of its gross output compressing its own working fluid. Increasing pressure ratio raises the available turbine expansion and increases compressor demand. The first effect saturates as the exhaust cools. The second keeps growing. Their difference has an interior maximum when the marginal turbine gain exactly pays for the marginal compression cost.

$$z=r_p^{(\gamma-1)/\gamma},\qquad w=c_p[\eta_tT_3(1-1/z)-T_1(z-1)/\eta_c]$$

- $z$ — Ideal compression temperature ratio (–)
- $r_p$ — Pressure ratio (–)
- $\gamma$ — Heat capacity ratio (–)
- $w$ — Specific net work (kJ/kg)
- $c_p$ — Heat capacity (kJ/(kg K))
- $\eta_t,\eta_c$ — Turbine and compressor efficiencies (fraction)
- $T_3,T_1$ — Turbine and compressor inlet temperatures (K)

Model air with constant heat capacity 1.005 kJ/(kg K) and heat capacity ratio 1.4. Use absolute stagnation temperatures, equal compressor and turbine pressure ratios and no combustor pressure loss. The compressor efficiency divides the ideal temperature rise. Turbine efficiency multiplies the ideal drop. Reversing either convention can create a machine that exceeds its reversible performance.

Efficiency divides net work by the heat needed to restore the turbine inlet temperature. The denominator also falls as compressor discharge warms, so maximizing net work and maximizing efficiency are different problems. A negative work balance represents a driven device. At part load, lowering firing temperature while holding efficiencies fixed is only a screening exercise. Real evaluations require corrected-flow maps and a surge margin.

### Derivation

**Expose the two work limits**

Set A = ηtT₃ and B = T₁/ηc, using efficiencies as fractions and temperatures in kelvin. With z the ideal compression temperature ratio, divide net work by heat capacity and factor A(1 − 1/z) − B(z − 1) into (z − 1)(A/z − B). The roots are z = 1 and z = A/B. Positive work at z above unity requires A greater than B.

**Find the best possible shaft output algebraically**

The same expression expands to A + B − A/z − Bz. The product of the two subtracted positive terms is AB. Their sum reaches its minimum of 2√(AB) when they are equal. Thus z = √(A/B) and maximum specific work is heat capacity times (√A − √B)². This result also checks the stationary point obtained by differentiation.

**Account for a warm intake**

With T₃ = 1,400 K, ηt = 0.88 and ηc = 0.84, A is 1,232 K. Warming the intake from 300 to 315 K raises B from 357.14 to 375 K. The ratio A/B falls. The upper work boundary and the pressure ratio for peak output both shift down, even before changes in flow or component efficiency are considered. For the stated change the optimum pressure ratio moves from approximately 8.73 to 8.02 using z raised to the power 3.5.

Integrate the ideal gas entropy equation at zero entropy change to obtain the temperature ratio z. Apply each machine efficiency to its own ideal enthalpy change.

Differentiate w/cp with respect to z. The marginal work is ηtT₃/z² − T₁/ηc. Set this to zero and take the positive square root. The negative second derivative confirms a maximum.

Raise z to 3.5 to return to pressure ratio. Scan thermal efficiency separately using the actual compressor discharge. Check the net work sign before reporting a generating efficiency.

### Why do maximum work and maximum efficiency occur at different settings?

Use an ideal simple Brayton model with constant heat capacity 1 kJ/(kg·K), inlet temperature 300 K and turbine inlet temperature 1,200 K. Write the isentropic compressor temperature ratio as r. At r = 2, compressor work is 300 kJ/kg and turbine work is 600 kJ/kg. Net work is 300 kJ/kg from 600 kJ/kg of heating, giving 50% efficiency. At r = 3, compression costs 600 kJ/kg and expansion produces 800 kJ/kg. Net work drops to 200 kJ/kg even though efficiency rises to 200/300 = 66.7%. The compressor outlet is now closer to the firing temperature, so heat input has fallen faster than net output. A machine with a fixed air-flow limit can therefore lose output when tuned for a higher efficiency. Include real compressor and turbine maps before extrapolating this optimum to part load.

**Can a recuperator reverse the efficiency ranking?**

Place an idealized recuperator between compressor discharge and the heat-addition section. Assume equal heat-capacity rates on both sides, 70% effectiveness and negligible pressure losses. Keep firing temperature at 1,400 K, intake at 300 K and efficiencies at their reference values. Compare ratios eight and sixteen at fixed air mass flow.

**Recover the available temperature difference**

At ratio eight the turbine exhaust is 848.12 K and compressed air is 589.80 K. The transferred heat is 0.70 × 1.005 × (848.12 − 589.80) = 181.73 kJ/kg. External heat input falls from 814.25 to 632.52 kJ/kg. Shaft work remains 263.39 kJ/kg, so efficiency rises to 41.64%.

**Check the direction of heat transfer**

At sixteen the exhaust leaves at 725.93 K while the compressed air already reaches 731.49 K. A bypass avoids reverse heat transfer. Efficiency remains 36.29%. The lower ratio now wins on both work and thermal efficiency under the stated assumptions. A practical comparison must charge for pressure losses and the value of exhaust heat diverted from other users. In particular, the predicted gain shrinks if hot exhaust would otherwise displace purchased fuel in the dryer during those same operating hours.

### The inlet temperature moved

A turbine trial reports a higher pressure ratio but lower net generation on a warm afternoon. The compressor handles warmer inlet air and may also ingest less mass at the same volumetric rate. Normalize compressor inlet pressure and temperature, record filter loss and compare corrected flow at matched firing conditions. Reconstruct compressor and turbine work separately using the same mass basis, including bleed or fuel addition if relevant. Estimate generator and auxiliary effects only after the shaft balance closes. A pressure ratio chosen for peak thermal efficiency may miss the maximum specific output.

### Check your reasoning

**Take ideal-gas compression with γ = 1.4, pressure ratio 8, T₁ = 300 K and compressor efficiency 0.80. Is the actual rise smaller than the ideal rise?**

- Ideal temperature ratio = 8 raised to (0.4/1.4) = 1.8114.
- Ideal rise = 300 × (8^(2/7) − 1) = 243.4 K.
- Actual rise = ideal rise ÷ 0.80 = 304.3 K, giving 604.3 K at discharge.

An inefficient compressor requires extra work for the same pressure rise.

**At 25 kg/s, turbine and compressor specific works are 560 and 350 kJ/kg. The generator is 96% efficient and auxiliaries draw 240 kW. Is electric export above 5 MW?**

- Net shaft work = 560 − 350 = 210 kJ/kg.
- Shaft output = 25 × 210 = 5250 kW. Gross electricity = 5,250 × 0.96 = 5040 kW.
- Net electricity = 5,040 − 240 = 4800 kW.

The unit misses 5 MW by 200 kW despite exceeding the target at the generator terminals.

**Two operating points provide 300 kJ/kg net from 900 kJ/kg heat input, and 280 kJ/kg from 780 kJ/kg. Which point meets a 2.9 MW shaft target at a 10 kg/s flow limit?**

- Efficiencies are 300 ÷ 900 = 33.33% and 280 ÷ 780 = 35.90%.
- At the flow limit, the first point gives 10 × 300 = 3000 kW. The second gives 2800 kW.
- The second point needs 2,900 ÷ 280 = 10.36 kg/s for the target.

The more efficient point violates the flow constraint. Select the first for the specified duty.

**Find net work (kJ/kg).**

Pressure ratio 26 – · Turbine inlet 1400 K · Compressor inlet 300 K · Compressor efficiency 84 % · Turbine efficiency 88 %

#### 1. Isentropic temperature ratio

For a heat capacity ratio of 1.4 the isentropic temperature exponent is 2/7.

$$
z={r_p}^{\frac{2}{7}}
$$

$$
z={26}^{\frac{2}{7}}
$$

$$
z\approx 2.53675
$$

$r_p$ · Pressure ratio · $26$

#### 2. Compressor outlet

Compressor losses increase the ideal temperature rise.

$$
T_2=T_1\,\left(1+\frac{z-1}{\eta_c}\right)
$$

$$
T_2=300\times \left(1+\frac{2.536753-1}{0.84}\right)
$$

$$
T_2\approx 848.84\,\mathrm{K}
$$

$T_1$ · Compressor inlet · $300\,\mathrm{K}$  
$z$ · Isentropic temperature ratio · $2.53675251$  
$\eta_c$ · Compressor efficiency · $84\% = 0.84$

#### 3. Exhaust temperature

Turbine losses reduce the temperature drop available for shaft work.

$$
T_4=T_3\,\left(1-\eta_t\,\left(1-\frac{1}{z}\right)\right)
$$

$$
T_4=1400\times \left(1-0.88\times \left(1-\frac{1}{2.536753}\right)\right)
$$

$$
T_4\approx 653.66\,\mathrm{K}
$$

$T_3$ · Turbine inlet · $1400\,\mathrm{K}$  
$\eta_t$ · Turbine efficiency · $88\% = 0.88$  
$z$ · Isentropic temperature ratio · $2.53675251$

#### 4. Compression

Use the assumed heat capacity of 1.005 kJ/(kg K) for the compression work.

$$
w_c=1.005\,\left(T_2-T_1\right)
$$

$$
w_c=1.005\times \left(848.8402-300\right)
$$

$$
w_c\approx 551.584\,\mathrm{kJ/kg}
$$

$T_2$ · Compressor outlet · $848.840184\,\mathrm{K}$  
$T_1$ · Compressor inlet · $300\,\mathrm{K}$

#### 5. Turbine work

The gross turbine output includes work sent back to the compressor.

$$
w_t=1.005\,\left(T_3-T_4\right)
$$

$$
w_t=1.005\times \left(1400-653.6603\right)
$$

$$
w_t\approx 750.071\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1400\,\mathrm{K}$  
$T_4$ · Exhaust temperature · $653.660305\,\mathrm{K}$

#### 6. Net work

Only the balance after compression is available to the external load.

$$
w=w_t-w_c
$$

$$
w=750.0714-551.5844
$$

$$
w\approx 198.487\,\mathrm{kJ/kg}
$$

$w_t$ · Turbine work · $750.071393\,\mathrm{kJ/kg}$  
$w_c$ · Compression · $551.584384\,\mathrm{kJ/kg}$

At high pressure ratios the compressor penalty can grow faster than the turbine gain. Compare the tested ratio with the maximum-work ratio.

**Find thermal efficiency (%).**

Pressure ratio 24 – · Turbine inlet 1510 K · Compressor inlet 310 K · Compressor efficiency 87 % · Turbine efficiency 92 %

#### 1. Isentropic temperature ratio

For a heat capacity ratio of 1.4 the isentropic temperature exponent is 2/7.

$$
z={r_p}^{\frac{2}{7}}
$$

$$
z={24}^{\frac{2}{7}}
$$

$$
z\approx 2.4794
$$

$r_p$ · Pressure ratio · $24$

#### 2. Compressor outlet

Compressor losses increase the ideal temperature rise.

$$
T_2=T_1\,\left(1+\frac{z-1}{\eta_c}\right)
$$

$$
T_2=310\times \left(1+\frac{2.479397-1}{0.87}\right)
$$

$$
T_2\approx 837.141\,\mathrm{K}
$$

$T_1$ · Compressor inlet · $310\,\mathrm{K}$  
$z$ · Isentropic temperature ratio · $2.47939699$  
$\eta_c$ · Compressor efficiency · $87\% = 0.87$

#### 3. Exhaust temperature

Turbine losses reduce the temperature drop available for shaft work.

$$
T_4=T_3\,\left(1-\eta_t\,\left(1-\frac{1}{z}\right)\right)
$$

$$
T_4=1510\times \left(1-0.92\times \left(1-\frac{1}{2.479397}\right)\right)
$$

$$
T_4\approx 681.098\,\mathrm{K}
$$

$T_3$ · Turbine inlet · $1510\,\mathrm{K}$  
$\eta_t$ · Turbine efficiency · $92\% = 0.92$  
$z$ · Isentropic temperature ratio · $2.47939699$

#### 4. Compression

Use the assumed heat capacity of 1.005 kJ/(kg K) for the compression work.

$$
w_c=1.005\,\left(T_2-T_1\right)
$$

$$
w_c=1.005\times \left(837.1415-310\right)
$$

$$
w_c\approx 529.777\,\mathrm{kJ/kg}
$$

$T_2$ · Compressor outlet · $837.141455\,\mathrm{K}$  
$T_1$ · Compressor inlet · $310\,\mathrm{K}$

#### 5. Turbine work

The gross turbine output includes work sent back to the compressor.

$$
w_t=1.005\,\left(T_3-T_4\right)
$$

$$
w_t=1.005\times \left(1510-681.0975\right)
$$

$$
w_t\approx 833.047\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1510\,\mathrm{K}$  
$T_4$ · Exhaust temperature · $681.097527\,\mathrm{K}$

#### 6. Net work

Only the balance after compression is available to the external load.

$$
w=w_t-w_c
$$

$$
w=833.047-529.7772
$$

$$
w\approx 303.27\,\mathrm{kJ/kg}
$$

$w_t$ · Turbine work · $833.046985\,\mathrm{kJ/kg}$  
$w_c$ · Compression · $529.777162\,\mathrm{kJ/kg}$

#### 7. Heat input

Heat addition starts at the actual compressor outlet temperature.

$$
q_{\mathrm{in}}=1.005\,\left(T_3-T_2\right)
$$

$$
q_{\mathrm{in}}=1.005\times \left(1510-837.1415\right)
$$

$$
q_{\mathrm{in}}\approx 676.223\,\mathrm{kJ/kg}
$$

$T_3$ · Turbine inlet · $1510\,\mathrm{K}$  
$T_2$ · Compressor outlet · $837.141455\,\mathrm{K}$

#### 8. Thermal efficiency

Check for positive net output before describing the cycle as generating.

$$
\eta=\frac{w}{q_{\mathrm{in}}}
$$

$$
\eta=\frac{303.2698}{676.2228}
$$

$$
\eta\approx 0.448476\;=\;44.8476\,\%
$$

$w$ · Net work · $303.269823\,\mathrm{kJ/kg}$  
$q_{\mathrm{in}}$ · Heat input · $676.222838\,\mathrm{kJ/kg}$

The compressor duty stays fixed in this sweep. A higher firing temperature increases turbine work and heat addition, so compare their changes in the efficiency ratio.

### Study task

Compute net work and efficiency across a pressure-ratio sweep for constant and temperature-dependent heat capacities. Compare both optimum locations and quantify the cost of using the simpler optimum.

A map of feasible operating points with stated component assumptions.

[NASA Glenn · Brayton cycle](https://www.grc.nasa.gov/www/k-12/airplane/brayton.html) · [MIT OpenCourseWare · Thermodynamics and Climate Change](https://ocw.mit.edu/courses/res-2-008-thermodynamics-and-climate-change-summer-2020/mitres-2-008su22_book.pdf)

## ESF10 · Combined cycles and heat recovery

Which temperature constraint sets steam production?

### Follow the exhaust through three different heat exchangers

A plant with a gas turbine wants to retire part of its auxiliary steam production. The exhaust flow and temperature look promising, and the stack still feels hot when the recovery train reaches its current steam limit. An engineer proposes more surface at the cold end. Another argues for changing the steam pressure. To distinguish the proposals, first determine where the next kilogram of water would have to receive its energy and what gas temperature remains there.

The gas flows through a superheater, an evaporator and an economizer in that order. Water travelling in the opposite thermal direction first warms as a liquid, then changes phase near constant temperature, then warms again as vapour. Each section passes the same steady net steam production rate in this screening model. A real circulating drum can send much more water through the evaporator tubes than the exported steam rate. Use the net vaporization duty in the overall balance and the internal circulation rate in a separate hydraulic assessment.

![Gas flows left to right while water travels right to left. The evaporator exit meets the required 20 K approach before the stack reaches its 145 °C minimum.](ESF10_equipment.svg)

Gas flows left to right while water travels right to left. The evaporator exit meets the required 20 K approach before the stack reaches its 145 °C minimum.

### Draw both temperatures against transferred duty

Start the horizontal coordinate at the hottest gas location and increase it by each kilowatt transferred. With constant gas heat-capacity rate Cg, the gas temperature falls along a straight line of slope −1/Cg. The steam curve, traced backwards from its outlet, falls toward saturation and then runs horizontally through boiling. The liquid curve resumes a downward slope in the economizer. A vertical gap between the curves is the local temperature difference available to drive transfer.

On each straight interval the difference of the two temperatures is also a straight line. Its smallest value occurs at an endpoint unless it stays constant across the interval. This simple geometric fact allows a small number of terminal checks to certify the approach constraint in the simplified model. If gas properties vary strongly, several gas streams mix or the process pressure changes with position, additional interior checks may be needed. More detailed property tables are particularly useful around phase boundaries.

![An internal temperature limit. Measure gas temperature between the evaporator and economizer. A downstream stack sensor checks only the total duty.](ESF10_detail.svg)

An internal temperature limit. Measure gas temperature between the evaporator and economizer. A downstream stack sensor checks only the total duty.

**Why must a 5.2 kg/s proposal be rejected even though the stack stays above its floor?**

Use case A with gas capacity rate 36 kW/K. Superheating and evaporation require 2,300 kJ/kg combined. Feed heating consumes another 420 kJ/kg. Evaluate the trial as a heat balance before testing feasibility.

#### 1. Check the stack floor

The total heat demand gives a predicted stack temperature above 145 °C. This test does not locate the pinch.

$$
T_s=T_i-\frac{\dot m(q_u+q_e)}{C_g}
$$

$$
T_s=540-\frac{5.2(2300+420)}{36}
$$

$$
T_s\approx147.11\,{}^\circ\mathrm C
$$



#### 2. Inspect the boiling end

Subtract only the two upper duties before comparing gas and boiling water. The calculated separation is well below 20 K.

$$
\Delta T_b=T_i-\frac{\dot m q_u}{C_g}-T_b
$$

$$
\Delta T_b=540-\frac{5.2(2300)}{36}-200
$$

$$
\Delta T_b\approx7.78\,\mathrm K
$$



#### 3. Solve for the limiting rate

The stack budget permits 5.228 kg/s. The tighter internal budget sets the maximum. The chart uses the unrounded limit for both temperatures. A practical setpoint needs margin.

$$
\dot m_{\max}=\frac{C_g(T_i-T_b-\Delta T_{\min})}{q_u}
$$

$$
\dot m_{\max}=\frac{36(540-200-20)}{2300}
$$

$$
\dot m_{\max}\approx5.009\,\mathrm{kg/s}
$$



### Understand why the hottest section controls a cold stack

Each kilogram of steam needs 350 kJ of superheat and 1,950 kJ of evaporation in the teaching model. Even before the gas meets the incoming liquid, it must surrender 2,300 kJ per kilogram of production. At the end of evaporation its temperature must remain above 200 °C by the specified approach. A plant may have ample remaining gas energy relative to ambient but insufficient energy available at the temperature needed to finish boiling the extra water.

For a fixed exhaust condition, warming the incoming water reduces economizer duty. If the evaporation limit is already active, that reduction does not increase allowable steam flow. Instead the exhaust leaves the economizer warmer. The upstream source that preheated the water may have consumed useful energy elsewhere. An integrated comparison has to ask where the displaced low-temperature duty goes. It may serve a separate water circuit, but it cannot be counted again as steam production.

![Read water from right to left. The tightest approach occurs at the cold end of evaporation.](ESF10_study.svg)

Read water from right to left. The tightest approach occurs at the cold end of evaporation.

### Identify a switch in the controlling section

The cold-end gas temperature must satisfy two independent requirements. One is the specified stack floor. The other is the feedwater inlet temperature plus the minimum approach. Whichever is larger defines the effective lower bound. A rise in feedwater temperature can reduce the duty per kilogram and simultaneously make the lower bound more restrictive. The two changes act in opposite directions on the calculated maximum rate. Using only the reduced water duty can lead to the wrong sensitivity.

Plot both allowable rates against feedwater temperature with the upstream conditions fixed. The lower curve defines the attainable envelope. At a crossing, a small change can move the bottleneck from one section to another. A local derivative taken on the first branch then fails to describe the second. Report the margin to the inactive constraint as well as the chosen flow. A small positive margin compared with thermometer uncertainty warrants a range of estimates for available production.

### Connect the thermal bound to an installed exchanger

A positive terminal difference establishes the direction of transfer. The amount transmitted through a real bank also depends on area, wall resistance, gas-side films and deposits. As a terminal gap shrinks, progressively more conductance is needed to maintain each extra kilowatt. A retrofit that narrows a design approach without adding effective surface can therefore increase a calculated upper bound while leaving the plant rate unchanged. Gas pressure loss through extra surface can also reduce upstream turbine output.

Collect gas temperatures on both sides of every bank and compare the resulting section duties with measured steam and water states. A decline in inferred conductance at matched flows supports a heat-transfer explanation. A simultaneous reduction in gas mass flow suggests a different cause. Only after establishing attainable steam production should the designer apply the model’s 520 kJ/kg net power allowance. A pressure change requires revisiting both water-side enthalpies and the power produced per kilogram.

### Challenge a design that closes only at the stack

Imagine a gas stream entering at 450 °C with a heat capacity rate of 20 kW/K. Cooling it to 150 °C releases 6 MW. If evaporation occurs at 250 °C and the local approach must be at least 20 K, only the heat above 270 °C is available to the evaporator and superheater. That portion is 3.6 MW.

A proposed duty of 4 MW in those upper sections fails by 400 kW even if total demand is below 6 MW. More economizer surface cannot move low-temperature heat to the boiling plateau. Reducing steam pressure can enlarge the available upper interval, but then the downstream process may lose temperature margin. Draw the hot and cold profiles on the same cumulative-duty axis before accepting either change.

### Compare the worked cases

The evaporation constraint binds first. Steam production stops increasing even though the stack remains above its minimum temperature.

The two limits are close. A small change in feedwater temperature or the stack floor can transfer control to the cold end.

**Case A**

Exhaust inlet 540 °C · Gas capacity rate 36 kW/K · Minimum approach 20 K · Feedwater 100 °C · Stack floor 145 °C

#### 1. Economizer rise

Raise the feed to the 200 °C boiling plateau using 4.2 kJ/(kg K).

$$
q_e=4.2\,\left(200-T_f\right)
$$

$$
q_e=4.2\times \left(200-100\right)
$$

$$
q_e=420\,\mathrm{kJ/kg}
$$

$T_f$ · Feedwater · $100\,{}^\circ\mathrm{C}$

#### 2. Upper-section limit

Reserve the approach at the boiling plateau. The two upper sections need 2,300 kJ/kg.

$$
m_U=\frac{C_g\,\left(T_g-200-D\right)}{2300}
$$

$$
m_U=\frac{36\times \left(540-200-20\right)}{2300}
$$

$$
m_U\approx 5.0087\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $540\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $20\,\mathrm{K}$

#### 3. Cold-end limit

Respect the higher of the stack floor and the cold-end approach limit.

$$
m_L=\frac{C_g\,\left(T_g-\max\left(T_{\min},\,T_f+D\right)\right)}{2300+q_e}
$$

$$
m_L=\frac{36\times \left(540-\max\left(145,\,100+20\right)\right)}{2300+420}
$$

$$
m_L\approx 5.22794\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $540\,{}^\circ\mathrm{C}$  
$T_{\min}$ · Stack floor · $145\,{}^\circ\mathrm{C}$  
$T_f$ · Feedwater · $100\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $20\,\mathrm{K}$  
$q_e$ · Economizer rise · $420\,\mathrm{kJ/kg}$

#### 4. Maximum steam

Both heat budgets must be feasible at the same steam flow.

$$
m_s=\min\left(m_U,\,m_L\right)
$$

$$
m_s=\min\left(5.008696,\,5.227941\right)
$$

$$
m_s\approx 5.0087\,\mathrm{kg/s}
$$

$m_U$ · Upper-section limit · $5.00869565\,\mathrm{kg/s}$  
$m_L$ · Cold-end limit · $5.22794118\,\mathrm{kg/s}$

#### 5. Gas after superheater

Superheating consumes 350 kJ for each kilogram of steam.

$$
T_1=T_g-\frac{350\,m_s}{C_g}
$$

$$
T_1=540-\frac{350\times 5.008696}{36}
$$

$$
T_1\approx 491.304\,{}^\circ\mathrm{C}
$$

$T_g$ · Exhaust inlet · $540\,{}^\circ\mathrm{C}$  
$m_s$ · Maximum steam · $5.00869565\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$

#### 6. Gas after evaporator

Subtract the cumulative superheater and evaporator duties.

$$
T_2=T_g-\frac{2300\,m_s}{C_g}
$$

$$
T_2=540-\frac{2300\times 5.008696}{36}
$$

$$
T_2=220\,{}^\circ\mathrm{C}
$$

$T_g$ · Exhaust inlet · $540\,{}^\circ\mathrm{C}$  
$m_s$ · Maximum steam · $5.00869565\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$

#### 7. Stack exit

The economizer removes the final sensible heat.

$$
T_s=T_2-\frac{q_e\,m_s}{C_g}
$$

$$
T_s=220-\frac{420\times 5.008696}{36}
$$

$$
T_s\approx 161.565\,{}^\circ\mathrm{C}
$$

$T_2$ · Gas after evaporator · $220\,{}^\circ\mathrm{C}$  
$q_e$ · Economizer rise · $420\,\mathrm{kJ/kg}$  
$m_s$ · Maximum steam · $5.00869565\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$

#### 8. Incremental net power

Use the assumed incremental net work of 520 kJ/kg of steam.

$$
W_n=m_s\,520
$$

$$
W_n=5.008696\times 520
$$

$$
W_n\approx 2604.52\,\mathrm{kW}
$$

$m_s$ · Maximum steam · $5.00869565\,\mathrm{kg/s}$

#### 9. Recovered heat

Check the total recovery independently on the exhaust side.

$$
Q_R=C_g\,\left(T_g-T_s\right)
$$

$$
Q_R=36\times \left(540-161.5652\right)
$$

$$
Q_R\approx 13623.7\,\mathrm{kW}
$$

$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $540\,{}^\circ\mathrm{C}$  
$T_s$ · Stack exit · $161.565217\,{}^\circ\mathrm{C}$

**Case B**

Exhaust inlet 470 °C · Gas capacity rate 40 kW/K · Minimum approach 35 K · Feedwater 65 °C · Stack floor 175 °C

#### 1. Economizer rise

Raise the feed to the 200 °C boiling plateau using 4.2 kJ/(kg K).

$$
q_e=4.2\,\left(200-T_f\right)
$$

$$
q_e=4.2\times \left(200-65\right)
$$

$$
q_e=567\,\mathrm{kJ/kg}
$$

$T_f$ · Feedwater · $65\,{}^\circ\mathrm{C}$

#### 2. Upper-section limit

Reserve the approach at the boiling plateau. The two upper sections need 2,300 kJ/kg.

$$
m_U=\frac{C_g\,\left(T_g-200-D\right)}{2300}
$$

$$
m_U=\frac{40\times \left(470-200-35\right)}{2300}
$$

$$
m_U\approx 4.08696\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $40\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $35\,\mathrm{K}$

#### 3. Cold-end limit

Respect the higher of the stack floor and the cold-end approach limit.

$$
m_L=\frac{C_g\,\left(T_g-\max\left(T_{\min},\,T_f+D\right)\right)}{2300+q_e}
$$

$$
m_L=\frac{40\times \left(470-\max\left(175,\,65+35\right)\right)}{2300+567}
$$

$$
m_L\approx 4.1158\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $40\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$T_{\min}$ · Stack floor · $175\,{}^\circ\mathrm{C}$  
$T_f$ · Feedwater · $65\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $35\,\mathrm{K}$  
$q_e$ · Economizer rise · $567\,\mathrm{kJ/kg}$

#### 4. Maximum steam

Both heat budgets must be feasible at the same steam flow.

$$
m_s=\min\left(m_U,\,m_L\right)
$$

$$
m_s=\min\left(4.086957,\,4.1158\right)
$$

$$
m_s\approx 4.08696\,\mathrm{kg/s}
$$

$m_U$ · Upper-section limit · $4.08695652\,\mathrm{kg/s}$  
$m_L$ · Cold-end limit · $4.11580049\,\mathrm{kg/s}$

#### 5. Gas after superheater

Superheating consumes 350 kJ for each kilogram of steam.

$$
T_1=T_g-\frac{350\,m_s}{C_g}
$$

$$
T_1=470-\frac{350\times 4.086957}{40}
$$

$$
T_1\approx 434.239\,{}^\circ\mathrm{C}
$$

$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$m_s$ · Maximum steam · $4.08695652\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $40\,\mathrm{kW/K}$

#### 6. Gas after evaporator

Subtract the cumulative superheater and evaporator duties.

$$
T_2=T_g-\frac{2300\,m_s}{C_g}
$$

$$
T_2=470-\frac{2300\times 4.086957}{40}
$$

$$
T_2=235\,{}^\circ\mathrm{C}
$$

$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$m_s$ · Maximum steam · $4.08695652\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $40\,\mathrm{kW/K}$

#### 7. Stack exit

The economizer removes the final sensible heat.

$$
T_s=T_2-\frac{q_e\,m_s}{C_g}
$$

$$
T_s=235-\frac{567\times 4.086957}{40}
$$

$$
T_s\approx 177.067\,{}^\circ\mathrm{C}
$$

$T_2$ · Gas after evaporator · $235\,{}^\circ\mathrm{C}$  
$q_e$ · Economizer rise · $567\,\mathrm{kJ/kg}$  
$m_s$ · Maximum steam · $4.08695652\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $40\,\mathrm{kW/K}$

#### 8. Incremental net power

Use the assumed incremental net work of 520 kJ/kg of steam.

$$
W_n=m_s\,520
$$

$$
W_n=4.086957\times 520
$$

$$
W_n\approx 2125.22\,\mathrm{kW}
$$

$m_s$ · Maximum steam · $4.08695652\,\mathrm{kg/s}$

#### 9. Recovered heat

Check the total recovery independently on the exhaust side.

$$
Q_R=C_g\,\left(T_g-T_s\right)
$$

$$
Q_R=40\times \left(470-177.0674\right)
$$

$$
Q_R\approx 11717.3\,\mathrm{kW}
$$

$C_g$ · Gas capacity rate · $40\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$T_s$ · Stack exit · $177.067391\,{}^\circ\mathrm{C}$

### Which temperature limit is active?

Bands parallel to an axis indicate where relaxing that input cannot increase steam generation. The bend separates the evaporator approach limit from the stack limit. Test a high stack floor before spending money on a tighter evaporator approach.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF10_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Minimum approach (K) · 20 → 10

Stack floor (°C) · 145 → 185

Maximum steam (kg/s) · 5.0087 → 4.69853

[Map data](ESF10_map.csv)

### Predict the outcome

Will lowering the stack floor always recover more heat?

If the evaporator approach already limits production, relaxing the stack condition has no effect. Compare the two flow bounds before choosing a retrofit.

### Core equations

An exhaust duct can contain enough total energy to boil a target water flow while lacking enough high-temperature energy to complete evaporation. Resolve the duty by temperature level. Gas first meets a superheater, then an evaporator at 200 °C, then the economizer. Feedwater travels in the opposite direction.

$$m_s=\min\left[\frac{C_g(T_g-T_b-D)}{q_s+q_v},\frac{C_g(T_g-T_l)}{q_s+q_v+q_e}\right]$$

- $m_s$ — Maximum steam production (kg/s)
- $C_g$ — Gas heat capacity rate (kW/K)
- $T_g,T_b$ — Gas inlet and boiling point (°C)
- $D$ — Minimum approach (K)
- $T_l$ — Larger of stack floor and feed plus approach (°C)
- $q_s,q_v,q_e$ — Superheat, vaporization and feed heating (kJ/kg)

For each kilogram of steam use 350 kJ for superheating to a nominal 350 °C and 1,950 kJ for evaporation. The economizer takes 4.2 kJ/(kg K) times the feed temperature rise. These rounded increments represent a teaching composite curve. Gas heat capacity rate is constant. The specified approach applies across the gas and water profiles. A stack floor adds a separate constraint at the cold end.

The upper bound reserves enough temperature above boiling after both superheating and evaporation. A second bound checks the full gas cooling range. Only the smaller rate is feasible. When these bounds exchange order the derivative of maximum steam production changes abruptly. The extra power here assumes 520 kJ/kg net bottoming work. To obtain total combined-cycle efficiency add upstream net turbine work and divide once by primary fuel.

### Derivation

**Differentiate the hot-section limit**

Let H be the gas temperature entering the superheater, D the required approach and Cg the gas capacity rate. At an active evaporator constraint the steam rate is Cg(H − 200 − D)/2,300. Its derivative with respect to D is −Cg/2,300. At Cg = 30 kW/K another kelvin of required margin costs about 0.0130 kg/s of steam if this branch controls.

**Recover the crossover temperature**

Set the evaporator-bound steam rate to mₑ and call the economizer duty per kilogram qₑ. At this flow the gas leaves evaporation at 200 + D and the stack at 200 + D − mₑqₑ/Cg. This last temperature is the critical permitted floor. If the effective floor exceeds it, the cold end controls. Below it the evaporator controls.

**Translate that threshold into a decision**

At H = 500 °C, D = 20 K and a 100 °C feed, qₑ = 420 kJ/kg. The crossover stack temperature is 220 − 280 × 420/2,300 = 168.87 °C. Lowering an effective floor from 190 to 170 °C still improves production. Lowering it from 160 to 140 °C has no effect on maximum flow. Because this threshold depends on feedwater temperature, a different return-water schedule can change which section limits steam production during a shift.

At the evaporator exit require gas temperature at least Tb + D. Rearrange the balance Cg(Tg − Texit) = m(qs + qv) to bound the allowable mass flow.

Repeat at the stack using the entire enthalpy rise. Check the hot terminal separately. In the supplied range the gas inlet is at least 70 K above the nominal steam outlet.

Take the smaller bound and reconstruct every gas temperature by sequential subtraction. The difference between the two flow limits measures how close the controlling constraint is to switching.

### Can the exhaust contain enough energy yet fail to produce the specified steam?

A gas stream with heat-capacity rate 20 kW/K enters a heat recovery unit at 410 °C and may leave at 140 °C. A total-duty check allows 20 × (410 − 140) = 5,400 kW. Suppose 4,200 kW must be transferred before the gas leaves an evaporator boiling water at 200 °C, with a required 20 K local approach. The gas would leave that section at 410 − 4,200/20 = 200 °C. Its temperature must instead stay at or above 220 °C. Only 20 × (410 − 220) = 3,800 kW is available above this limit. The 400 kW shortfall cannot be supplied by the cooler end of the exhaust train. Revisit steam pressure, steam rate or supplementary heat. A composite temperature profile reveals constraints that a single total heat balance cannot test.

**Check an existing evaporator with finite conductance**

Use the preceding 500 °C case with Cg = 30 kW/K and a 145 °C stack floor. The ideal bound is 3.652 kg/s. Gas enters the evaporator at 457.39 °C and leaves at 220 °C. The water boils at 200 °C. Suppose an independent test gives evaporator conductance UA = 50 kW/K.

**Integrate the local driving force**

For a constant boiling temperature, integrating the differential gas balance gives UA = Cg ln(ΔTin/ΔTout). The ideal bound requires 30 ln(257.39/20) = 76.65 kW/K. The existing bank therefore falls short. Write R = exp(50/30) and impose (300 − 350m/30)/(300 − 2,300m/30) = R, where m is the steam flow in kg/s.

**Recover the feasible output**

Solving gives m = 9,000(R − 1)/(2,300R − 350) = 3.268 kg/s. The evaporator exit is 249.46 °C and the stack is 203.71 °C. Both approach requirements hold. Provided the remaining banks have sufficient conductance, the incremental power estimate falls from about 1,899 to 1,699 kW. Evaluate evaporator performance before buying more economizer surface. If the installed surface fouls between cleanings, repeat the calculation at the end-of-run conductance before committing the estimated generation to a customer.

### An internal temperature pinch

A heat-recovery steam generator meets an overall energy target on paper. The outlet gas remains warm, but the gas crossing the evaporator has already surrendered too much heat to the superheater. Put gas and water states on a common cumulative-duty axis, with pressure-dependent saturation temperatures. Reconstruct the temperature at each section boundary. Verify the evaporator pinch separately from the economizer approach. Use section balances to distinguish a fouled surface from a changed exhaust flow or firing condition. The smallest internal temperature difference often sets the production limit well before aggregate heat availability does.

### Check your reasoning

**Exhaust enters at 500 °C with capacity rate 12 kW/K. Steam boils at 200 °C, and gas must leave the evaporator at least 20 K hotter. Can 2 kg/s receive 1,800 kJ/kg across the superheater and evaporator?**

- Minimum gas temperature there = 200 + 20 = 220 °C.
- Available upstream duty = 12 × (500 − 220) = 3360 kW. Required duty = 2 × 1,800 = 3600 kW.
- Maximum flow from this constraint = 3,360 ÷ 1,800 = 1.867 kg/s.

The target fails the internal pinch by 240 kW even if the total exhaust duty appears adequate.

**An economizer heats 3 kg/s of water with cp = 4.2 kJ/(kg·K) from 90 °C. Saturation is 180 °C and the required water-side approach is 10 K. Can it absorb 1.10 MW?**

- Maximum outlet temperature = 180 − 10 = 170 °C.
- Permitted rise = 170 − 90 = 80 K. Capacity rate = 3 × 4.2 = 12.6 kW/K.
- Maximum sensible duty = 12.6 × 80 = 1008 kW, leaving 92 kW above the limit.

The water-side approach constrains the proposed recovery. Also check the gas-side profile.

**A gas turbine exports 35 MW and its steam bottoming cycle supplies another 14 MW net. Fuel input is 100 MW and 40 MW crosses internally as recovered exhaust. Is the overall efficiency 35%?**

- Net electricity = 35 + 14 = 49 MW.
- The recovered 40 MW crosses no external boundary. Overall efficiency = 49 ÷ 100 = 49%.
- Adding 40 MW to fuel gives a misleading 49 ÷ 140 = 35%.

Count an additional external fuel stream only if supplementary firing actually occurs.

**Find maximum steam (kg/s).**

Exhaust inlet 595 °C · Gas capacity rate 36 kW/K · Minimum approach 20 K · Feedwater 100 °C · Stack floor 145 °C

#### 1. Economizer rise

Raise the feed to the 200 °C boiling plateau using 4.2 kJ/(kg K).

$$
q_e=4.2\,\left(200-T_f\right)
$$

$$
q_e=4.2\times \left(200-100\right)
$$

$$
q_e=420\,\mathrm{kJ/kg}
$$

$T_f$ · Feedwater · $100\,{}^\circ\mathrm{C}$

#### 2. Upper-section limit

Reserve the approach at the boiling plateau. The two upper sections need 2,300 kJ/kg.

$$
m_U=\frac{C_g\,\left(T_g-200-D\right)}{2300}
$$

$$
m_U=\frac{36\times \left(595-200-20\right)}{2300}
$$

$$
m_U\approx 5.86957\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $595\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $20\,\mathrm{K}$

#### 3. Cold-end limit

Respect the higher of the stack floor and the cold-end approach limit.

$$
m_L=\frac{C_g\,\left(T_g-\max\left(T_{\min},\,T_f+D\right)\right)}{2300+q_e}
$$

$$
m_L=\frac{36\times \left(595-\max\left(145,\,100+20\right)\right)}{2300+420}
$$

$$
m_L\approx 5.95588\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $36\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $595\,{}^\circ\mathrm{C}$  
$T_{\min}$ · Stack floor · $145\,{}^\circ\mathrm{C}$  
$T_f$ · Feedwater · $100\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $20\,\mathrm{K}$  
$q_e$ · Economizer rise · $420\,\mathrm{kJ/kg}$

#### 4. Maximum steam

Both heat budgets must be feasible at the same steam flow.

$$
m_s=\min\left(m_U,\,m_L\right)
$$

$$
m_s=\min\left(5.869565,\,5.955882\right)
$$

$$
m_s\approx 5.86957\,\mathrm{kg/s}
$$

$m_U$ · Upper-section limit · $5.86956522\,\mathrm{kg/s}$  
$m_L$ · Cold-end limit · $5.95588235\,\mathrm{kg/s}$

Hotter gas increases both heat budgets. The smaller admissible flow identifies the controlling temperature constraint.

**Find incremental net power (kW).**

Exhaust inlet 470 °C · Gas capacity rate 52 kW/K · Minimum approach 35 K · Feedwater 65 °C · Stack floor 175 °C

#### 1. Economizer rise

Raise the feed to the 200 °C boiling plateau using 4.2 kJ/(kg K).

$$
q_e=4.2\,\left(200-T_f\right)
$$

$$
q_e=4.2\times \left(200-65\right)
$$

$$
q_e=567\,\mathrm{kJ/kg}
$$

$T_f$ · Feedwater · $65\,{}^\circ\mathrm{C}$

#### 2. Upper-section limit

Reserve the approach at the boiling plateau. The two upper sections need 2,300 kJ/kg.

$$
m_U=\frac{C_g\,\left(T_g-200-D\right)}{2300}
$$

$$
m_U=\frac{52\times \left(470-200-35\right)}{2300}
$$

$$
m_U\approx 5.31304\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $52\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $35\,\mathrm{K}$

#### 3. Cold-end limit

Respect the higher of the stack floor and the cold-end approach limit.

$$
m_L=\frac{C_g\,\left(T_g-\max\left(T_{\min},\,T_f+D\right)\right)}{2300+q_e}
$$

$$
m_L=\frac{52\times \left(470-\max\left(175,\,65+35\right)\right)}{2300+567}
$$

$$
m_L\approx 5.35054\,\mathrm{kg/s}
$$

$C_g$ · Gas capacity rate · $52\,\mathrm{kW/K}$  
$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$T_{\min}$ · Stack floor · $175\,{}^\circ\mathrm{C}$  
$T_f$ · Feedwater · $65\,{}^\circ\mathrm{C}$  
$D$ · Minimum approach · $35\,\mathrm{K}$  
$q_e$ · Economizer rise · $567\,\mathrm{kJ/kg}$

#### 4. Maximum steam

Both heat budgets must be feasible at the same steam flow.

$$
m_s=\min\left(m_U,\,m_L\right)
$$

$$
m_s=\min\left(5.313043,\,5.350541\right)
$$

$$
m_s\approx 5.31304\,\mathrm{kg/s}
$$

$m_U$ · Upper-section limit · $5.31304348\,\mathrm{kg/s}$  
$m_L$ · Cold-end limit · $5.35054063\,\mathrm{kg/s}$

#### 5. Gas after superheater

Superheating consumes 350 kJ for each kilogram of steam.

$$
T_1=T_g-\frac{350\,m_s}{C_g}
$$

$$
T_1=470-\frac{350\times 5.313043}{52}
$$

$$
T_1\approx 434.239\,{}^\circ\mathrm{C}
$$

$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$m_s$ · Maximum steam · $5.31304348\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $52\,\mathrm{kW/K}$

#### 6. Gas after evaporator

Subtract the cumulative superheater and evaporator duties.

$$
T_2=T_g-\frac{2300\,m_s}{C_g}
$$

$$
T_2=470-\frac{2300\times 5.313043}{52}
$$

$$
T_2=235\,{}^\circ\mathrm{C}
$$

$T_g$ · Exhaust inlet · $470\,{}^\circ\mathrm{C}$  
$m_s$ · Maximum steam · $5.31304348\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $52\,\mathrm{kW/K}$

#### 7. Stack exit

The economizer removes the final sensible heat.

$$
T_s=T_2-\frac{q_e\,m_s}{C_g}
$$

$$
T_s=235-\frac{567\times 5.313043}{52}
$$

$$
T_s\approx 177.067\,{}^\circ\mathrm{C}
$$

$T_2$ · Gas after evaporator · $235\,{}^\circ\mathrm{C}$  
$q_e$ · Economizer rise · $567\,\mathrm{kJ/kg}$  
$m_s$ · Maximum steam · $5.31304348\,\mathrm{kg/s}$  
$C_g$ · Gas capacity rate · $52\,\mathrm{kW/K}$

#### 8. Incremental net power

Use the assumed incremental net work of 520 kJ/kg of steam.

$$
W_n=m_s\,520
$$

$$
W_n=5.313043\times 520
$$

$$
W_n\approx 2762.78\,\mathrm{kW}
$$

$m_s$ · Maximum steam · $5.31304348\,\mathrm{kg/s}$

Each unit of gas capacity rate carries more recoverable heat through the same gas temperature span. Steam flow then determines incremental shaft output.

### Study task

For three steam pressures, compare steam production predicted by a stack-temperature limit alone with the minimum across all section constraints. Locate any change in the controlling constraint.

A heat-recovery steam generator duty profile and steam production limit.

[US Department of Energy · Steam system resources](https://www.energy.gov/eere/ito/steam-systems) · [US EPA · Combined heat and power](https://www.epa.gov/chp/what-chp)

## ESF11 · Cogeneration and steam headers

Is a backpressure turbine a source of free electricity?

### Make the heating service the fixed quantity

A starch processor supplies its evaporators from a low-pressure header. The high-pressure boiler also serves another production line. A proposed backpressure turbine would replace part of the flow through a reducing valve. A vendor estimates generation by multiplying the present valve flow by the proposed enthalpy drop. The evaporator operator points out that a smaller enthalpy at the new header inlet will require more steam to maintain evaporation. Both calculations can be correct for their chosen boundaries, but only one preserves the production contract.

Begin at the evaporator and work upstream. Specify the heat needed per second, the header pressure that provides the required temperature difference and the condition of the condensate leaving the user. Two steam supplies at the same pressure can have different superheat or liquid content. The pressure fixes a saturation temperature for a pure fluid. It does not specify the energy carried by an arbitrary kilogram at that pressure. Establishing the receiving state is as important as selecting the inlet pressure.

![The pressure-reducing valve retains inlet enthalpy. Expansion delivers shaft work and lowers the enthalpy of that branch. Mix on a mass basis before sizing the total steam flow.](ESF11_equipment.svg)

The pressure-reducing valve retains inlet enthalpy. Expansion delivers shaft work and lowers the enthalpy of that branch. Mix on a mass basis before sizing the total steam flow.

### Account for pressure reduction in two ways

A short insulated control valve has no shaft connection. With negligible changes in stream velocity and elevation between measurement stations, the inlet and outlet enthalpies coincide. The pressure falls and entropy generally increases. The ability to produce shaft work has declined even though the flow enthalpy has stayed constant. This is why a first-law balance around the valve alone gives little indication of the opportunity for cogeneration.

An insulated turbine has a shaft connection. Work crossing that boundary appears as a reduction in flow enthalpy. The laboratory specifies an actual enthalpy drop, so applying a second turbine efficiency would discount the same loss twice. The generator is a separate device and converts 96% of shaft output into electricity. That conversion loss appears outside the process steam balance. Unless recovered in a separate service, it has no place in the evaporator heat credit.

![The mixed steam header. Follow the turbine exhaust and throttled bypass to their mixing point. The valve preserves enthalpy while the turbine extracts shaft work.](ESF11_detail.svg)

The mixed steam header. Follow the turbine exhaust and throttled bypass to their mixing point. The valve preserves enthalpy while the turbine extracts shaft work.

**How can the process flowmeter rise at constant heating demand?**

Assume equal discharge pressure, a turbine enthalpy drop of 280 kJ/kg and negligible header heat loss. Use the new steam rate to calculate generation.

#### 1. Establish the valve reference

The full enthalpy drop to the return is available for process heat when all steam is throttled.

$$
\dot m_0=\frac{Q}{h_i-h_r}
$$

$$
\dot m_0=\frac{4500}{3200-500}
$$

$$
\dot m_0\approx1.667\,\mathrm{kg/s}
$$



#### 2. Mix the two paths

The turbine exhaust is at 2,920 kJ/kg. Only three quarters of the flow contributes to shaft work.

$$
h_m=h_i-f\Delta h
$$

$$
h_m=3200-0.75(280)
$$

$$
h_m=2990\,\mathrm{kJ/kg}
$$



#### 3. Restore process heat

Relative to 1.6667 kg/s, the extra flow is 8.43%. With 96% generator efficiency, the electrical output is 0.96 × 0.75 × 1.80723 × 280 = 364.34 kW. Compare that credit with extra boiler fuel before recommending the change.

$$
\dot m=\frac{Q}{h_m-h_r}
$$

$$
\dot m=\frac{4500}{2990-500}
$$

$$
\dot m\approx1.807\,\mathrm{kg/s}
$$



### Calculate how the split changes total demand

For a 5.4 MW evaporator with a valve-only enthalpy rise above condensate of 2,700 kJ/kg, the required flow is 2.00 kg/s. A turbine extracting 300 kJ/kg on the full stream reduces available process heat to 2,400 kJ/kg. The same duty now needs 2.25 kg/s. The additional 0.25 kg/s has to come from spare boiler capacity, another pressure source or a reduction in other steam use. The shaft output of 675 kW is tied to this larger flow.

Intermediate operation deserves its own calculation. A turbine fraction of one half means half the new total flow. The mixed steam carries 2,550 kJ/kg above return, so the plant needs 2.118 kg/s and the turbine passes 1.059 kg/s. An estimate based on half the original valve flow would assign only 1.00 kg/s to the turbine. The error arises because the denominator of the split changes when the process service is held fixed.

![Compare the increased boiler fuel with displaced primary energy. Generator export is electrical power.](ESF11_study.svg)

Compare the increased boiler fuel with displaced primary energy. Generator export is electrical power.

### Resolve the competing claims about fuel savings

The mill buys extra boiler fuel to replace the enthalpy removed as shaft work. Elsewhere an electricity supplier may generate less power because the mill imports less. An assessment confined to the boiler meter records a fuel increase. A wider primary-energy assessment credits displaced generation. A cost assessment needs the prices paid for each carrier, and an emissions assessment needs the corresponding emissions factors. These comparisons answer different questions even though all use the same operating data.

The model treats the displaced grid source as a thermal generator with a specified efficiency. Each electrical kilowatt displaced avoids the reciprocal of that efficiency in primary kilowatts. If the alternative is curtailed renewable generation or an export contract with no displacement at that hour, this credit needs a different basis. A positive value calculated with an assumed generator does not establish actual reductions on the regional system. State the counterfactual explicitly and test it against the hours when the turbine would run.

### Match equipment constraints to the demand history

A backpressure unit depends on a sink for its exhaust. As production declines, the thermal load can fall below the heat supplied at minimum turbine flow. In the limit of zero process demand, the model gives zero allowable turbine flow. Maintaining generation would require a new heat sink, a condensing path or another change to the system. Charging a rejected heat stream as a useful product would overstate the benefit of the project.

On the high-load side, measure spare steam capacity while the other production line is running. Plot the allowable turbine fraction against simultaneous process demand and reserve capacity. A shift average can conceal a short interval when the evaporator requires the entire boiler output even with the valve open. Include maintenance periods, generator availability and any auxiliary load in the annual estimate. The resulting operating hours provide a stronger basis for selecting equipment than the single moment of highest generation.

### Find the grid condition that reverses the fuel verdict

Suppose cogeneration adds 600 kW of boiler fuel and displaces 240 kW of grid electricity. At an assumed generating efficiency of 40%, separate generation would consume 600 kW of primary energy. The two options break even. At 50%, the displaced primary input drops to 480 kW, leaving the cogenerator with a 120 kW penalty. At 30% it avoids 800 kW and saves 200 kW.

This comparison assumes that the grid output truly changes and that the same process heat reaches the user. If some steam bypasses the turbine during maintenance, integrate those hours separately. Count exported electricity at the actual delivery point after auxiliaries. Fuel savings, avoided emissions and cash savings can each give a different ranking because they value the delivered electricity on different bases.

### Compare the worked cases

The turbine saves primary energy at the stated grid efficiency while raising site fuel use. Credit electricity only to the extent that it displaces generation.

With the bypass closed every kilogram expands. The assumed grid is more efficient, which reduces the primary credit per electrical kilowatt.

**Case A**

Flow through turbine 75 % · LP heat demand 4500 kW · Actual enthalpy drop 280 kJ/kg · Boiler efficiency 85 % · Grid primary efficiency 45 %

#### 1. Mixed LP enthalpy

The turbine removes work from its share of the 3,200 kJ/kg inlet stream. The bypass conserves enthalpy.

$$
h_m=3200-\Delta{h}\,f
$$

$$
h_m=3200-280\times 0.75
$$

$$
h_m=2990\,\mathrm{kJ/kg}
$$

$\Delta{h}$ · Actual enthalpy drop · $280\,\mathrm{kJ/kg}$  
$f$ · Flow through turbine · $75\% = 0.75$

#### 2. HP steam needed

Each kilogram releases the difference between mixed steam and the 500 kJ/kg return.

$$
m=\frac{Q}{h_m-500}
$$

$$
m=\frac{4500}{2990-500}
$$

$$
m\approx 1.80723\,\mathrm{kg/s}
$$

$Q$ · LP heat demand · $4500\,\mathrm{kW}$  
$h_m$ · Mixed LP enthalpy · $2990\,\mathrm{kJ/kg}$

#### 3. Turbine flow

Apply the turbine split to the required header flow.

$$
m_t=m\,f
$$

$$
m_t=1.807229\times 0.75
$$

$$
m_t\approx 1.35542\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $1.80722892\,\mathrm{kg/s}$  
$f$ · Flow through turbine · $75\% = 0.75$

#### 4. Valve flow

The pressure reducing valve passes the balance.

$$
m_v=m-m_t
$$

$$
m_v=1.807229-1.355422
$$

$$
m_v\approx 0.451807\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $1.80722892\,\mathrm{kg/s}$  
$m_t$ · Turbine flow · $1.35542169\,\mathrm{kg/s}$

#### 5. Generator export

Only the turbine branch generates power. Allow for 96% generator efficiency.

$$
W_e=m_t\,\Delta{h}\,0.96
$$

$$
W_e=1.355422\times 280\times 0.96
$$

$$
W_e\approx 364.337\,\mathrm{kW}
$$

$m_t$ · Turbine flow · $1.35542169\,\mathrm{kg/s}$  
$\Delta{h}$ · Actual enthalpy drop · $280\,\mathrm{kJ/kg}$

#### 6. Extra fuel input

Subtract the original heat duty from the new boiler duty before converting to fuel.

$$
F_a=\frac{m\,2700-Q}{\eta_b}
$$

$$
F_a=\frac{1.807229\times 2700-4500}{0.85}
$$

$$
F_a\approx 446.492\,\mathrm{kW}
$$

$m$ · HP steam needed · $1.80722892\,\mathrm{kg/s}$  
$Q$ · LP heat demand · $4500\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $85\% = 0.85$

#### 7. Primary energy avoided

Credit displaced generation at its primary fuel cost and deduct the extra boiler fuel.

$$
F_s=\frac{W_e}{\eta_g}-F_a
$$

$$
F_s=\frac{364.3373}{0.45}-446.4918
$$

$$
F_s\approx 363.147\,\mathrm{kW}
$$

$W_e$ · Generator export · $364.337349\,\mathrm{kW}$  
$\eta_g$ · Grid primary efficiency · $45\% = 0.45$  
$F_a$ · Extra fuel input · $446.49185\,\mathrm{kW}$

**Case B**

Flow through turbine 100 % · LP heat demand 6000 kW · Actual enthalpy drop 350 kJ/kg · Boiler efficiency 90 % · Grid primary efficiency 60 %

#### 1. Mixed LP enthalpy

The turbine removes work from its share of the 3,200 kJ/kg inlet stream. The bypass conserves enthalpy.

$$
h_m=3200-\Delta{h}\,f
$$

$$
h_m=3200-350\times 1
$$

$$
h_m=2850\,\mathrm{kJ/kg}
$$

$\Delta{h}$ · Actual enthalpy drop · $350\,\mathrm{kJ/kg}$  
$f$ · Flow through turbine · $100\% = 1$

#### 2. HP steam needed

Each kilogram releases the difference between mixed steam and the 500 kJ/kg return.

$$
m=\frac{Q}{h_m-500}
$$

$$
m=\frac{6000}{2850-500}
$$

$$
m\approx 2.55319\,\mathrm{kg/s}
$$

$Q$ · LP heat demand · $6000\,\mathrm{kW}$  
$h_m$ · Mixed LP enthalpy · $2850\,\mathrm{kJ/kg}$

#### 3. Turbine flow

Apply the turbine split to the required header flow.

$$
m_t=m\,f
$$

$$
m_t=2.553191\times 1
$$

$$
m_t\approx 2.55319\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $2.55319149\,\mathrm{kg/s}$  
$f$ · Flow through turbine · $100\% = 1$

#### 4. Valve flow

The pressure reducing valve passes the balance.

$$
m_v=m-m_t
$$

$$
m_v=2.553191-2.553191
$$

$$
m_v=0\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $2.55319149\,\mathrm{kg/s}$  
$m_t$ · Turbine flow · $2.55319149\,\mathrm{kg/s}$

#### 5. Generator export

Only the turbine branch generates power. Allow for 96% generator efficiency.

$$
W_e=m_t\,\Delta{h}\,0.96
$$

$$
W_e=2.553191\times 350\times 0.96
$$

$$
W_e\approx 857.872\,\mathrm{kW}
$$

$m_t$ · Turbine flow · $2.55319149\,\mathrm{kg/s}$  
$\Delta{h}$ · Actual enthalpy drop · $350\,\mathrm{kJ/kg}$

#### 6. Extra fuel input

Subtract the original heat duty from the new boiler duty before converting to fuel.

$$
F_a=\frac{m\,2700-Q}{\eta_b}
$$

$$
F_a=\frac{2.553191\times 2700-6000}{0.9}
$$

$$
F_a\approx 992.908\,\mathrm{kW}
$$

$m$ · HP steam needed · $2.55319149\,\mathrm{kg/s}$  
$Q$ · LP heat demand · $6000\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $90\% = 0.9$

#### 7. Primary energy avoided

Credit displaced generation at its primary fuel cost and deduct the extra boiler fuel.

$$
F_s=\frac{W_e}{\eta_g}-F_a
$$

$$
F_s=\frac{857.8723}{0.6}-992.9078
$$

$$
F_s\approx 436.879\,\mathrm{kW}
$$

$W_e$ · Generator export · $857.87234\,\mathrm{kW}$  
$\eta_g$ · Grid primary efficiency · $60\% = 0.6$  
$F_a$ · Extra fuel input · $992.907801\,\mathrm{kW}$

### When does a turbine save primary energy?

At zero extraction through the turbine the comparison collapses to the valve reference. Move toward full expansion, then change the assumed efficiency of displaced generation. The electricity credit shrinks as the reference generator improves.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF11_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Flow through turbine (%) · 75 → 100

Grid primary efficiency (%) · 45 → 60

Primary energy avoided (kW) · 363.147 → 220.515

[Map data](ESF11_map.csv)

### Predict the outcome

Why can extra boiler fuel exceed generated electricity?

Shaft work must be replaced as heat, with boiler and generator losses. Compare against the fuel that would have generated the displaced electricity elsewhere.

### Core equations

A reducing valve dissipates pressure potential while approximately preserving enthalpy. A turbine exports work and lowers the enthalpy available at the process header. Compare the alternatives at equal heat delivered to customers. Keeping the same steam flow quietly lowers the thermal service in the turbine case.

$$h_m=h_i-f\Delta h,\quad m=\frac{Q}{h_m-h_r},\quad W_e=0.96mf\Delta h$$

- $h_i,h_m,h_r$ — Inlet, mixed header and return enthalpy (kJ/kg)
- $f$ — Fraction through turbine (–)
- $\Delta h$ — Actual turbine drop (kJ/kg)
- $m$ — Total steam flow (kg/s)
- $Q$ — Required process heat (kW)
- $W_e$ — Generated electricity (kW)

Use a high-pressure inlet at 3,200 kJ/kg and liquid return at 500 kJ/kg. The valve and turbine exhausts reach the same header pressure. Mix their outlet enthalpies on a mass basis. With fixed inlet conditions each additional kilogram through the turbine removes one actual enthalpy drop from the heat stream. The resulting lower enthalpy per kilogram demands a larger total steam flow.

The generator converts 96% of shaft power to electricity. Compare displaced grid primary energy with incremental boiler fuel on the same heating-value basis. This avoids assigning all boiler fuel to either product. It also explains why the assumed marginal generator matters. The calculation presumes an acceptable mixed steam state and sufficient boiler capacity. Confirm both against pressure and temperature data before recommending a change.

### Derivation

**Replace the turbine fraction by a metered branch flow**

Let m be total high-pressure flow, mₜ turbine flow and Δh the actual turbine drop. The common steam enthalpy above condensate before expansion is H = 2,700 kJ/kg. Summing branch duties gives Q = (m − mₜ)H + mₜ(H − Δh). Hence m = Q/H + mₜΔh/H. This form uses a directly measured branch rate rather than a fractional split.

**Derive the feasible turbine interval**

If the boiler can supply at most M to this station, the last expression limits mₜ to (MH − Q)/Δh. The bypass must also carry a nonnegative rate. From mₜ ≤ m obtain mₜ ≤ Q/(H − Δh). The smaller of the two bounds controls. A negative first bound means that the valve-only service already exceeds available capacity.

**Find the primary-energy threshold**

The incremental fuel is mₜΔh/ηb. The primary energy displaced is 0.96mₜΔh/ηg, where ηb and ηg are boiler and displaced-generator efficiencies. For positive turbine work the sign of the difference depends on whether ηg is below 0.96ηb. At ηb = 0.85 the crossover is 0.816. Changing the split scales the benefit under these fixed efficiencies without changing its sign. In practice boiler efficiency and generator efficiency can both move with load, so this cancellation is conditional on the assumed constant performance.

Balance the junction with f times the expanded enthalpy and (1 − f) times the throttled enthalpy. The common inlet terms combine to hi.

Set the process duty equal to total flow times the mixed header rise above condensate. Rearrange for total flow and split it between branches.

The valve-only plant requires Q divided by boiler efficiency. Subtract that from the revised fuel requirement and compare the difference with electrical export divided by grid efficiency. At zero turbine flow both changes vanish.

### Should a backpressure turbine replace a pressure-reducing valve?

Compare two ways to supply 4,000 kW to a process. Steam enters at 3,100 kJ/kg and condensate returns at 500 kJ/kg. A throttling valve preserves inlet enthalpy, so the required flow is 4,000 ÷ 2,600 = 1.538 kg/s. An adiabatic turbine extracting 200 kJ/kg delivers steam at 2,900 kJ/kg. It must pass 4,000 ÷ 2,400 = 1.667 kg/s and generates 333 kW of shaft power. At 90% generator efficiency that supplies 300 kW of electricity. The extra steam requires approximately 333 kW more boiler heat, or 417 kW of added fuel at 80% boiler efficiency. At a steam supply limit of 1.60 kg/s the turbine route alone delivers only 3,840 kW of process heat. Compare alternatives at fixed useful duty and explicitly charge for the incremental fuel before claiming a benefit.

**Determine the generation a shared boiler can support**

Take 5,400 kW of demand, an actual drop of 300 kJ/kg and only 2.10 kg/s of spare header capacity after other users. The boiler constraint allows (2.10 × 2,700 − 5,400)/300 = 0.90 kg/s through the turbine. The thermal limit alone would allow 2.25 kg/s. The boiler therefore governs.

**Calculate the bypass and incremental fuel**

The valve carries 2.10 − 0.90 = 1.20 kg/s. The turbine receives 42.86% of the total. The generator delivers 0.96 × 0.90 × 300 = 259.2 kW. At 85% boiler efficiency the additional fuel requirement is 270/0.85 = 317.65 kW. Check the heat delivery independently as 1.20 × 2,700 + 0.90 × 2,400 = 5,400 kW.

**Price the constrained operating point**

Assume incremental auxiliaries use 15 kW and fuel costs CAD 35/MWh. The added fuel costs CAD 11.12 per hour while net imports fall by 0.2442 MWh per hour. Electricity must be worth about CAD 45.53/MWh to cover fuel alone. Include maintenance and capital before judging the retrofit. A 648 kW full-flow generator cannot earn its rated output at this operating point. The maximum value here applies to this shared-boiler schedule. Recalculate spare capacity for each distinct production period.

### Meter the steam service at the user

A pressure-reducing valve and a backpressure turbine can discharge to the same header at different enthalpies. A comparison at identical steam flow can inadvertently reduce the heat delivered to the process. Fix the required duty, the receiving pressure and the condensate return state. Record any spray water, steam venting and secondary users on both headers. Recalculate the boiler feed and fuel demand as well as the generator output. Compare the change in grid purchases with the additional fuel consumption using simultaneous prices. Investigate curtailed generation when the process steam requirement falls.

### Check your reasoning

**A user needs 4,800 kW. Condensate returns at 400 kJ/kg. Valve discharge is 3,000 kJ/kg and turbine exhaust is 2,800 kJ/kg. Does a switch at fixed flow preserve duty?**

- Valve flow = 4,800 ÷ (3,000 − 400) = 1.846 kg/s.
- Turbine flow = 4,800 ÷ (2,800 − 400) = 2 kg/s.
- At the old flow the turbine supplies 4,800 × 2,400 ÷ 2,600 = 4431 kW.

The process would lose about 369 kW. Compare options after adjusting flow to match heat delivery.

**A cogenerator exports 2 MW net and 5 MW of useful heat on 9 MW fuel. Separate sources would produce electricity at 40% and heat at 80%. Is 78% the fuel saving?**

- First-law utilization = (2 + 5) ÷ 9 = 77.78%.
- Separate fuel demand = 2 ÷ 0.40 + 5 ÷ 0.80 = 11.25 MW.
- Fuel saved relative to that reference = (11.25 − 9) ÷ 11.25 = 20%.

The 20% saving depends on the comparison plant. Utilization alone cannot establish avoided fuel.

**A low-pressure header receives 3.5 kg/s from a turbine and 1.2 kg/s through a valve. Users draw 5 kg/s. Can this schedule hold for 20 minutes with only 100 kg of usable buffer?**

- Supply = 3.5 + 1.2 = 4.7 kg/s. Deficit = 0.3 kg/s.
- Required buffer = 0.3 × 20 × 60 = 360 kg.
- Available time = 100 ÷ (0.3 × 60) = 5.56 minutes.

The schedule lacks 260 kg over the interval. Include a balancing source or revise demand.

**Find generator export (kW).**

Flow through turbine 80 % · LP heat demand 4500 kW · Actual enthalpy drop 280 kJ/kg · Boiler efficiency 85 % · Grid primary efficiency 45 %

#### 1. Mixed LP enthalpy

The turbine removes work from its share of the 3,200 kJ/kg inlet stream. The bypass conserves enthalpy.

$$
h_m=3200-\Delta{h}\,f
$$

$$
h_m=3200-280\times 0.8
$$

$$
h_m=2976\,\mathrm{kJ/kg}
$$

$\Delta{h}$ · Actual enthalpy drop · $280\,\mathrm{kJ/kg}$  
$f$ · Flow through turbine · $80\% = 0.8$

#### 2. HP steam needed

Each kilogram releases the difference between mixed steam and the 500 kJ/kg return.

$$
m=\frac{Q}{h_m-500}
$$

$$
m=\frac{4500}{2976-500}
$$

$$
m\approx 1.81745\,\mathrm{kg/s}
$$

$Q$ · LP heat demand · $4500\,\mathrm{kW}$  
$h_m$ · Mixed LP enthalpy · $2976\,\mathrm{kJ/kg}$

#### 3. Turbine flow

Apply the turbine split to the required header flow.

$$
m_t=m\,f
$$

$$
m_t=1.817447\times 0.8
$$

$$
m_t\approx 1.45396\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $1.8174475\,\mathrm{kg/s}$  
$f$ · Flow through turbine · $80\% = 0.8$

#### 4. Valve flow

The pressure reducing valve passes the balance.

$$
m_v=m-m_t
$$

$$
m_v=1.817447-1.453958
$$

$$
m_v\approx 0.363489\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $1.8174475\,\mathrm{kg/s}$  
$m_t$ · Turbine flow · $1.453958\,\mathrm{kg/s}$

#### 5. Generator export

Only the turbine branch generates power. Allow for 96% generator efficiency.

$$
W_e=m_t\,\Delta{h}\,0.96
$$

$$
W_e=1.453958\times 280\times 0.96
$$

$$
W_e\approx 390.824\,\mathrm{kW}
$$

$m_t$ · Turbine flow · $1.453958\,\mathrm{kg/s}$  
$\Delta{h}$ · Actual enthalpy drop · $280\,\mathrm{kJ/kg}$

Sending more steam through the turbine recovers work that a valve would dissipate. Recalculate the total steam flow to maintain the same process duty.

**Find primary energy avoided (kW).**

Flow through turbine 100 % · LP heat demand 7400 kW · Actual enthalpy drop 350 kJ/kg · Boiler efficiency 90 % · Grid primary efficiency 60 %

#### 1. Mixed LP enthalpy

The turbine removes work from its share of the 3,200 kJ/kg inlet stream. The bypass conserves enthalpy.

$$
h_m=3200-\Delta{h}\,f
$$

$$
h_m=3200-350\times 1
$$

$$
h_m=2850\,\mathrm{kJ/kg}
$$

$\Delta{h}$ · Actual enthalpy drop · $350\,\mathrm{kJ/kg}$  
$f$ · Flow through turbine · $100\% = 1$

#### 2. HP steam needed

Each kilogram releases the difference between mixed steam and the 500 kJ/kg return.

$$
m=\frac{Q}{h_m-500}
$$

$$
m=\frac{7400}{2850-500}
$$

$$
m\approx 3.14894\,\mathrm{kg/s}
$$

$Q$ · LP heat demand · $7400\,\mathrm{kW}$  
$h_m$ · Mixed LP enthalpy · $2850\,\mathrm{kJ/kg}$

#### 3. Turbine flow

Apply the turbine split to the required header flow.

$$
m_t=m\,f
$$

$$
m_t=3.148936\times 1
$$

$$
m_t\approx 3.14894\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $3.14893617\,\mathrm{kg/s}$  
$f$ · Flow through turbine · $100\% = 1$

#### 4. Valve flow

The pressure reducing valve passes the balance.

$$
m_v=m-m_t
$$

$$
m_v=3.148936-3.148936
$$

$$
m_v=0\,\mathrm{kg/s}
$$

$m$ · HP steam needed · $3.14893617\,\mathrm{kg/s}$  
$m_t$ · Turbine flow · $3.14893617\,\mathrm{kg/s}$

#### 5. Generator export

Only the turbine branch generates power. Allow for 96% generator efficiency.

$$
W_e=m_t\,\Delta{h}\,0.96
$$

$$
W_e=3.148936\times 350\times 0.96
$$

$$
W_e\approx 1058.04\,\mathrm{kW}
$$

$m_t$ · Turbine flow · $3.14893617\,\mathrm{kg/s}$  
$\Delta{h}$ · Actual enthalpy drop · $350\,\mathrm{kJ/kg}$

#### 6. Extra fuel input

Subtract the original heat duty from the new boiler duty before converting to fuel.

$$
F_a=\frac{m\,2700-Q}{\eta_b}
$$

$$
F_a=\frac{3.148936\times 2700-7400}{0.9}
$$

$$
F_a\approx 1224.59\,\mathrm{kW}
$$

$m$ · HP steam needed · $3.14893617\,\mathrm{kg/s}$  
$Q$ · LP heat demand · $7400\,\mathrm{kW}$  
$\eta_b$ · Boiler efficiency · $90\% = 0.9$

#### 7. Primary energy avoided

Credit displaced generation at its primary fuel cost and deduct the extra boiler fuel.

$$
F_s=\frac{W_e}{\eta_g}-F_a
$$

$$
F_s=\frac{1058.043}{0.6}-1224.586
$$

$$
F_s\approx 538.818\,\mathrm{kW}
$$

$W_e$ · Generator export · $1058.04255\,\mathrm{kW}$  
$\eta_g$ · Grid primary efficiency · $60\% = 0.6$  
$F_a$ · Extra fuel input · $1224.58629\,\mathrm{kW}$

The displaced grid input and extra boiler fuel both scale with service demand. Their difference would be negative only if the grid efficiency exceeded 0.96 times the boiler efficiency.

### Study task

Reconstruct hourly demand from condensate and enthalpy data. Compare annual turbine generation with a constant-flow estimate. Report how often thermal demand limits the electrical schedule.

A heat-and-power balance with an explicit reference for displaced grid power.

[US EPA · Combined heat and power](https://www.epa.gov/chp/what-chp) · [US Department of Energy · Steam system resources](https://www.energy.gov/eere/ito/steam-systems)

## ESF12 · Refrigeration and compressor work

Where does compressor work go after the evaporator?

### Begin with the cooling load at the product

A dairy wants to cool a larger batch in the same time without changing the final product temperature. On a warm day the compressor motor still has unused electrical capacity. The operator proposes lowering the evaporation temperature to obtain a larger temperature difference at the product exchanger. That change can raise the exchanger’s potential heat-transfer rate and simultaneously reduce the cooling capacity the installed compressor can sustain. The two constraints must be examined together.

Establish a rate of useful heat removal from the product and any secondary coolant first. For a batch, integrate sensible heat, any phase change and the relevant heat leaks over the cooling interval. Dividing by permitted time gives an average requirement. The instantaneous temperature difference falls as the batch cools, so an exchanger that meets the average at the start may miss the final temperature. The steady cycle in the laboratory represents one interval during this history. Several matched intervals are needed to predict the entire batch.

![Refrigerant leaves the evaporator at 1 and enters the condenser at 2. The valve moves liquid from 3 to 4 at constant enthalpy. Only heat absorbed inside the refrigerated boundary earns cooling credit.](ESF12_equipment.svg)

Refrigerant leaves the evaporator at 1 and enters the condenser at 2. The valve moves liquid from 3 to 4 at constant enthalpy. Only heat absorbed inside the refrigerated boundary earns cooling credit.

### Locate the liquid and vapour states on the diagram

Trace refrigerant from the condenser outlet to the expansion valve. At a pressure corresponding to 40 °C condensation, the laboratory specifies liquid 3 K below saturation. Its enthalpy is obtained from the liquid state at that pressure and 37 °C. The outlet of the valve is at much lower pressure. As the saturation temperature falls, part of the liquid evaporates using energy released by cooling the rest. The outlet mixture retains essentially the inlet enthalpy under the assumed valve balance.

On a pressure–enthalpy plot the throttling path connects two pressures at the same horizontal coordinate. Locate the low-pressure saturation endpoints. The fraction of the enthalpy interval above saturated liquid tells how much vapour has already formed before useful evaporation begins. Raising the condenser exit enthalpy moves that coordinate to the right. Less enthalpy rise then remains available before suction, and more refrigerant must circulate for a specified cooling duty. The compressor pays for moving this extra mass.

![Throttling at two condenser conditions. The valve preserves liquid-line enthalpy. At unchanged evaporator pressure the two-phase outlet temperature can stay fixed while quality changes.](ESF12_detail.svg)

Throttling at two condenser conditions. The valve preserves liquid-line enthalpy. At unchanged evaporator pressure the two-phase outlet temperature can stay fixed while quality changes.

**Which measurements reveal the loss of refrigerating effect?**

Keep the low-side pressure drop at 2% and the remaining case A inputs fixed. Measure both pressure and temperature at suction and in the upstream liquid line. Use the fitted enthalpies in kJ/kg. The model assigns all heating from the valve outlet to the compressor inlet to useful cooling.

#### 1. Find the reference cooling effect

Throttling gives the same enthalpy at states 3 and 4. The nominal evaporation temperature fixes the saturation condition, not the vapour mass fraction.

$$
q_{L,1}=h_1-h_{3,1}
$$

$$
q_{L,1}=400.15577-251.94173
$$

$$
q_{L,1}\approx148.21\,\mathrm{kJ/kg}
$$



#### 2. Measure the liquid line again

Reconstruct the new liquid enthalpy upstream from pressure and temperature. The suction state is fixed, so every extra unit of liquid enthalpy removes one unit of potential cooling.

$$
q_{L,2}=h_1-h_{3,2}
$$

$$
q_{L,2}=400.15577-266.96377
$$

$$
q_{L,2}\approx133.19\,\mathrm{kJ/kg}
$$



#### 3. Restore the original cooling duty

The required flow rises from 0.67470 to 0.75080 kg/s. Check volumetric capacity and motor load before assuming the compressor can supply it.

$$
\dot m_2=\frac{Q_L}{q_{L,2}}
$$

$$
\dot m_2=\frac{100}{133.1920}
$$

$$
\dot m_2\approx0.75080\,\mathrm{kg/s}
$$



### Distinguish a pressure loss from a temperature change

In the simulation the nominal evaporating temperature sets the inlet pressure of the low side. Refrigerant then loses a selected fraction of this absolute pressure as it travels toward suction. The specified temperature increment is measured from the nominal evaporation temperature. The saturation temperature at the compressor inlet is lower when pressure has fallen. Consequently the local superheat at suction exceeds the entered increment in a pressure-loss case. Record pressure and temperature at the same station when comparing a real instrument pair with the model.

At a given condensing pressure a lower suction pressure increases the compression ratio. For an adiabatic reversible compression the enthalpy rise is the integral of specific volume with pressure along the inlet isentrope. Low-density vapour occupies a large volume at the low-pressure end. A seemingly small loss there can have an appreciable work penalty. A suction-line diameter comparison therefore needs both pressure loss and the compressor’s response to the change in inlet density.

![Case A. The sequence is compression up, rejection left, throttling down and evaporation right.](ESF12_study.svg)

Case A. The sequence is compression up, rejection left, throttling down and evaporation right.

### Separate specific performance from installed capacity

With zero pressure loss, 5 K superheat and 40 °C condensation, changing evaporation from −5 to −15 °C moves the model’s 100 kW duty from about 0.675 to 0.705 kg/s. The mass-flow change looks modest. Direct R134a properties give suction specific volumes near 0.0849 and 0.1236 m³/kg respectively. The required actual intake rises from about 0.0573 to 0.0871 m³/s. A displacement limit can therefore be reached long before a mass-flow estimate suggests trouble.

The same comparison raises calculated compressor power from about 27.53 to 36.70 kW. That is the power required if the compressor can actually pass the necessary mass. A fixed-speed machine that cannot do so may instead draw less power while failing to maintain product temperature. A lightly loaded motor can coexist with insufficient cooling. Use a supplier capacity map at measured suction and discharge conditions to distinguish insufficient displacement from a limitation in the drive.

### Close the heat sink and examine the limiting regime

The condenser receives both heat removed from the load and work transferred to the refrigerant. A unit delivering 100 kW of cooling at the warmer evaporation condition above rejects roughly 127.5 kW. If cooling water warms or condenser surface becomes less effective, the condensing temperature may rise. That increase raises power and adds to the heat the condenser must discharge. A model that prescribes both temperatures does not resolve this feedback. Couple the condenser balance to a measured water flow and conductance to estimate actual operating pressure.

At a very small temperature lift the ideal reversible coefficient becomes large. Finite heat exchangers still need temperature differences at both ends, and fans, pumps and controls can consume electricity even when compressor work falls. Report the temperatures used in any reversible comparison and preserve the distinction between refrigerant work and purchased electricity. For the dairy, select a cooling schedule that meets the product target, fits compressor displacement and remains compatible with the condenser under the warmest water conditions being evaluated.

### Locate the thermometer before crediting superheat

A kilogram of refrigerant enters an evaporator at 250 kJ/kg and leaves the refrigerated space at 395 kJ/kg. It then absorbs 5 kJ/kg in a warm suction line before compression. The useful refrigerating effect is 145 kJ/kg. Counting the entire rise to 400 kJ/kg would credit the refrigerated space with heat drawn from the wrong location.

At a 100 kW load the distinction changes the mass-flow estimate from 0.667 to 0.690 kg/s. For a fixed compressor displacement, warmer suction gas can also reduce the mass admitted per revolution. A pressure drop further changes the suction density and compression ratio. Record the pressure and temperature at each sensor location before using a property routine. A saturated temperature alone cannot identify the actual compressor inlet state.

### Compare the worked cases

The condenser rejects the evaporator duty plus roughly 28 kW of compressor work. Size the heat sink on the larger duty.

Higher lift and larger load both raise the compressor requirement. Compare COP at fixed cooling before attributing the increase to equipment performance.

**Case A**

Evaporating temperature -5 °C · Condensing temperature 40 °C · Superheat above nominal evaporation 5 K · Suction pressure loss 2 % · Isentropic efficiency 75 % · Useful cooling 100 kW

#### 1. Evaporator offset

Measure evaporation temperature relative to −5 °C.

$$
u=T_e+5
$$

$$
u=\left(-5\right)+5
$$

$$
u=0\,\mathrm{K}
$$

$T_e$ · Evaporating temperature · $-5\,{}^\circ\mathrm{C}$

#### 2. Condenser offset

Measure condensing temperature relative to 40 °C.

$$
v=T_c-40
$$

$$
v=40-40
$$

$$
v=0\,\mathrm{K}
$$

$T_c$ · Condensing temperature · $40\,{}^\circ\mathrm{C}$

#### 3. Superheat offset

Use the deviation from 5 K of superheat.

$$
w=S-5
$$

$$
w=5-5
$$

$$
w=0\,\mathrm{K}
$$

$S$ · Superheat above nominal evaporation · $5\,\mathrm{K}$

#### 4. Loss offset

Express the departure from the 2% reference loss in percentage points.

$$
y=100\,d-2
$$

$$
y=100\times 0.02-2
$$

$$
y=0\,\mathrm{points}
$$

$d$ · Suction pressure loss · $2\% = 0.02$

#### 5. Suction enthalpy

Evaluate suction enthalpy from the local refrigerant property fit. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_1=A_0+A_1+A_2+A_3
$$

$$
h_1=400.1558+0+0+0
$$

$$
h_1\approx 400.156\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $0\,\mathrm{K}$  
$w$ · Superheat offset · $0\,\mathrm{K}$  
$y$ · Loss offset · $0\,\mathrm{points}$

#### 6. Ideal enthalpy rise

Use the fitted isentropic enthalpy rise before correcting for compressor losses. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
\Delta{h}_s=A_0+A_1+A_2+A_3
$$

$$
\Delta{h}_s=31.09039+0+0+0
$$

$$
\Delta{h}_s\approx 31.0904\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $0\,\mathrm{K}$  
$v$ · Condenser offset · $0\,\mathrm{K}$  
$w$ · Superheat offset · $0\,\mathrm{K}$  
$y$ · Loss offset · $0\,\mathrm{points}$

#### 7. Condenser liquid

Find liquid enthalpy at the condenser exit. Throttling preserves that value at the evaporator inlet. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_3=A_0+A_1+A_2+A_3
$$

$$
h_3=251.9417+0+0+0
$$

$$
h_3\approx 251.942\,\mathrm{kJ/kg}
$$

$v$ · Condenser offset · $0\,\mathrm{K}$

#### 8. Refrigerant flow

The enthalpy gained per kilogram sets the refrigerant circulation rate.

$$
m=\frac{Q_L}{h_1-h_3}
$$

$$
m=\frac{100}{400.1558-251.9417}
$$

$$
m\approx 0.6747\,\mathrm{kg/s}
$$

$Q_L$ · Useful cooling · $100\,\mathrm{kW}$  
$h_1$ · Suction enthalpy · $400.155771\,\mathrm{kJ/kg}$  
$h_3$ · Condenser liquid · $251.941729\,\mathrm{kJ/kg}$

#### 9. Compressor power

Divide the ideal work rate by the compressor efficiency.

$$
W=\frac{m\,\Delta{h}_s}{\eta_c}
$$

$$
W=\frac{0.6746999\times 31.09039}{0.75}
$$

$$
W\approx 27.9689\,\mathrm{kW}
$$

$m$ · Refrigerant flow · $0.674699906\,\mathrm{kg/s}$  
$\Delta{h}_s$ · Ideal enthalpy rise · $31.0903887\,\mathrm{kJ/kg}$  
$\eta_c$ · Isentropic efficiency · $75\% = 0.75$

#### 10. Cooling COP

Compare the useful refrigeration duty with the required shaft power.

$$
COP_L=\frac{Q_L}{W}
$$

$$
COP_L=\frac{100}{27.96891}
$$

$$
COP_L\approx 3.5754
$$

$Q_L$ · Useful cooling · $100\,\mathrm{kW}$  
$W$ · Compressor power · $27.9689098\,\mathrm{kW}$

#### 11. Condenser duty

The condenser must reject both the cooling duty and the work input.

$$
Q_H=Q_L+W
$$

$$
Q_H=100+27.96891
$$

$$
Q_H\approx 127.969\,\mathrm{kW}
$$

$Q_L$ · Useful cooling · $100\,\mathrm{kW}$  
$W$ · Compressor power · $27.9689098\,\mathrm{kW}$

#### 12. Reversible COP

Use absolute cold temperature and the difference between the two saturation temperatures.

$$
COP_{L,r}=\frac{T_e+273.15}{T_c-T_e}
$$

$$
COP_{L,r}=\frac{\left(-5\right)+273.15}{40-\left(-5\right)}
$$

$$
COP_{L,r}\approx 5.95889
$$

$T_e$ · Evaporating temperature · $-5\,{}^\circ\mathrm{C}$  
$T_c$ · Condensing temperature · $40\,{}^\circ\mathrm{C}$

**Case B**

Evaporating temperature 0 °C · Condensing temperature 49 °C · Superheat above nominal evaporation 8 K · Suction pressure loss 4 % · Isentropic efficiency 70 % · Useful cooling 180 kW

#### 1. Evaporator offset

Measure evaporation temperature relative to −5 °C.

$$
u=T_e+5
$$

$$
u=0+5
$$

$$
u=5\,\mathrm{K}
$$

$T_e$ · Evaporating temperature · $0\,{}^\circ\mathrm{C}$

#### 2. Condenser offset

Measure condensing temperature relative to 40 °C.

$$
v=T_c-40
$$

$$
v=49-40
$$

$$
v=9\,\mathrm{K}
$$

$T_c$ · Condensing temperature · $49\,{}^\circ\mathrm{C}$

#### 3. Superheat offset

Use the deviation from 5 K of superheat.

$$
w=S-5
$$

$$
w=8-5
$$

$$
w=3\,\mathrm{K}
$$

$S$ · Superheat above nominal evaporation · $8\,\mathrm{K}$

#### 4. Loss offset

Express the departure from the 2% reference loss in percentage points.

$$
y=100\,d-2
$$

$$
y=100\times 0.04-2
$$

$$
y=2\,\mathrm{points}
$$

$d$ · Suction pressure loss · $4\% = 0.04$

#### 5. Suction enthalpy

Evaluate suction enthalpy from the local refrigerant property fit. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_1=A_0+A_1+A_2+A_3
$$

$$
h_1=400.1558+5.831958+0.04828578+0.0003874204
$$

$$
h_1\approx 406.036\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $5\,\mathrm{K}$  
$w$ · Superheat offset · $3\,\mathrm{K}$  
$y$ · Loss offset · $2\,\mathrm{points}$

#### 6. Ideal enthalpy rise

Use the fitted isentropic enthalpy rise before correcting for compressor losses. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
\Delta{h}_s=A_0+A_1+A_2+A_3
$$

$$
\Delta{h}_s=31.09039+2.206137-0.05095295+0.002644028
$$

$$
\Delta{h}_s\approx 33.2482\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $5\,\mathrm{K}$  
$v$ · Condenser offset · $9\,\mathrm{K}$  
$w$ · Superheat offset · $3\,\mathrm{K}$  
$y$ · Loss offset · $2\,\mathrm{points}$

#### 7. Condenser liquid

Find liquid enthalpy at the condenser exit. Throttling preserves that value at the evaporator inlet. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_3=A_0+A_1+A_2+A_3
$$

$$
h_3=251.9417+13.28624+0.1963056+0.01253568
$$

$$
h_3\approx 265.437\,\mathrm{kJ/kg}
$$

$v$ · Condenser offset · $9\,\mathrm{K}$

#### 8. Refrigerant flow

The enthalpy gained per kilogram sets the refrigerant circulation rate.

$$
m=\frac{Q_L}{h_1-h_3}
$$

$$
m=\frac{180}{406.0364-265.4368}
$$

$$
m\approx 1.28023\,\mathrm{kg/s}
$$

$Q_L$ · Useful cooling · $180\,\mathrm{kW}$  
$h_1$ · Suction enthalpy · $406.036402\,\mathrm{kJ/kg}$  
$h_3$ · Condenser liquid · $265.436813\,\mathrm{kJ/kg}$

#### 9. Compressor power

Divide the ideal work rate by the compressor efficiency.

$$
W=\frac{m\,\Delta{h}_s}{\eta_c}
$$

$$
W=\frac{1.280231\times 33.24822}{0.7}
$$

$$
W\approx 60.8077\,\mathrm{kW}
$$

$m$ · Refrigerant flow · $1.28023134\,\mathrm{kg/s}$  
$\Delta{h}_s$ · Ideal enthalpy rise · $33.2482164\,\mathrm{kJ/kg}$  
$\eta_c$ · Isentropic efficiency · $70\% = 0.7$

#### 10. Cooling COP

Compare the useful refrigeration duty with the required shaft power.

$$
COP_L=\frac{Q_L}{W}
$$

$$
COP_L=\frac{180}{60.80773}
$$

$$
COP_L\approx 2.96015
$$

$Q_L$ · Useful cooling · $180\,\mathrm{kW}$  
$W$ · Compressor power · $60.8077266\,\mathrm{kW}$

#### 11. Condenser duty

The condenser must reject both the cooling duty and the work input.

$$
Q_H=Q_L+W
$$

$$
Q_H=180+60.80773
$$

$$
Q_H\approx 240.808\,\mathrm{kW}
$$

$Q_L$ · Useful cooling · $180\,\mathrm{kW}$  
$W$ · Compressor power · $60.8077266\,\mathrm{kW}$

#### 12. Reversible COP

Use absolute cold temperature and the difference between the two saturation temperatures.

$$
COP_{L,r}=\frac{T_e+273.15}{T_c-T_e}
$$

$$
COP_{L,r}=\frac{0+273.15}{49-0}
$$

$$
COP_{L,r}\approx 5.57449
$$

$T_e$ · Evaporating temperature · $0\,{}^\circ\mathrm{C}$  
$T_c$ · Condensing temperature · $49\,{}^\circ\mathrm{C}$

### How does the temperature lift affect cooling?

Trace two operating points with the same temperature difference. COP can differ because the saturation pressures, refrigerating effect and compressor work depend on the absolute state. The map uses the same superheat and subcooling conventions as case A.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF12_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Evaporating temperature (°C) · -5 → 5

Condensing temperature (°C) · 40 → 50

Cooling COP · 3.5754 → 3.61702

[Map data](ESF12_map.csv)

### Predict the outcome

What happens as condensing temperature rises at fixed cooling duty?

The liquid enthalpy rises while the compression ratio increases. Both higher circulation and higher work per kilogram penalize the COP.

### Core equations

An evaporator accepts heat as a low-pressure fluid vaporizes. Compression raises temperature above the heat sink. The condenser then rejects both the cooling load and the work delivered to the refrigerant. The expansion valve returns the liquid to low pressure without recovering shaft work. Some liquid flashes and absorbs less heat in the evaporator than unflashed liquid would.

$$m=\frac{Q_L}{h_1-h_3},\quad W=\frac{m(h_{2s}-h_1)}{\eta_c},\quad COP_L=\frac{Q_L}{W}$$

- $m$ — Refrigerant mass flow (kg/s)
- $Q_L$ — Useful cooling (kW)
- $h_1,h_3$ — Suction and liquid enthalpies (kJ/kg)
- $h_{2s}$ — Isentropic discharge enthalpy (kJ/kg)
- $\eta_c$ — Compressor isentropic efficiency (fraction)
- $W$ — Work input rate (kW)
- $COP_L$ — Cooling coefficient of performance (–)

This subcritical R134a example fixes condenser subcooling at 3 K. Superheat is measured above the nominal evaporation temperature. The low-side pressure falls by the selected fraction across the cooled section. All modelled enthalpy rise to the compressor inlet is useful refrigeration. External pipe heating would require a separate evaporator outlet state and a different useful enthalpy rise.

The browser uses third-degree fits to CoolProp data for suction enthalpy, ideal rise and condenser outlet enthalpy. The four coordinates are offsets from −5 °C, 40 °C, 5 K and two percentage points of pressure loss. Compare the fit against direct fluid calls in the lab. Use the stated ranges only. The reversible COP uses the two nominal saturation temperatures as an ideal benchmark.

### Derivation

**Recover the inlet flash fraction**

Let hf and hg be the saturated liquid and vapour enthalpies at evaporator entry. With h₄ = h₃ and two phases present, h₃ = (1 − x₄)hf + x₄hg. Solving gives x₄ = (h₃ − hf)/(hg − hf). For negligible evaporator pressure loss, useful cooling per kilogram is (1 − x₄)(hg − hf) + (h₁ − hg). The last term credits useful superheating.

**Introduce volumetric capacity**

Denote swept volume per second by V and volumetric efficiency by ηv. At suction specific volume v₁ the actual mass flow is ηvV/v₁. Combining with the evaporator balance gives a maximum cooling duty of ηvV(h₁ − h₃)/v₁ for the stipulated states and available displacement. The ratio (h₁ − h₃)/v₁ has units of kJ per cubic metre of suction vapour.

**Add an independent drive constraint**

At available shaft power W the compressor can pass at most Wηc/(h₂s − h₁) under the model assumptions. Compare that rate with the volumetric bound and multiply the smaller rate by useful cooling per kilogram. The coefficient of performance alone cannot identify which constraint binds. A change in density may alter installed capacity while leaving the ratio of heat to work nearly unchanged. This is why a compressor selection chart reporting only efficiency at a single nominal condition cannot establish the available process cooling rate.

The throttle has h₄ = h₃. The useful enthalpy gain per kilogram is therefore h₁ − h₃. Divide the requested heat removal by that rise to obtain circulation.

Hold inlet entropy fixed to obtain h₂s at condenser pressure. Divide ideal rise by compressor efficiency and multiply by circulation to recover power.

Sum input power and cooling to find heat rejection. Independently form m(h₂ − h₃) using actual discharge enthalpy. Any discrepancy indicates inconsistent state indexing or a missing external heat flow.

### Does more superheat always improve refrigeration performance?

A compressor takes in refrigerant at 400 kJ/kg and discharges it at 440 kJ/kg. The expansion valve outlet is at 250 kJ/kg. Initially the suction line is insulated, so useful cooling is 150 kJ/kg and the cooling coefficient of performance is 150/40 = 3.75. Suppose the suction line now gains 10 kJ/kg from a warm machine room outside the refrigerated space. The evaporator outlet stays at 400 kJ/kg, compressor inlet rises to 410 kJ/kg and the new discharge is measured at 455 kJ/kg. The true useful cooling remains 150 kJ/kg while work increases to 45 kJ/kg. The useful coefficient falls to 3.33. Using compressor inlet enthalpy for the evaporator outlet would yield 160/45 = 3.56. Locate the sensors on a piping diagram before interpreting a measured superheat change as useful refrigeration.

**Test a proposed 100 kW duty against displacement**

Use −5 °C evaporation, 40 °C condensation, 5 K useful superheat, 3 K subcooling, zero pressure loss and 75% compressor efficiency. Assume a machine sweeping 0.050 m³/s with 80% volumetric efficiency and 30 kW of available shaft power. Direct CoolProp calls for R134a give v₁ = 0.084888 m³/kg, h₁ = 400.02 and h₃ = 251.94 kJ/kg.

**Compare the two capacities**

The 100 kW request requires 100/148.08 = 0.6753 kg/s. The compressor can admit only 0.80 × 0.050/0.084888 = 0.4712 kg/s. Its specific shaft requirement is (430.59 − 400.02)/0.75 = 40.76 kJ/kg, so motor capacity alone could support about 0.736 kg/s. Displacement controls the result.

**Quantify the redesign**

At these states the machine delivers about 69.8 kW and draws only 19.2 kW. Achieving 100 kW requires approximately 0.6753 × 0.084888/0.80 = 0.0717 m³/s swept volume, about 43% more than installed. A larger motor alone cannot close the gap. Reassess displacement, acceptable evaporation temperature and heat-transfer area together. The result holds the refrigerant states fixed. In service the suction pressure will respond to changes in compressor capacity, and the new equilibrium must be checked.

### The evaporator ends before the compressor

A suction line passes through a warm machinery room. The refrigerant gains enthalpy between the evaporator outlet and the compressor inlet, while pressure also falls. A calculation that assigns all of the suction superheat to useful cooling credits heat picked up outside the refrigerated space. Mark the evaporator inlet and outlet separately from compressor suction and discharge. Check mass flow, compressor electricity, fan demand and any defrost periods on the same time base. Compare refrigerant duty with the chilled-water side after accounting for pump location. Keep shaft and system coefficients of performance distinct.

### Check your reasoning

**Refrigerant at 2 kg/s enters the evaporator at 250 kJ/kg, leaves at 400 and reaches the compressor at 410. Does the room receive 320 kW of cooling?**

- Useful enthalpy rise = 400 − 250 = 150 kJ/kg.
- Evaporator cooling = 2 × 150 = 300 kW.
- Suction-line pickup = 2 × (410 − 400) = 20 kW. The compressor sees both loads.

Only 300 kW served the room. The remaining 20 kW came from outside its boundary.

**An adiabatic compressor takes vapour at 390 kJ/kg. Isentropic discharge is 430 kJ/kg and efficiency is 0.75. At 1.5 kg/s, is shaft demand 45 kW?**

- Ideal rise = 430 − 390 = 40 kJ/kg.
- Actual rise = 40 ÷ 0.75 = 53.33 kJ/kg.
- Shaft power = 1.5 × 40 ÷ 0.75 = 80 kW.

Multiplying by efficiency gives 45 kW, below even the ideal 60 kW. For compression divide ideal work by efficiency.

**A 600 kW chiller needs 150 kW of compressor electricity and 30 kW for pumps and fans. Will a replacement with compressor COP 5 and 70 kW auxiliaries save electricity?**

- Existing total = 150 + 30 = 180 kW. System COP = 3.33.
- Replacement compressor = 600 ÷ 5 = 120 kW. Total = 190 kW.
- System COP becomes 600 ÷ 190 = 3.16. Demand rises by 10 kW.

The compressor improves while the plant uses more electricity for the same cooling.

**Find cooling cop (–).**

Evaporating temperature 5 °C · Condensing temperature 40 °C · Superheat above nominal evaporation 5 K · Suction pressure loss 2 % · Isentropic efficiency 75 % · Useful cooling 100 kW

#### 1. Evaporator offset

Measure evaporation temperature relative to −5 °C.

$$
u=T_e+5
$$

$$
u=5+5
$$

$$
u=10\,\mathrm{K}
$$

$T_e$ · Evaporating temperature · $5\,{}^\circ\mathrm{C}$

#### 2. Condenser offset

Measure condensing temperature relative to 40 °C.

$$
v=T_c-40
$$

$$
v=40-40
$$

$$
v=0\,\mathrm{K}
$$

$T_c$ · Condensing temperature · $40\,{}^\circ\mathrm{C}$

#### 3. Superheat offset

Use the deviation from 5 K of superheat.

$$
w=S-5
$$

$$
w=5-5
$$

$$
w=0\,\mathrm{K}
$$

$S$ · Superheat above nominal evaporation · $5\,\mathrm{K}$

#### 4. Loss offset

Express the departure from the 2% reference loss in percentage points.

$$
y=100\,d-2
$$

$$
y=100\times 0.02-2
$$

$$
y=0\,\mathrm{points}
$$

$d$ · Suction pressure loss · $2\% = 0.02$

#### 5. Suction enthalpy

Evaluate suction enthalpy from the local refrigerant property fit. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_1=A_0+A_1+A_2+A_3
$$

$$
h_1=400.1558+6.186411-0.08316677-0.007206229
$$

$$
h_1\approx 406.252\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $10\,\mathrm{K}$  
$w$ · Superheat offset · $0\,\mathrm{K}$  
$y$ · Loss offset · $0\,\mathrm{points}$

#### 6. Ideal enthalpy rise

Use the fitted isentropic enthalpy rise before correcting for compressor losses. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
\Delta{h}_s=A_0+A_1+A_2+A_3
$$

$$
\Delta{h}_s=31.09039-8.124301+0.3454476-0.01524749
$$

$$
\Delta{h}_s\approx 23.2963\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $10\,\mathrm{K}$  
$v$ · Condenser offset · $0\,\mathrm{K}$  
$w$ · Superheat offset · $0\,\mathrm{K}$  
$y$ · Loss offset · $0\,\mathrm{points}$

#### 7. Condenser liquid

Find liquid enthalpy at the condenser exit. Throttling preserves that value at the evaporator inlet. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_3=A_0+A_1+A_2+A_3
$$

$$
h_3=251.9417+0+0+0
$$

$$
h_3\approx 251.942\,\mathrm{kJ/kg}
$$

$v$ · Condenser offset · $0\,\mathrm{K}$

#### 8. Refrigerant flow

The enthalpy gained per kilogram sets the refrigerant circulation rate.

$$
m=\frac{Q_L}{h_1-h_3}
$$

$$
m=\frac{100}{406.2518-251.9417}
$$

$$
m\approx 0.648046\,\mathrm{kg/s}
$$

$Q_L$ · Useful cooling · $100\,\mathrm{kW}$  
$h_1$ · Suction enthalpy · $406.251809\,\mathrm{kJ/kg}$  
$h_3$ · Condenser liquid · $251.941729\,\mathrm{kJ/kg}$

#### 9. Compressor power

Divide the ideal work rate by the compressor efficiency.

$$
W=\frac{m\,\Delta{h}_s}{\eta_c}
$$

$$
W=\frac{0.6480458\times 23.29629}{0.75}
$$

$$
W\approx 20.1294\,\mathrm{kW}
$$

$m$ · Refrigerant flow · $0.648045805\,\mathrm{kg/s}$  
$\Delta{h}_s$ · Ideal enthalpy rise · $23.2962877\,\mathrm{kJ/kg}$  
$\eta_c$ · Isentropic efficiency · $75\% = 0.75$

#### 10. Cooling COP

Compare the useful refrigeration duty with the required shaft power.

$$
COP_L=\frac{Q_L}{W}
$$

$$
COP_L=\frac{100}{20.12942}
$$

$$
COP_L\approx 4.96785
$$

$Q_L$ · Useful cooling · $100\,\mathrm{kW}$  
$W$ · Compressor power · $20.1294154\,\mathrm{kW}$

A warmer evaporator narrows the pressure lift. Less work is needed for a unit of cooling at this operating point.

**Find condenser duty (kW).**

Evaporating temperature 0 °C · Condensing temperature 50 °C · Superheat above nominal evaporation 8 K · Suction pressure loss 4 % · Isentropic efficiency 70 % · Useful cooling 180 kW

#### 1. Evaporator offset

Measure evaporation temperature relative to −5 °C.

$$
u=T_e+5
$$

$$
u=0+5
$$

$$
u=5\,\mathrm{K}
$$

$T_e$ · Evaporating temperature · $0\,{}^\circ\mathrm{C}$

#### 2. Condenser offset

Measure condensing temperature relative to 40 °C.

$$
v=T_c-40
$$

$$
v=50-40
$$

$$
v=10\,\mathrm{K}
$$

$T_c$ · Condensing temperature · $50\,{}^\circ\mathrm{C}$

#### 3. Superheat offset

Use the deviation from 5 K of superheat.

$$
w=S-5
$$

$$
w=8-5
$$

$$
w=3\,\mathrm{K}
$$

$S$ · Superheat above nominal evaporation · $8\,\mathrm{K}$

#### 4. Loss offset

Express the departure from the 2% reference loss in percentage points.

$$
y=100\,d-2
$$

$$
y=100\times 0.04-2
$$

$$
y=2\,\mathrm{points}
$$

$d$ · Suction pressure loss · $4\% = 0.04$

#### 5. Suction enthalpy

Evaluate suction enthalpy from the local refrigerant property fit. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_1=A_0+A_1+A_2+A_3
$$

$$
h_1=400.1558+5.831958+0.04828578+0.0003874204
$$

$$
h_1\approx 406.036\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $5\,\mathrm{K}$  
$w$ · Superheat offset · $3\,\mathrm{K}$  
$y$ · Loss offset · $2\,\mathrm{points}$

#### 6. Ideal enthalpy rise

Use the fitted isentropic enthalpy rise before correcting for compressor losses. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
\Delta{h}_s=A_0+A_1+A_2+A_3
$$

$$
\Delta{h}_s=31.09039+2.790575-0.08077566+0.003559807
$$

$$
\Delta{h}_s\approx 33.8037\,\mathrm{kJ/kg}
$$

$u$ · Evaporator offset · $5\,\mathrm{K}$  
$v$ · Condenser offset · $10\,\mathrm{K}$  
$w$ · Superheat offset · $3\,\mathrm{K}$  
$y$ · Loss offset · $2\,\mathrm{points}$

#### 7. Condenser liquid

Find liquid enthalpy at the condenser exit. Throttling preserves that value at the evaporator inlet. The four contributions group the constant, linear, quadratic and cubic terms of the polynomial in the Python example.

$$
h_3=A_0+A_1+A_2+A_3
$$

$$
h_3=251.9417+14.76249+0.2423526+0.01719571
$$

$$
h_3\approx 266.964\,\mathrm{kJ/kg}
$$

$v$ · Condenser offset · $10\,\mathrm{K}$

#### 8. Refrigerant flow

The enthalpy gained per kilogram sets the refrigerant circulation rate.

$$
m=\frac{Q_L}{h_1-h_3}
$$

$$
m=\frac{180}{406.0364-266.9638}
$$

$$
m\approx 1.29429\,\mathrm{kg/s}
$$

$Q_L$ · Useful cooling · $180\,\mathrm{kW}$  
$h_1$ · Suction enthalpy · $406.036402\,\mathrm{kJ/kg}$  
$h_3$ · Condenser liquid · $266.96377\,\mathrm{kJ/kg}$

#### 9. Compressor power

Divide the ideal work rate by the compressor efficiency.

$$
W=\frac{m\,\Delta{h}_s}{\eta_c}
$$

$$
W=\frac{1.294288\times 33.80375}{0.7}
$$

$$
W\approx 62.5025\,\mathrm{kW}
$$

$m$ · Refrigerant flow · $1.29428771\,\mathrm{kg/s}$  
$\Delta{h}_s$ · Ideal enthalpy rise · $33.8037474\,\mathrm{kJ/kg}$  
$\eta_c$ · Isentropic efficiency · $70\% = 0.7$

#### 10. Cooling COP

Compare the useful refrigeration duty with the required shaft power.

$$
COP_L=\frac{Q_L}{W}
$$

$$
COP_L=\frac{180}{62.50254}
$$

$$
COP_L\approx 2.87988
$$

$Q_L$ · Useful cooling · $180\,\mathrm{kW}$  
$W$ · Compressor power · $62.5025357\,\mathrm{kW}$

#### 11. Condenser duty

The condenser must reject both the cooling duty and the work input.

$$
Q_H=Q_L+W
$$

$$
Q_H=180+62.50254
$$

$$
Q_H\approx 242.503\,\mathrm{kW}
$$

$Q_L$ · Useful cooling · $180\,\mathrm{kW}$  
$W$ · Compressor power · $62.5025357\,\mathrm{kW}$

The condenser rejects the fixed cooling load plus compressor input. Increasing the discharge pressure raises that second contribution.

### Study task

Use paired evaporator-outlet and suction measurements to estimate line heat gain. Test whether the inferred gain rises with ambient temperature after controlling for refrigerant mass flow.

Compressor duty and coefficient of performance at equal cooling duty.

[CoolProp · Fluid states and saturation calls](https://coolprop.org/coolprop/HighLevelAPI.html) · [NIST Chemistry WebBook · Thermophysical properties](https://webbook.nist.gov/chemistry/fluid/)

## ESF13 · Industrial heat pumps

Can a high-COP heat pump still miss the heating target?

### Start with the return line

A food plant wants to replace steam injection in a hot-water loop. The wash station takes water at 85 °C and returns it at 65 °C. At a steady 1,200 kW, the circulating water rate would be 1,200 divided by the product of 4.18 and 20, or 14.35 kg/s. That number belongs on the hot side of the drawing. A separate stream of warm water from a process cooler runs at 20 kg/s and enters the heat-pump evaporator at 40 °C.

The operators can tolerate a 10 K drop across that evaporator. The heat available from each kilogram is therefore 41.8 kJ. An engineer looking only at the 40 °C inlet might assume a hotter process stream would release more energy. In this exercise the permissible temperature drop moves with the inlet, so the quantity available stays at 836 kW. The higher inlet temperature changes the work required to move that heat. If the plant instead specified a fixed return temperature, both effects would occur together.

![The source stream enters at 40 °C. A 10 K maximum drop sets the available heat. The refrigerant evaporates at 25 °C and condenses at 90 °C. States 1 to 4 follow the refrigerant loop.](ESF13_equipment.svg)

The source stream enters at 40 °C. A 10 K maximum drop sets the available heat. The refrigerant evaporates at 25 °C and condenses at 90 °C. States 1 to 4 follow the refrigerant loop.

### Trace the refrigerant between the water circuits

In the evaporator, a pressure low enough for boiling lets the refrigerant absorb heat across the coldest part of the water profile. The compressor raises vapour pressure so that condensation can occur above the hottest process water. Liquid leaving the condenser then passes through a restriction. The pressure falls, part of the liquid flashes and the resulting mixture can absorb heat again. Follow a kilogram around the closed loop and its net enthalpy change is zero. The heat it gives the wash loop includes energy supplied by the motor.

For the chosen setpoints the coldest permissible source outlet is 30 °C. The evaporator boils at 25 °C, while the condenser rejects heat at 90 °C. The compressor faces a 65 K temperature lift even though the difference between the incoming source and the requested hot supply is only 45 K. Using that smaller difference in a reversible performance calculation implicitly removes the water cooling range and both terminal approaches. It gives a designer an optimistic electricity budget before a compressor has been selected.

![The source heat budget. The evaporator draws heat from water. Compressor power adds to the evaporator duty to supply the process.](ESF13_detail.svg)

The source heat budget. The evaporator draws heat from water. Compressor power adds to the evaporator duty to supply the process.

**How much backup remains when source flow drops to 12 kg/s?**

Keep case A temperatures, lift and model COP fixed. Assume that compressor capacity does not bind. At 20 kg/s the system extracts only 770.43 kW of the available 836 kW. The actual outlet is 30.78 °C if all water passes through. At 12 kg/s it reaches 30 °C.

#### 1. Check the available source

Limit water cooling to 10 K. Use a heat capacity of 4.18 kJ/(kg K).

$$
Q_{s,\max}=\dot m c_p\Delta T
$$

$$
Q_{s,\max}=12(4.18)(10)
$$

$$
Q_{s,\max}=501.6\,\mathrm{kW}
$$



#### 2. Calculate the maximum useful heat

Compressor input supplies the difference between condenser and evaporator duties. Heat delivery cannot exceed demand.

$$
Q_H=\min\left(D,\frac{Q_{s,\max}}{1-1/COP}\right)
$$

$$
Q_H=\min\left(1200,\frac{501.6}{1-1/2.79346}\right)
$$

$$
Q_H\approx781.28\,\mathrm{kW}
$$



#### 3. Size the shortfall for this hour

The missing 418.72 kW is useful heat. The backup fuel or electrical input depends on the selected backup equipment. A larger compressor alone cannot unlock extra source heat.

$$
Q_b=D-Q_H
$$

$$
Q_b=1200-781.28
$$

$$
Q_b\approx418.72\,\mathrm{kW}
$$



### Find the change in slope on the flow curve

Start the flow sweep well below 20 kg/s. Each additional kilogram per second brings another 41.8 kW to the evaporator. At the fixed heating coefficient of performance of 2.7935, each kilowatt extracted carries about 0.558 kW of compressor input with it. The heating curve climbs by approximately 65.1 kW per added kilogram per second. At 15 kg/s it reaches 976.6 kW, leaving the existing heater responsible for 223.4 kW at the wash station.

The slope drops to zero at 18.43 kg/s. Above that threshold the wash loop has everything it requested. At 20 kg/s the source supplies about 770.4 kW, so its actual cooling is 9.22 K. Its outlet reaches 30.78 °C and the terminal difference from boiling is now 5.78 K. This calculation closes a physical loop that a flat output curve can hide. The source has spare thermal capacity and a constant evaporating setpoint leaves some potential compressor savings unused.

![At 18.43 kg/s, the pump can meet 1,200 kW. Further source flow cannot increase useful delivery.](ESF13_study.svg)

At 18.43 kg/s, the pump can meet 1,200 kW. Further source flow cannot increase useful delivery.

### Change the wash specification carefully

Suppose process testing permits a 75 °C supply. For an isolated equipment comparison keep the 1,200 kW service fixed by changing the water circulation or return condition. With the original 40 °C source the revised lift is 55 K. The model gives a heating coefficient of 3.2105 and electrical demand of 373.8 kW at full output. The input reduction of 55.8 kW has to appear somewhere else in the first law. The evaporator must now extract about 826.2 kW.

At 20 kg/s there is enough source flow, but only narrowly. The minimum has risen to 19.77 kg/s. At 15 kg/s the same change in setpoint reduces attainable output to 910.7 kW. The backup heater assumes more duty even though the compressor uses less electricity. Before publishing an expected saving, write down how the plant will supply that difference. A change in supply temperature may also alter wash duration, product quality or total demand, which must be established in a separate process trial.

### Distinguish a weak source from a fouled exchanger

A measured drop in output can have several causes. An evaporator with insufficient circulation often shows a large water temperature fall. An exchanger losing conductance may show a wider gap between water and refrigerant even at normal flow. Calculate source duty from matched inlet and outlet readings, infer the boiling temperature from the local refrigerant pressure, and track duty divided by the logarithmic mean driving difference. Compare periods with similar operating conditions and inspect the effect of pressure loss on the inferred saturation temperature.

Close the condenser balance independently using hot-water measurements and electrical input. A persistent mismatch can point to a bypass around a temperature sensor or motor losses outside the chosen boundary. A closed balance with a falling conductance estimate shifts attention toward the heat-transfer surface. Request a compressor performance map at the observed suction and discharge conditions before attributing the entire shortfall to fouling. A speed or displacement limit would change the recommended intervention.

### Check whether the source and sink coincide

A wash cycle needs 1,200 kW for one hour. The waste stream carries 800 kW for an hour, but it starts 30 minutes later. At a heating COP of three the stream can support the entire heat pump during the overlap. Without storage, only 600 kWh of the wash duty can come from the pump. Another 600 kWh must arrive from a different source.

The daily heat totals would have suggested full coverage. Reconstruct simultaneous duty using the shorter of the source and demand sampling intervals where possible. Within each interval cap heat extraction by the allowable outlet temperature, then cap the delivered heat by the compressor map and user demand. Test a loss of source flow while the sink is still drawing its peak. This is the event that sets the required backup capacity.

### Compare the worked cases

At 20 kg/s, available source water exceeds the minimum required. The compressor supplies the difference between delivered heat and extraction.

The source limits output to about 780 kW despite the higher demand. The shortfall requires a second heat source, even with spare compressor capacity.

**Case A**

Process supply 85 °C · Source inlet 40 °C · Source water 20 kg/s · Carnot fraction 50 % · Heat demand 1200 kW

#### 1. Refrigerant lift

Include both exchanger approaches and the 10 K source cooling range.

$$
\Delta{T}=T_s-T_i+20
$$

$$
\Delta{T}=85-40+20
$$

$$
\Delta{T}=65\,\mathrm{K}
$$

$T_s$ · Process supply · $85\,{}^\circ\mathrm{C}$  
$T_i$ · Source inlet · $40\,{}^\circ\mathrm{C}$

#### 2. Heating COP

Convert the sink temperature to kelvin and add the 5 K hot approach. Apply the specified fraction of reversible performance.

$$
COP_H=\frac{\left(T_s+278.15\right)\,\phi}{\Delta{T}}
$$

$$
COP_H=\frac{\left(85+278.15\right)\times 0.5}{65}
$$

$$
COP_H\approx 2.79346
$$

$T_s$ · Process supply · $85\,{}^\circ\mathrm{C}$  
$\phi$ · Carnot fraction · $50\% = 0.5$  
$\Delta{T}$ · Refrigerant lift · $65\,\mathrm{K}$

#### 3. Source limit

Cool water by 10 K at a heat capacity of 4.18 kJ/(kg K).

$$
Q_L=m\,4.18\,10
$$

$$
Q_L=20\times 4.18\times 10
$$

$$
Q_L=836\,\mathrm{kW}
$$

$m$ · Source water · $20\,\mathrm{kg/s}$

#### 4. Heat pump duty

Compare demand with the condenser output possible from the available source heat.

$$
Q_H=\min\left(D,\,\frac{Q_L\,COP_H}{COP_H-1}\right)
$$

$$
Q_H=\min\left(1200,\,\frac{836\times 2.793462}{2.793462-1}\right)
$$

$$
Q_H=1200\,\mathrm{kW}
$$

$D$ · Heat demand · $1200\,\mathrm{kW}$  
$Q_L$ · Source limit · $836\,\mathrm{kW}$  
$COP_H$ · Heating COP · $2.79346154$

#### 5. Electric input

Divide the delivered heating duty by the heating coefficient of performance.

$$
W=\frac{Q_H}{COP_H}
$$

$$
W=\frac{1200}{2.793462}
$$

$$
W\approx 429.575\,\mathrm{kW}
$$

$Q_H$ · Heat pump duty · $1200\,\mathrm{kW}$  
$COP_H$ · Heating COP · $2.79346154$

#### 6. Extracted heat

The evaporator supplies the share of heat that does not come from shaft work.

$$
Q_s=Q_H-W
$$

$$
Q_s=1200-429.5746
$$

$$
Q_s\approx 770.425\,\mathrm{kW}
$$

$Q_H$ · Heat pump duty · $1200\,\mathrm{kW}$  
$W$ · Electric input · $429.574556\,\mathrm{kW}$

#### 7. Supplemental heat

Only unmet heat demand goes to the backup heater.

$$
Q_b=D-Q_H
$$

$$
Q_b=1200-1200
$$

$$
Q_b=0\,\mathrm{kW}
$$

$D$ · Heat demand · $1200\,\mathrm{kW}$  
$Q_H$ · Heat pump duty · $1200\,\mathrm{kW}$

#### 8. Minimum source flow

Full coverage requires the evaporator duty divided by 41.8 kJ per kilogram of water.

$$
m_*=\frac{D\,\left(1-\frac{1}{COP_H}\right)}{41.8}
$$

$$
m_*=\frac{1200\times \left(1-\frac{1}{2.793462}\right)}{41.8}
$$

$$
m_*\approx 18.4312\,\mathrm{kg/s}
$$

$D$ · Heat demand · $1200\,\mathrm{kW}$  
$COP_H$ · Heating COP · $2.79346154$

**Case B**

Process supply 95 °C · Source inlet 30 °C · Source water 9 kg/s · Carnot fraction 44 % · Heat demand 1500 kW

#### 1. Refrigerant lift

Include both exchanger approaches and the 10 K source cooling range.

$$
\Delta{T}=T_s-T_i+20
$$

$$
\Delta{T}=95-30+20
$$

$$
\Delta{T}=85\,\mathrm{K}
$$

$T_s$ · Process supply · $95\,{}^\circ\mathrm{C}$  
$T_i$ · Source inlet · $30\,{}^\circ\mathrm{C}$

#### 2. Heating COP

Convert the sink temperature to kelvin and add the 5 K hot approach. Apply the specified fraction of reversible performance.

$$
COP_H=\frac{\left(T_s+278.15\right)\,\phi}{\Delta{T}}
$$

$$
COP_H=\frac{\left(95+278.15\right)\times 0.44}{85}
$$

$$
COP_H=1.9316
$$

$T_s$ · Process supply · $95\,{}^\circ\mathrm{C}$  
$\phi$ · Carnot fraction · $44\% = 0.44$  
$\Delta{T}$ · Refrigerant lift · $85\,\mathrm{K}$

#### 3. Source limit

Cool water by 10 K at a heat capacity of 4.18 kJ/(kg K).

$$
Q_L=m\,4.18\,10
$$

$$
Q_L=9\times 4.18\times 10
$$

$$
Q_L=376.2\,\mathrm{kW}
$$

$m$ · Source water · $9\,\mathrm{kg/s}$

#### 4. Heat pump duty

Compare demand with the condenser output possible from the available source heat.

$$
Q_H=\min\left(D,\,\frac{Q_L\,COP_H}{COP_H-1}\right)
$$

$$
Q_H=\min\left(1500,\,\frac{376.2\times 1.9316}{1.9316-1}\right)
$$

$$
Q_H\approx 780.021\,\mathrm{kW}
$$

$D$ · Heat demand · $1500\,\mathrm{kW}$  
$Q_L$ · Source limit · $376.2\,\mathrm{kW}$  
$COP_H$ · Heating COP · $1.9316$

#### 5. Electric input

Divide the delivered heating duty by the heating coefficient of performance.

$$
W=\frac{Q_H}{COP_H}
$$

$$
W=\frac{780.0214}{1.9316}
$$

$$
W\approx 403.821\,\mathrm{kW}
$$

$Q_H$ · Heat pump duty · $780.021383\,\mathrm{kW}$  
$COP_H$ · Heating COP · $1.9316$

#### 6. Extracted heat

The evaporator supplies the share of heat that does not come from shaft work.

$$
Q_s=Q_H-W
$$

$$
Q_s=780.0214-403.8214
$$

$$
Q_s=376.2\,\mathrm{kW}
$$

$Q_H$ · Heat pump duty · $780.021383\,\mathrm{kW}$  
$W$ · Electric input · $403.821383\,\mathrm{kW}$

#### 7. Supplemental heat

Only unmet heat demand goes to the backup heater.

$$
Q_b=D-Q_H
$$

$$
Q_b=1500-780.0214
$$

$$
Q_b\approx 719.979\,\mathrm{kW}
$$

$D$ · Heat demand · $1500\,\mathrm{kW}$  
$Q_H$ · Heat pump duty · $780.021383\,\mathrm{kW}$

#### 8. Minimum source flow

Full coverage requires the evaporator duty divided by 41.8 kJ per kilogram of water.

$$
m_*=\frac{D\,\left(1-\frac{1}{COP_H}\right)}{41.8}
$$

$$
m_*=\frac{1500\times \left(1-\frac{1}{1.9316}\right)}{41.8}
$$

$$
m_*\approx 17.3072\,\mathrm{kg/s}
$$

$D$ · Heat demand · $1500\,\mathrm{kW}$  
$COP_H$ · Heating COP · $1.9316$

### Find the boundary of full heating service

The lightest region includes operating points that need no supplemental heat. A higher delivery temperature increases the required compressor fraction, so a fixed useful duty can require less source heat. Check electrical demand before treating that change as an improvement.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF13_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Source water (kg/s) · 20 → 12

Process supply (°C) · 85 → 85

Supplemental heat (kW) · 0 → 418.717

[Map data](ESF13_map.csv)

### Predict the outcome

At fixed lift, what falls when source flow drops below its threshold?

At a fixed lift, below the source threshold, heat and compressor work fall together.

### Core equations

An industrial heat pump has two energy inputs. The motor supplies work and a waste stream supplies the rest. A quoted heating COP relates delivered heat to electrical work, yet its value alone tells us nothing about how much waste heat exists at the same time. At fixed output a more efficient machine actually needs a larger fraction of its heat from the source.

$$COP_H=\phi\frac{T_H}{T_H-T_L},\qquad Q_H=\min\left[D,\frac{m c_p\Delta T}{1-1/COP_H}\right]$$

- $COP_H$ — Heating coefficient of performance (–)
- $\phi$ — Fraction of reversible COP (–)
- $T_H,T_L$ — Condensing and evaporating temperatures (K)
- $Q_H,D$ — Delivered heat and required duty (kW)
- $m$ — Source flow (kg/s)
- $c_p$ — Source heat capacity (kJ/(kg K))
- $\Delta T$ — Available source cooling (K)

Assume the source water can cool by at most 10 K. Its heat capacity is 4.18 kJ/(kg K). Place the evaporation temperature 5 K below that limiting outlet and condensation 5 K above process supply. The refrigerant lift is therefore the difference between supply and source inlet plus 20 K. The approach is conservative when the source is only partly used.

Approximate actual COP as a fraction of the reversible heating COP. Use the source limit to bound delivered heat and clip at process demand. The model holds saturation setpoints fixed as source flow changes. It does not predict compressor displacement, discharge temperature or operating limits. Those require manufacturer performance maps. Verify that the chosen source is separate from any exchanger recovery already credited.

### Derivation

**Recover the reversible work bound**

Let W be net work delivered to the cycle and QL the positive heat extracted. The cyclic entropy balance gives QH/TH − QL/TL = Sgen. Substituting QL = QH − W yields W = QH(1 − TL/TH) + TL Sgen. Temperatures are in kelvin. Setting the nonnegative generation term to zero gives the least work at these fixed reservoir temperatures.

**Connect the reversible bound to the water loop**

Write C for the adopted heating COP. The empirical fraction φ multiplies the reversible value, so W/QH = (TH − TL)/(φ TH). With the stated terminal differences TH = 85 + 5 + 273.15 K and TL = 40 − 10 − 5 + 273.15 K. Subtracting gives 65 K. The motor fraction becomes 65/(0.50 × 363.15), approximately 0.358.

**Locate the two operating regions**

Each kilogram per second makes 41.8 kW available, while each kilowatt delivered needs 1 − 1/C kilowatts from that stream. Equating supply and demand gives the threshold mass flow D(1 − 1/C)/41.8. Below it, the derivative of delivered heat with respect to flow is 41.8C/(C − 1). Above it the derivative vanishes. The two expressions agree in value at the threshold but have different slopes.

For a reversible device, heat divided by absolute temperature is equal at the two reservoirs. Subtract source heat from sink heat to obtain work. Divide sink heat by work to derive the Carnot expression.

Substitute W = QH/COP into Qsource = QH − W. The resulting source requirement is QH(1 − 1/COP). Equate that to the maximum sensible cooling rate.

Solve for the heat ceiling and compare it with demand. Compute actual extraction from the smaller duty. The balance D − QH is supplemental heat and needs its own energy carrier.

### Could a higher COP increase the need for supplemental heat?

A plant requires 1,200 kW of hot water. A heat pump operating at a heating COP of 3 would draw 400 kW of electricity and require 800 kW of source heat. The available waste stream can supply only 600 kW during the peak. Since source heat equals delivered heat times (1 − 1/COP), the maximum heat pump output is 600 ÷ (1 − 1/3) = 900 kW. The balance of 300 kW must come from another source. Now suppose a different operating condition allows COP 4 while the recoverable source heat remains capped at 600 kW. The heat pump can deliver only 800 kW and needs 400 kW of backup heat. With resistance backup, combined electrical power stays at 600 kW in both cases. Identify the binding constraint before using a higher component COP to forecast a plant saving.

**Size a reference evaporator**

Consider a separate evaporator taking exactly 600 kW from water cooling from 40 to 30 °C. Assume uniform boiling at 25 °C and constant overall coefficient U = 0.80 kW/(m² K). The endpoint differences are 15 and 5 K. Integration of the local heat flux gives a logarithmic mean of 10/ln(15/5) = 9.10 K. Required area is 600/(0.80 × 9.10), about 82.4 m².

**Buy a tighter approach**

Raise the boiling temperature to 27 °C while keeping the water endpoints fixed. The terminal differences shrink to 13 and 3 K. The new mean is 10/ln(13/3) = 6.82 K, requiring 110.0 m². A two-kelvin improvement costs about 27.6 m² of added surface under these assumptions. Actual coefficients can vary with refrigerant flow, so repeat the estimate with the proposed exchanger geometry.

**Check the delivered service**

At 90 °C condensation and φ = 0.50 the COP rises from 2.7935 to 2.8821. With 600 kW extracted, compressor demand falls from 334.5 to 318.8 kW. Delivered heat also falls from 934.5 to 918.8 kW. If the original output is essential, include supplemental heat or redesign the source circuit before valuing the added area.

### Two projects claim the same waste heat

A condenser supplies both a direct preheater and the evaporator of a proposed heat pump. Both project teams use the full measured heat rejection as their source. Draw a single source balance, respecting the minimum return temperature and the exchanger approach. Log simultaneous flows through each branch and identify when the condenser actually runs. Determine whether the compressor map supports the required temperature lift at that operating point. When the source is scarce, report heat-pump output, supplemental duty and electrical import separately. A high nominal heating COP cannot create a missing source stream.

### Check your reasoning

**A process needs 1,200 kW of heat at a heating COP of 3. The source supplies at most 600 kW. Can the pump alone meet demand?**

- For the requested duty, electricity = 1,200 ÷ 3 = 400 kW. Source requirement = 800 kW.
- Available heat = 600 ÷ (1 − 1/3) = 900 kW.
- Pump electricity = 900 ÷ 3 = 300 kW. Supplementary heat = 300 kW.

The source binds before the target is met. Size backup against the remaining 300 kW of useful heat.

**A 900 kW source feeds a 300 kW direct preheater. A pump with COP 4 also draws from the same source. Can combined delivery reach 1,500 kW?**

- Residual source duty = 900 − 300 = 600 kW.
- Heat-pump delivery = 600 ÷ (1 − 1/4) = 800 kW, including 200 kW of electricity.
- Total service = 300 + 800 = 1100 kW, short by 400 kW.

A claim of 1,500 kW would allocate the preheater’s source heat twice.

**A model assumes heating COP 6.5 between refrigerant evaporation at 280 K and condensation at 340 K. Is that plausible for 680 kW of delivered heat?**

- The reversible ceiling is 340 ÷ (340 − 280) = 5.667.
- Minimum work = 680 × 60 ÷ 340 = 120 kW.
- Proposed work = 680 ÷ 6.5 = 104.6 kW, below the reversible minimum by 15.4 kW.

Reject the assumed COP for those reservoir temperatures. Recheck which temperature levels and service boundaries the vendor used.

**Find electric input (kW).**

Process supply 101 °C · Source inlet 40 °C · Source water 20 kg/s · Carnot fraction 50 % · Heat demand 1200 kW

#### 1. Refrigerant lift

Include both exchanger approaches and the 10 K source cooling range.

$$
\Delta{T}=T_s-T_i+20
$$

$$
\Delta{T}=101-40+20
$$

$$
\Delta{T}=81\,\mathrm{K}
$$

$T_s$ · Process supply · $101\,{}^\circ\mathrm{C}$  
$T_i$ · Source inlet · $40\,{}^\circ\mathrm{C}$

#### 2. Heating COP

Convert the sink temperature to kelvin and add the 5 K hot approach. Apply the specified fraction of reversible performance.

$$
COP_H=\frac{\left(T_s+278.15\right)\,\phi}{\Delta{T}}
$$

$$
COP_H=\frac{\left(101+278.15\right)\times 0.5}{81}
$$

$$
COP_H\approx 2.34043
$$

$T_s$ · Process supply · $101\,{}^\circ\mathrm{C}$  
$\phi$ · Carnot fraction · $50\% = 0.5$  
$\Delta{T}$ · Refrigerant lift · $81\,\mathrm{K}$

#### 3. Source limit

Cool water by 10 K at a heat capacity of 4.18 kJ/(kg K).

$$
Q_L=m\,4.18\,10
$$

$$
Q_L=20\times 4.18\times 10
$$

$$
Q_L=836\,\mathrm{kW}
$$

$m$ · Source water · $20\,\mathrm{kg/s}$

#### 4. Heat pump duty

Compare demand with the condenser output possible from the available source heat.

$$
Q_H=\min\left(D,\,\frac{Q_L\,COP_H}{COP_H-1}\right)
$$

$$
Q_H=\min\left(1200,\,\frac{836\times 2.340432}{2.340432-1}\right)
$$

$$
Q_H=1200\,\mathrm{kW}
$$

$D$ · Heat demand · $1200\,\mathrm{kW}$  
$Q_L$ · Source limit · $836\,\mathrm{kW}$  
$COP_H$ · Heating COP · $2.3404321$

#### 5. Electric input

Divide the delivered heating duty by the heating coefficient of performance.

$$
W=\frac{Q_H}{COP_H}
$$

$$
W=\frac{1200}{2.340432}
$$

$$
W\approx 512.726\,\mathrm{kW}
$$

$Q_H$ · Heat pump duty · $1200\,\mathrm{kW}$  
$COP_H$ · Heating COP · $2.3404321$

A higher supply temperature widens the lift. More compressor input is needed while the machine can still satisfy the requested heat.

**Find heat pump duty (kW).**

Process supply 95 °C · Source inlet 48 °C · Source water 9 kg/s · Carnot fraction 44 % · Heat demand 1500 kW

#### 1. Refrigerant lift

Include both exchanger approaches and the 10 K source cooling range.

$$
\Delta{T}=T_s-T_i+20
$$

$$
\Delta{T}=95-48+20
$$

$$
\Delta{T}=67\,\mathrm{K}
$$

$T_s$ · Process supply · $95\,{}^\circ\mathrm{C}$  
$T_i$ · Source inlet · $48\,{}^\circ\mathrm{C}$

#### 2. Heating COP

Convert the sink temperature to kelvin and add the 5 K hot approach. Apply the specified fraction of reversible performance.

$$
COP_H=\frac{\left(T_s+278.15\right)\,\phi}{\Delta{T}}
$$

$$
COP_H=\frac{\left(95+278.15\right)\times 0.44}{67}
$$

$$
COP_H\approx 2.45054
$$

$T_s$ · Process supply · $95\,{}^\circ\mathrm{C}$  
$\phi$ · Carnot fraction · $44\% = 0.44$  
$\Delta{T}$ · Refrigerant lift · $67\,\mathrm{K}$

#### 3. Source limit

Cool water by 10 K at a heat capacity of 4.18 kJ/(kg K).

$$
Q_L=m\,4.18\,10
$$

$$
Q_L=9\times 4.18\times 10
$$

$$
Q_L=376.2\,\mathrm{kW}
$$

$m$ · Source water · $9\,\mathrm{kg/s}$

#### 4. Heat pump duty

Compare demand with the condenser output possible from the available source heat.

$$
Q_H=\min\left(D,\,\frac{Q_L\,COP_H}{COP_H-1}\right)
$$

$$
Q_H=\min\left(1500,\,\frac{376.2\times 2.450537}{2.450537-1}\right)
$$

$$
Q_H\approx 635.552\,\mathrm{kW}
$$

$D$ · Heat demand · $1500\,\mathrm{kW}$  
$Q_L$ · Source limit · $376.2\,\mathrm{kW}$  
$COP_H$ · Heating COP · $2.45053731$

The 10 K cooling allowance fixes the source budget at a given flow. A warmer inlet reduces lift. At the higher COP each unit of delivered heat needs a larger share from the limited source.

### Study task

Compare an hourly source-constrained simulation with a calculation based on monthly totals. Quantify unmet heat on days when process cleaning continues after refrigeration shuts down.

An operating envelope for useful heat, lift and electricity demand.

[US DOE · Industrial heat pumps for steam and fuel savings](https://www.energy.gov/sites/prod/files/2014/05/f15/heatpump.pdf) · [MIT OpenCourseWare · Thermodynamics and Climate Change](https://ocw.mit.edu/courses/res-2-008-thermodynamics-and-climate-change-summer-2020/mitres-2-008su22_book.pdf)

## ESF14 · Heat integration and utility targets

Why does a plant need steam while rejecting waste heat?

### Read a process specification as a temperature profile

Consider a plant cooling a hot liquid from 200 to 90 °C while preparing a feed that enters at 40 °C and leaves at 140 °C. A second operation boils material at 120 °C. Assume that these three duties run continuously together. A sensible stream releases or absorbs heat over a temperature range. A boiling operation can absorb a large duty while staying at one temperature. This difference determines which part of the hot stream can serve each user.

Use the second worked setting, with a hot capacity rate of 10 kW/K and a cold capacity rate of 8 kW/K. Cooling releases 1,100 kW. Feed heating consumes 800 kW and boiling takes another 400 kW. A first-law calculation requires external heating to exceed external cooling by 100 kW. Many utility pairs satisfy that statement. To choose the smallest feasible pair, ask how much of the 1,100 kW is still available when the hot liquid reaches the last temperature at which it can boil the material.

![The hot stream cools from 200 to 90 °C. The cold stream warms from 40 to 140 °C and absorbs an extra 200 kW at 120 °C. The final deficit determines the heating target in this case.](ESF14_equipment.svg)

The hot stream cools from 200 to 90 °C. The cold stream warms from 40 to 140 °C and absorbs an extra 200 kW at 120 °C. The final deficit determines the heating target in this case.

### Choose one scale for comparing temperatures

At a minimum separation of 35 K, the liquid must be at least 155 °C to serve the boiling operation. It must also enter the final feed heater at 175 °C or hotter to reach the specified feed outlet. Add 35 K to every cold-side temperature on the drawing. A horizontal line at 155 on that scale now represents a hot stream at 155 °C and a cold stream at 120 °C. This lets us compare heat capacities at the same position on the drawing.

The shift changes where duties enter the account. It leaves every sensible temperature span and the latent heat unchanged. A convention that moves the hot streams down by half the separation and cold streams up by half gives the same spacings after a uniform translation. Record the chosen convention when reporting a pinch temperature. A contractor interpreting a shifted value as the measured boiling temperature could specify a completely different steam pressure for the vessel.

![A local heat match. Both inlet candidates have enough heat above 120 °C. Only one maintains at least 35 K of approach throughout the boiling section.](ESF14_detail.svg)

A local heat match. Both inlet candidates have enough heat above 120 °C. Only one maintains at least 35 K of approach throughout the boiling section.

**What hot inlet temperature would just sustain the proposed duty?**

Use a separate 7 kW/K stream for this 200 kW match. The proposed outlet at 170 °C inlet is hypothetical. Each proposed inlet represents a different upstream heat allocation. The maximum duties are thermal limits for this match alone and assume sufficient transfer area.

#### 1. Find the coldest allowed hot outlet

The cold side stays at its boiling temperature. The hot outlet therefore sets the minimum separation.

$$
T_{h,o}^{\min}=T_b+\Delta T_{\min}
$$

$$
T_{h,o}^{\min}=120+35
$$

$$
T_{h,o}^{\min}=155\,{}^\circ\mathrm C
$$



#### 2. Test the colder candidate

Cooling the hot liquid farther would violate the specified approach. The remaining 95 kW must be obtained elsewhere or by changing the match.

$$
Q_{\max}=C_h(T_{h,i}-T_{h,o}^{\min})
$$

$$
Q_{\max}=7(170-155)
$$

$$
Q_{\max}=105\,\mathrm{kW}
$$



#### 3. Find the inlet threshold

The 190 °C candidate can supply 245 kW before the approach binds. Its outlet at the assigned duty is 161.43 °C. Check the rest of the cascade again after allocating the stream.

$$
T_{h,i}^{\min}=T_{h,o}^{\min}+\frac{Q}{C_h}
$$

$$
T_{h,i}^{\min}=155+\frac{200}{7}
$$

$$
T_{h,i}^{\min}\approx183.57\,{}^\circ\mathrm C
$$



### Reserve the hottest duty before spending the rest

Above 175 °C on the shifted scale, the hot liquid releases 250 kW. Through the next 20 K the two streams act together. Each kelvin releases 10 kW and consumes 8 kW, leaving another 40 kW available for lower users. The surplus immediately before boiling is 290 kW. The vessel requires 400 kW. Once the hot liquid falls below 155 °C there is no further opportunity to cover the missing 110 kW within the approach constraint.

The remaining hot range runs from 155 to 90 °C and supplies 650 kW. The feed still needs 640 kW below its actual 120 °C point. This leaves 10 kW to reject. The two regions can now each balance independently. The plant needs 110 kW of heating above the pinch and 10 kW of cooling below it. A proposed network with only 100 kW heating would require 10 kW from a temperature level at which the boiling duty is inaccessible.

![The horizontal jump withdraws latent duty. Cases differ in flow and load as well as approach.](ESF14_study.svg)

The horizontal jump withdraws latent duty. Cases differ in flow and load as well as approach.

### Build an exchanger network that proves feasibility

Send the hottest liquid through a final feed heater in countercurrent flow. A 160 kW transfer raises the feed from 120 to 140 °C and cools the liquid from 200 to 184 °C. Next pass the liquid through the process reboiler. It cools to 155 °C and supplies 290 kW. An external heating coil supplies the remaining 110 kW to the same boiling inventory. This arrangement reserves a hot end for the feed and a sufficiently warm outlet for the phase change.

Use the remaining liquid to preheat incoming feed from 40 to 120 °C. The 640 kW duty cools the liquid from 155 to 91 °C. The terminal differences are 35 and 51 K. A small cooler trims the liquid to 90 °C. Check the other exchangers in actual temperatures as well. The final feed heater has differences of 60 and 64 K. The reboiler has 64 and 35 K. Every terminal meets the specified minimum. The cascade has supplied a target and the constructed matches demonstrate how to reach it.

### Ask which surface is worth enlarging

Reduce the required separation to 34 K. The boiling threshold falls to 154 °C and one more kelvin of the hot liquid becomes available to the reboiler. That releases 10 kW, eliminating the trim cooler duty and taking hot utility to its first-law minimum. Reducing the specified separation further cannot remove another kilowatt of heating from this fixed set of duties. The net energy deficit has become the controlling constraint.

In a plant trial, measure the liquid temperature immediately after the reboiler and compare it with the boiling temperature inferred from vessel pressure and composition. A drifting boiling point can consume the single kelvin that justified the tighter design. Track the liquid flow and duty at the same time. A control bypass or fouled surface may alter the effective driving difference. Include cleaning allowances and control margin before assigning annual savings to the theoretical target.

### Test the direction of a match across the pinch

Consider a process already operating at its minimum heating and cooling targets. Divert 100 kW from a hot stream above the pinch to a cold stream below it. Above the pinch a cold demand now lacks 100 kW. Below the pinch a hot stream has lost a 100 kW sink. Restoring service requires an additional 100 kW of external heating and 100 kW of cooling.

The overall energy difference remains unchanged, which explains why a site balance misses the penalty. Return from shifted to actual temperatures before drawing an exchanger. At both ends check the specified minimum approach. For an isothermal duty, reserve the latent load at its transition temperature. Spreading it over an arbitrary interval changes where the cascade can first become negative.

### Compare the worked cases

The final raw deficit is deepest. Every recoverable kilowatt of hot duty is used. The remaining shortfall enters at the top of the cascade.

The latent sink sets the pinch. Heat below that sink cannot cover its requirement. Both hot and cold utilities remain positive.

**Case A**

Minimum approach 20 K · Hot capacity rate 7 kW/K · Cold capacity rate 9 kW/K · Isothermal duty at 120 °C 200 kW

#### 1. Surplus above cold target

The first shifted interval contains only the hot stream.

$$
R_1=C_h\,\left(60-\Delta{T}_{\min}\right)
$$

$$
R_1=7\times \left(60-20\right)
$$

$$
R_1=280\,\mathrm{kW}
$$

$C_h$ · Hot capacity rate · $7\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $20\,\mathrm{K}$

#### 2. Just above 120 °C sink

Carry the previous surplus into the next 20 K interval with both streams present.

$$
R_2=R_1+\left(C_h-C_c\right)\,20
$$

$$
R_2=280+\left(7-9\right)\times 20
$$

$$
R_2=240\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $280\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $7\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $9\,\mathrm{kW/K}$

#### 3. Raw cascade below latent withdrawal

Withdraw the isothermal load at its temperature level.

$$
R_3=R_2-L
$$

$$
R_3=240-200
$$

$$
R_3=40\,\mathrm{kW}
$$

$R_2$ · Just above 120 °C sink · $240\,\mathrm{kW}$  
$L$ · Isothermal duty at 120 °C · $200\,\mathrm{kW}$

#### 4. End of hot stream

Add the net release across the remaining overlap of the two streams.

$$
R_4=R_3+\left(C_h-C_c\right)\,\left(30+\Delta{T}_{\min}\right)
$$

$$
R_4=40+\left(7-9\right)\times \left(30+20\right)
$$

$$
R_4=-60\,\mathrm{kW}
$$

$R_3$ · Raw cascade below latent withdrawal · $40\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $7\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $9\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $20\,\mathrm{K}$

#### 5. Raw cascade outlet

Below the hot stream outlet only the cold stream consumes heat.

$$
R_5=R_4-C_c\,\left(50-\Delta{T}_{\min}\right)
$$

$$
R_5=\left(-60\right)-9\times \left(50-20\right)
$$

$$
R_5=-330\,\mathrm{kW}
$$

$R_4$ · End of hot stream · $-60\,\mathrm{kW}$  
$C_c$ · Cold capacity rate · $9\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $20\,\mathrm{K}$

#### 6. Minimum hot utility

Supply enough heat at the top to bring the lowest residual up to zero.

$$
Q_H=-\min\left(0,\,R_1,\,R_2,\,R_3,\,R_4,\,R_5\right)
$$

$$
Q_H=-\min\left(0,\,280,\,240,\,40,\,-60,\,-330\right)
$$

$$
Q_H=330\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $280\,\mathrm{kW}$  
$R_2$ · Just above 120 °C sink · $240\,\mathrm{kW}$  
$R_3$ · Raw cascade below latent withdrawal · $40\,\mathrm{kW}$  
$R_4$ · End of hot stream · $-60\,\mathrm{kW}$  
$R_5$ · Raw cascade outlet · $-330\,\mathrm{kW}$

#### 7. Minimum cold utility

After the hot utility correction the final surplus goes to cooling.

$$
Q_C=Q_H+R_5
$$

$$
Q_C=330+\left(-330\right)
$$

$$
Q_C=0\,\mathrm{kW}
$$

$Q_H$ · Minimum hot utility · $330\,\mathrm{kW}$  
$R_5$ · Raw cascade outlet · $-330\,\mathrm{kW}$

#### 8. Heat recovered

Subtract external cooling from the total heat released over 110 K.

$$
Q_R=110\,C_h-Q_C
$$

$$
Q_R=110\times 7-0
$$

$$
Q_R=770\,\mathrm{kW}
$$

$C_h$ · Hot capacity rate · $7\,\mathrm{kW/K}$  
$Q_C$ · Minimum cold utility · $0\,\mathrm{kW}$

**Case B**

Minimum approach 35 K · Hot capacity rate 10 kW/K · Cold capacity rate 8 kW/K · Isothermal duty at 120 °C 400 kW

#### 1. Surplus above cold target

The first shifted interval contains only the hot stream.

$$
R_1=C_h\,\left(60-\Delta{T}_{\min}\right)
$$

$$
R_1=10\times \left(60-35\right)
$$

$$
R_1=250\,\mathrm{kW}
$$

$C_h$ · Hot capacity rate · $10\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $35\,\mathrm{K}$

#### 2. Just above 120 °C sink

Carry the previous surplus into the next 20 K interval with both streams present.

$$
R_2=R_1+\left(C_h-C_c\right)\,20
$$

$$
R_2=250+\left(10-8\right)\times 20
$$

$$
R_2=290\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $250\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $10\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $8\,\mathrm{kW/K}$

#### 3. Raw cascade below latent withdrawal

Withdraw the isothermal load at its temperature level.

$$
R_3=R_2-L
$$

$$
R_3=290-400
$$

$$
R_3=-110\,\mathrm{kW}
$$

$R_2$ · Just above 120 °C sink · $290\,\mathrm{kW}$  
$L$ · Isothermal duty at 120 °C · $400\,\mathrm{kW}$

#### 4. End of hot stream

Add the net release across the remaining overlap of the two streams.

$$
R_4=R_3+\left(C_h-C_c\right)\,\left(30+\Delta{T}_{\min}\right)
$$

$$
R_4=\left(-110\right)+\left(10-8\right)\times \left(30+35\right)
$$

$$
R_4=20\,\mathrm{kW}
$$

$R_3$ · Raw cascade below latent withdrawal · $-110\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $10\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $8\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $35\,\mathrm{K}$

#### 5. Raw cascade outlet

Below the hot stream outlet only the cold stream consumes heat.

$$
R_5=R_4-C_c\,\left(50-\Delta{T}_{\min}\right)
$$

$$
R_5=20-8\times \left(50-35\right)
$$

$$
R_5=-100\,\mathrm{kW}
$$

$R_4$ · End of hot stream · $20\,\mathrm{kW}$  
$C_c$ · Cold capacity rate · $8\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $35\,\mathrm{K}$

#### 6. Minimum hot utility

Supply enough heat at the top to bring the lowest residual up to zero.

$$
Q_H=-\min\left(0,\,R_1,\,R_2,\,R_3,\,R_4,\,R_5\right)
$$

$$
Q_H=-\min\left(0,\,250,\,290,\,-110,\,20,\,-100\right)
$$

$$
Q_H=110\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $250\,\mathrm{kW}$  
$R_2$ · Just above 120 °C sink · $290\,\mathrm{kW}$  
$R_3$ · Raw cascade below latent withdrawal · $-110\,\mathrm{kW}$  
$R_4$ · End of hot stream · $20\,\mathrm{kW}$  
$R_5$ · Raw cascade outlet · $-100\,\mathrm{kW}$

#### 7. Minimum cold utility

After the hot utility correction the final surplus goes to cooling.

$$
Q_C=Q_H+R_5
$$

$$
Q_C=110+\left(-100\right)
$$

$$
Q_C=10\,\mathrm{kW}
$$

$Q_H$ · Minimum hot utility · $110\,\mathrm{kW}$  
$R_5$ · Raw cascade outlet · $-100\,\mathrm{kW}$

#### 8. Heat recovered

Subtract external cooling from the total heat released over 110 K.

$$
Q_R=110\,C_h-Q_C
$$

$$
Q_R=110\times 10-10
$$

$$
Q_R=1090\,\mathrm{kW}
$$

$C_h$ · Hot capacity rate · $10\,\mathrm{kW/K}$  
$Q_C$ · Minimum cold utility · $10\,\mathrm{kW}$

### Which temperature interval sets the target?

Change the latent withdrawal while holding the heat capacity rates fixed. At the reference rates the cold end can remain controlling, hiding the effect of approach. Switch to case B in the live model to examine a pinch at the latent load.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF14_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Minimum approach (K) · 20 → 35

Isothermal duty at 120 °C (kW) · 200 → 350

Minimum hot utility (kW) · 330 → 480

[Map data](ESF14_map.csv)

### Predict the outcome

Does increasing the approach always raise the hot target?

It cannot improve the unconstrained recovery target, but it can leave a total-energy-limited case unchanged. Watch which residual sets the minimum.

### Core equations

Energy surpluses cannot freely move up a temperature scale. A hot stream cools from 200 to 90 °C. A cold stream must rise from 40 to 140 °C and a separate sink requires latent heat at 120 °C. Shift the cold temperatures upward by the required minimum approach. Equal shifted temperatures then represent the smallest permitted physical separation.

$$R_j=R_{j-1}+(C_{h,j}-C_{c,j})\Delta T_j-L_j,\quad Q_H=\max(0,-\min_j R_j)$$

- $R_j$ — Raw residual leaving interval j (kW)
- $C_{h,j},C_{c,j}$ — Active hot and cold capacity rates (kW/K)
- $\Delta T_j$ — Descending interval width (K)
- $L_j$ — Latent withdrawal at interval end (kW)
- $Q_H$ — Minimum external heating (kW)

Move down through the shifted temperature intervals. Between consecutive boundaries, multiply the difference between active hot and cold capacity rates by the interval width. A positive balance can flow down into colder intervals. A deficit must be supplied from higher up. Apply the latent demand as a discrete withdrawal at its shifted temperature, recording both sides of the jump.

The most negative cumulative balance sets minimum heating. Add its magnitude at the top to prevent a negative cascade anywhere. The final residual is minimum cooling. A zero on the adjusted cascade indicates a pinch, possibly at a terminal point. These are thermodynamic targets. A real network must also meet area, metallurgy, cleanability and operating-schedule constraints.

### Derivation

**Construct the upper bound on recovery**

Call the minimum separation D in kelvin. The hot stream available above the boiling threshold supplies 10[200 − (120 + D)] kW. Of that supply, reserve 8(140 − 120) = 160 kW to finish sensible heating. The net resource for boiling is therefore 640 − 10D kW. The 400 kW latent demand requires external heat of at least 10D − 240 kW.

**Check the other residuals**

The total heat deficit gives a second bound of 100 kW. Above the latent step the balance grows because the hot capacity rate exceeds the cold rate. Below the step it grows again until the hot stream finishes. It then decreases to the outlet. The only candidates for the deepest deficit in this example are immediately below the step and at the outlet.

**Differentiate the active constraint**

The minimum external heating is the larger of 100 and 10D − 240. Their intersection is D = 34 K. Above it an extra kelvin of required approach raises both utilities by 10 kW. Below it the slope is zero. The identity QH − QC = 100 kW fixes cooling once heating is known. The derivative changes discontinuously even though both utility targets vary continuously.

Use the hot temperature scale and add the full approach D to all cold temperatures. From 200 to 140 + D only the hot stream contributes. The next interval spans 20 K with both streams active.

Subtract the latent demand at 120 + D. Both streams remain active for another 30 + D kelvin down to 90. Only the cold stream remains for 50 − D kelvin.

Initialize the cascade at zero, including the pre-withdrawal value. Raise the entire series by the deepest deficit. Check that recovered heat equals 110 times hot capacity rate minus the adjusted bottom residual.

### Why can a plant with surplus heat still require fuel?

A hot process stream releases 100 kW while cooling from 110 to 60 °C. A cold stream needs 80 kW to rise from 100 to 140 °C. Both heat-capacity rates are 2 kW/K and the required minimum approach is 10 K. On a total energy basis the plant has a 20 kW heat surplus. Yet even the hottest available process fluid, at 110 °C, can heat the cold stream only to 100 °C at that approach. The cold inlet is already there. No positive direct exchange is possible under these assumptions. External hot utility must provide the entire 80 kW, and the 100 kW hot stream still needs cooling. Shift the hot temperatures down 5 K and the cold temperatures up 5 K to verify that the ranges meet only at one point. A heat pump could change this result by adding work.

**Measure the area cost of the extra kelvin**

Compare the constructed network at 35 and 34 K. Assume all affected exchangers operate in counterflow with U = 0.40 kW/(m² K). The final feed heater stays unchanged. At 35 K, the reboiler mean difference is (64 − 35)/ln(64/35) = 48.05 K, giving 15.09 m². The preheater needs 640/(0.40 × 42.50) = 37.65 m². The terminal gaps in this estimate are measured on the original temperature scale.

**Reallocate ten kilowatts**

At 34 K the reboiler takes 300 kW and its mean difference drops to 47.43 K. Its area grows to 15.81 m². The preheater still supplies 640 kW, with terminal differences of 34 and 50 K. Its logarithmic mean falls to 41.49 K and its area rises to 38.57 m². Together the two units require about 1.64 m² more.

**Price the recovered heat**

At 6,000 simultaneous hours, 10 kW displaces 60 MWh per year. If delivered heating costs CAD 50/MWh and cooling costs CAD 5/MWh removed, annual savings are CAD 3,300. The tighter network is attractive only if the annualized incremental cost, including maintenance and control changes, stays below that amount. Use achievable hours after cleaning outages.

### When enough heat arrives too cold

A dryer has a warm exhaust stream with more total energy than a wash-water duty, but the wash line needs a high outlet temperature. List all hot and cold streams with supply temperatures, targets and heat-capacity rates. Split streams at phase changes and avoid counting the same exhaust both as a process source and a reduced utility load. Shift temperatures using a consistent minimum approach. Check the resulting network against actual outlet targets, pressure drop and cleaning access. Even a thermodynamically feasible recovery target may require an exchanger area that the site cannot accommodate.

### Check your reasoning

**A hot stream enters at 110 °C. A cold stream at 50 °C must reach 100 °C with a 15 K minimum approach. Its capacity rate is 6 kW/K. Can this source alone finish the duty?**

- Maximum cold outlet from the hot inlet is 110 − 15 = 95 °C.
- Requested duty = 6 × (100 − 50) = 300 kW.
- At most 6 × (95 − 50) = 270 kW can come from that source, even with ample capacity.

At least 30 kW of hotter service is required. Check the other terminal as well.

**A descending heat cascade has interval surpluses of −80, +120, −90 and +70 kW. Does the net surplus eliminate all heating?**

- Cumulative balances starting at zero are −80, 40, -50 and 20 kW.
- The lowest residual is −80 kW. Add 80 kW at the top so no interval becomes negative.
- The final residual is 80 + 20 = 100 kW of cold utility.

The plant needs both 80 kW of heating and 100 kW of cooling. Low-temperature surplus cannot supply a hotter deficit without upgrading.

**An ideal network needs 250 kW hot and 180 kW cold utility. An added exchanger transfers 50 kW across the pinch from above to below without changing process targets. Does utility consumption fall?**

- The upper region loses 50 kW available to its own sinks. Hot utility rises to 250 + 50 = 300 kW.
- The lower region gains the same 50 kW. Cold utility rises to 180 + 50 = 230 kW.
- Net difference remains 300 − 230 = 70 kW, equal to 250 − 180.

Net closure hides two increased utility duties. Inspect hot and cold targets independently.

**Find raw cascade below latent withdrawal (kW).**

Minimum approach 33 K · Hot capacity rate 7 kW/K · Cold capacity rate 9 kW/K · Isothermal duty at 120 °C 200 kW

#### 1. Surplus above cold target

The first shifted interval contains only the hot stream.

$$
R_1=C_h\,\left(60-\Delta{T}_{\min}\right)
$$

$$
R_1=7\times \left(60-33\right)
$$

$$
R_1=189\,\mathrm{kW}
$$

$C_h$ · Hot capacity rate · $7\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $33\,\mathrm{K}$

#### 2. Just above 120 °C sink

Carry the previous surplus into the next 20 K interval with both streams present.

$$
R_2=R_1+\left(C_h-C_c\right)\,20
$$

$$
R_2=189+\left(7-9\right)\times 20
$$

$$
R_2=149\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $189\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $7\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $9\,\mathrm{kW/K}$

#### 3. Raw cascade below latent withdrawal

Withdraw the isothermal load at its temperature level.

$$
R_3=R_2-L
$$

$$
R_3=149-200
$$

$$
R_3=-51\,\mathrm{kW}
$$

$R_2$ · Just above 120 °C sink · $149\,\mathrm{kW}$  
$L$ · Isothermal duty at 120 °C · $200\,\mathrm{kW}$

The approach shifts the interval boundaries. Recompute the heat available immediately before the latent withdrawal, then deduct the entire isothermal duty.

**Find minimum hot utility (kW).**

Minimum approach 35 K · Hot capacity rate 10.2 kW/K · Cold capacity rate 8 kW/K · Isothermal duty at 120 °C 400 kW

#### 1. Surplus above cold target

The first shifted interval contains only the hot stream.

$$
R_1=C_h\,\left(60-\Delta{T}_{\min}\right)
$$

$$
R_1=10.2\times \left(60-35\right)
$$

$$
R_1=255\,\mathrm{kW}
$$

$C_h$ · Hot capacity rate · $10.2\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $35\,\mathrm{K}$

#### 2. Just above 120 °C sink

Carry the previous surplus into the next 20 K interval with both streams present.

$$
R_2=R_1+\left(C_h-C_c\right)\,20
$$

$$
R_2=255+\left(10.2-8\right)\times 20
$$

$$
R_2=299\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $255\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $10.2\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $8\,\mathrm{kW/K}$

#### 3. Raw cascade below latent withdrawal

Withdraw the isothermal load at its temperature level.

$$
R_3=R_2-L
$$

$$
R_3=299-400
$$

$$
R_3=-101\,\mathrm{kW}
$$

$R_2$ · Just above 120 °C sink · $299\,\mathrm{kW}$  
$L$ · Isothermal duty at 120 °C · $400\,\mathrm{kW}$

#### 4. End of hot stream

Add the net release across the remaining overlap of the two streams.

$$
R_4=R_3+\left(C_h-C_c\right)\,\left(30+\Delta{T}_{\min}\right)
$$

$$
R_4=\left(-101\right)+\left(10.2-8\right)\times \left(30+35\right)
$$

$$
R_4=42\,\mathrm{kW}
$$

$R_3$ · Raw cascade below latent withdrawal · $-101\,\mathrm{kW}$  
$C_h$ · Hot capacity rate · $10.2\,\mathrm{kW/K}$  
$C_c$ · Cold capacity rate · $8\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $35\,\mathrm{K}$

#### 5. Raw cascade outlet

Below the hot stream outlet only the cold stream consumes heat.

$$
R_5=R_4-C_c\,\left(50-\Delta{T}_{\min}\right)
$$

$$
R_5=42-8\times \left(50-35\right)
$$

$$
R_5=-78\,\mathrm{kW}
$$

$R_4$ · End of hot stream · $42\,\mathrm{kW}$  
$C_c$ · Cold capacity rate · $8\,\mathrm{kW/K}$  
$\Delta{T}_{\min}$ · Minimum approach · $35\,\mathrm{K}$

#### 6. Minimum hot utility

Supply enough heat at the top to bring the lowest residual up to zero.

$$
Q_H=-\min\left(0,\,R_1,\,R_2,\,R_3,\,R_4,\,R_5\right)
$$

$$
Q_H=-\min\left(0,\,255,\,299,\,-101,\,42,\,-78\right)
$$

$$
Q_H=101\,\mathrm{kW}
$$

$R_1$ · Surplus above cold target · $255\,\mathrm{kW}$  
$R_2$ · Just above 120 °C sink · $299\,\mathrm{kW}$  
$R_3$ · Raw cascade below latent withdrawal · $-101\,\mathrm{kW}$  
$R_4$ · End of hot stream · $42\,\mathrm{kW}$  
$R_5$ · Raw cascade outlet · $-78\,\mathrm{kW}$

A greater hot-stream capacity rate fills the cascade more quickly. The most negative raw residual sets the minimum external heating demand.

### Study task

Sweep the minimum approach from 5 to 30 K. Estimate required area for feasible matches and compare annualized area cost with utility cost. Locate the lowest-cost feasible network.

Minimum hot and cold utilities with a temperature-feasible match.

[Cornell · Pinch analysis](https://design.cbe.cornell.edu/index.php?title=Pinch_analysis) · [US Department of Energy · Steam system resources](https://www.energy.gov/eere/ito/steam-systems)

## ESF15 · Flowsheet simulation and convergence

When is a converged flowsheet still wrong?

### Trace the water that visits the heater twice

A commissioning team watches a heater process 10 kg/s even though the incoming water meter reads only 3 kg/s. A splitter sends seven tenths of each pass through a cooler and back to the inlet mixer. The remaining three tenths leave as product. At steady state the product flow must equal the fresh feed because those are the only mass streams crossing the complete system boundary. The heater sees material on every pass and therefore handles a larger flow than either external line.

Imagine marking one kilogram as it enters. Under a uniform split, 0.70 kg of that material revisits the heater once, 0.49 kg revisits a second time and progressively smaller portions continue circulating. The sum of these visits, counting the first pass, is 1/(1 − 0.70) = 3.333 kilogram passes. Multiplying by fresh flow gives 10 kg/s. This material argument explains why a small uncertainty in the split becomes an expensive uncertainty in utility sizing as the return fraction rises.

![The recycle fraction acts on the entire heater outlet. The cooler restores the inlet temperature. Compare the guessed flow with the returned flow before closing the loop.](ESF15_equipment.svg)

The recycle fraction acts on the entire heater outlet. The cooler restores the inlet temperature. Compare the guessed flow with the returned flow before closing the loop.

### Separate the local and external heat accounts

Take the exercise conditions of water entering at 30 °C and 300 kPa, with a heater raising its temperature by 20 K. The cooler returns recycled liquid to 30 °C. Both mixer inlets therefore have equal specific enthalpy when pressure losses are neglected. Mixing changes mass flow without changing temperature. The entire 10 kg/s receives the same rise on every pass. At the selected constant heat capacity, heating requires 836 kW even though the product takes considerably less energy away.

The return cooler removes 7 × 4.18 × 20 = 585.2 kW. The product exports 3 × 4.18 × 20 = 250.8 kW above the incoming reference. Together these quantities account for the entire heater input. An energy meter encompassing both utilities might report their net difference, while an equipment supplier needs the gross rating of each exchanger. Reconcile both balances before blaming a discrepancy between an equipment report and a utility summary on a simulation error.

![From flow tolerance to heater error. The cooler restores the inlet temperature before the recycle rejoins makeup. The pump and heater see the combined flow.](ESF15_detail.svg)

From flow tolerance to heater error. The cooler restores the inlet temperature before the recycle rejoins makeup. The pump and heater see the combined flow.

**How tight must the flow residual be to limit the duty error to 5 kW?**

Start at zero flow and use unaccelerated fixed-point substitution. The next flow increment is the residual. Use a constant return fraction and 4.18 kJ/(kg K) for the liquid heat capacity.

#### 1. Find the limiting circulation

At steady state the non-returned fraction equals the makeup. This gives a heater duty of 836 kW at the stated temperature rise.

$$
F_*=\frac{M}{1-r}
$$

$$
F_*=\frac{3}{1-0.70}
$$

$$
F_*=10\,\mathrm{kg/s}
$$



#### 2. Convert the increment to missing duty

Each new increment is 70% of its predecessor. Sum the remaining series before converting flow to heat.

$$
\Delta Q_n=\frac{M r^n c_p\Delta T}{1-r}
$$

$$
\Delta Q_{10}=\frac{3(0.7)^{10}(4.18)(20)}{0.30}
$$

$$
\Delta Q_{10}\approx23.61\,\mathrm{kW}
$$



#### 3. Set a residual limit

At iteration 14 the increment is about 0.02035 kg/s. Iteration 15 is the first pass. Separately verify that the cooler can restore the assumed inlet temperature.

$$
\delta_{\max}=\frac{Q_{\rm tol}(1-r)}{c_p\Delta T}
$$

$$
\delta_{\max}=\frac{5(0.30)}{4.18(20)}
$$

$$
\delta_{\max}\approx0.01794\,\mathrm{kg/s}
$$



### Watch one calculation pass through the flowsheet

To solve the loop by successive substitution, choose a trial circulation. Compute the split, return the calculated recycle to the mixer and add the fresh feed to obtain a revised circulation. Starting at zero gives 3.00, 5.10 and 6.57 kg/s on the first three updates. Each pass incorporates another term of the material history. The resemblance to repeated visits is useful, but a solver iteration has no duration in seconds. Predicting the physical startup would require inventories, flow dynamics and controls.

After ten updates the calculated flow is 9.7175 kg/s. If the program now runs the splitter and mixer one more time, it proposes an increase of only 0.0847 kg/s. The difference from the exact 10 kg/s remains 0.2825 kg/s. The remaining correction includes every future increment, so a stopping rule based on one step underestimates the effect on heater duty. Express the missing flow as a thermal consequence. Here the gap is about 23.6 kW, large enough to matter in a close comparison.

![The slope on this logarithmic plot is the logarithm of the recycle fraction.](ESF15_study.svg)

The slope on this logarithmic plot is the logarithm of the recycle fraction.

### Use the equipment decision to choose a tolerance

Suppose the team needs heater predictions within 1 kW of the solution of these equations. At a 20 K rise, each kilogram per second contributes 83.6 kW. The circulation error budget is therefore 0.01196 kg/s. Only 30% of a circulation error appears as an external mass imbalance. The acceptable magnitude of that imbalance is about 0.00359 kg/s. This criterion ties the solver to an engineering requirement and can be checked without trusting its progress display.

Change the return fraction to 90%. The same 1 kW requirement and enthalpy rise now permit only a third of the previous balance residual. Near complete return, increasing the iteration count may be inefficient. In this linear example an exact algebraic substitution eliminates the loop altogether. In a more complicated plant, an acceleration method estimates a local slope and projects toward the intersection. Recompute all original unit balances at the projected state, especially when a proposed step crosses a phase boundary or changes which controller is active.

### Design a comparison that can locate the fault

In a second simulator begin with an open water path. Specify the pressures and temperatures at the two heater ends, impose the independently calculated 10 kg/s and record the enthalpy rise. Multiplying this difference by flow tests the property calculation without feedback. Compare that result with the constant-capacity model and the notebook reference calculation. Record the package name and the actual output from each run. If the independent simulator has yet to run, leave its comparison field open.

Restore the splitter and return cooler, then close the recycle with the original temperature specifications. If circulating flow agrees but heater duty changes, examine the calculated mixer enthalpy and return temperature. If the property comparison passes while product flow differs from makeup, investigate the split definition and convergence test first. Repeating the experiment in this order prevents a property discrepancy from being hidden by an opposing flow error. A close match in a single heat-duty cell cannot distinguish two compensating errors.

### What does the simulator actually converge to?

A converged water loop carrying 10 kg/s through a 20 K rise requires 836 kW if its assumed heat capacity is 4.18 kJ/(kg K). Repeating with an effective 4.25 gives 850 kW. Both calculations can satisfy their respective energy equations exactly. Tightening the recycle tolerance cannot remove that 14 kW difference.

To compare solvers, freeze the flows and temperatures first and ask each property package for the enthalpy rise between identical endpoints. Compare differences because the packages may assign different zero enthalpies. Next restore the recycle and compare flows, mixer enthalpies and net utility loads. In the limit of complete recycle with positive makeup and no outlet, steady mass closure is impossible. A numerical stopping rule cannot cure that process specification.

### Compare the worked cases

The next flow increment understates the circulation error by a factor of 3.33. Translate the missing flow into heater duty before deciding convergence.

Twenty-five updates still leave more than 7% error because the loop returns 90% of its flow. Compare that with the less strongly coupled case.

**Case A**

Recycle fraction 70 % · Fixed-point iterations 10 count · Fresh water 3 kg/s · Heat capacity 4.18 kJ/(kg K) · Heater rise 20 K

#### 1. Recycle split

Convert the reported recycle percentage to a fraction before taking powers.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{70}{100}
$$

$$
r=0.7
$$

$R_{\mathrm{pct}}$ · Recycle fraction (percentage points) · $70$

#### 2. True circulating flow

At steady state the purge must equal the fresh feed.

$$
F_*=\frac{M}{1-r}
$$

$$
F_*=\frac{3}{1-0.7}
$$

$$
F_*=10\,\mathrm{kg/s}
$$

$M$ · Fresh water · $3\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.7$

#### 3. Iterated flow

Starting with zero circulating flow gives a finite geometric series.

$$
F_n=F_*\,\left(1-{r}^{n}\right)
$$

$$
F_n=10\times \left(1-{0.7}^{10}\right)
$$

$$
F_n\approx 9.71752\,\mathrm{kg/s}
$$

$F_*$ · True circulating flow · $10\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.7$  
$n$ · Fixed-point iterations · $10$

#### 4. Balance residual

Find the next increment after the specified iteration.

$$
\delta_n=M\,{r}^{n}
$$

$$
\delta_n=3\times {0.7}^{10}
$$

$$
\delta_n\approx 0.0847426\,\mathrm{kg/s}
$$

$M$ · Fresh water · $3\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.7$  
$n$ · Fixed-point iterations · $10$

#### 5. Remaining flow error

The remaining tail contains all future increments.

$$
E_n=\frac{\delta_n}{1-r}
$$

$$
E_n=\frac{0.08474257}{1-0.7}
$$

$$
E_n\approx 0.282475\,\mathrm{kg/s}
$$

$\delta_n$ · Balance residual · $0.0847425747\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.7$

#### 6. Iterated heater duty

Calculate the heater duty at the current flow estimate.

$$
Q_n=F_n\,c_p\,\Delta{T}
$$

$$
Q_n=9.717525\times 4.18\times 20
$$

$$
Q_n\approx 812.385\,\mathrm{kW}
$$

$F_n$ · Iterated flow · $9.71752475\,\mathrm{kg/s}$  
$c_p$ · Heat capacity · $4.18\,\mathrm{kJ/(kg\,K)}$  
$\Delta{T}$ · Heater rise · $20\,\mathrm{K}$

#### 7. Unresolved heater duty

Translate the missing circulation into the heating duty still omitted.

$$
\Delta{Q}=E_n\,c_p\,\Delta{T}
$$

$$
\Delta{Q}=0.2824752\times 4.18\times 20
$$

$$
\Delta{Q}\approx 23.6149\,\mathrm{kW}
$$

$E_n$ · Remaining flow error · $0.282475249\,\mathrm{kg/s}$  
$c_p$ · Heat capacity · $4.18\,\mathrm{kJ/(kg\,K)}$  
$\Delta{T}$ · Heater rise · $20\,\mathrm{K}$

#### 8. Relative error

Divide the unaccounted flow by the steady circulation and express it as a percentage.

$$
e_n={r}^{n}
$$

$$
e_n={0.7}^{10}
$$

$$
e_n\approx 0.0282475\;=\;2.82475\,\%
$$

$r$ · Recycle split · $0.7$  
$n$ · Fixed-point iterations · $10$

**Case B**

Recycle fraction 90 % · Fixed-point iterations 25 count · Fresh water 4 kg/s · Heat capacity 4.21 kJ/(kg K) · Heater rise 25 K

#### 1. Recycle split

Convert the reported recycle percentage to a fraction before taking powers.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{90}{100}
$$

$$
r=0.9
$$

$R_{\mathrm{pct}}$ · Recycle fraction (percentage points) · $90$

#### 2. True circulating flow

At steady state the purge must equal the fresh feed.

$$
F_*=\frac{M}{1-r}
$$

$$
F_*=\frac{4}{1-0.9}
$$

$$
F_*=40\,\mathrm{kg/s}
$$

$M$ · Fresh water · $4\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$

#### 3. Iterated flow

Starting with zero circulating flow gives a finite geometric series.

$$
F_n=F_*\,\left(1-{r}^{n}\right)
$$

$$
F_n=40\times \left(1-{0.9}^{25}\right)
$$

$$
F_n\approx 37.1284\,\mathrm{kg/s}
$$

$F_*$ · True circulating flow · $40\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$  
$n$ · Fixed-point iterations · $25$

#### 4. Balance residual

Find the next increment after the specified iteration.

$$
\delta_n=M\,{r}^{n}
$$

$$
\delta_n=4\times {0.9}^{25}
$$

$$
\delta_n\approx 0.287159\,\mathrm{kg/s}
$$

$M$ · Fresh water · $4\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$  
$n$ · Fixed-point iterations · $25$

#### 5. Remaining flow error

The remaining tail contains all future increments.

$$
E_n=\frac{\delta_n}{1-r}
$$

$$
E_n=\frac{0.2871592}{1-0.9}
$$

$$
E_n\approx 2.87159\,\mathrm{kg/s}
$$

$\delta_n$ · Balance residual · $0.287159195\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$

#### 6. Iterated heater duty

Calculate the heater duty at the current flow estimate.

$$
Q_n=F_n\,c_p\,\Delta{T}
$$

$$
Q_n=37.12841\times 4.21\times 25
$$

$$
Q_n\approx 3907.76\,\mathrm{kW}
$$

$F_n$ · Iterated flow · $37.128408\,\mathrm{kg/s}$  
$c_p$ · Heat capacity · $4.21\,\mathrm{kJ/(kg\,K)}$  
$\Delta{T}$ · Heater rise · $25\,\mathrm{K}$

#### 7. Unresolved heater duty

Translate the missing circulation into the heating duty still omitted.

$$
\Delta{Q}=E_n\,c_p\,\Delta{T}
$$

$$
\Delta{Q}=2.871592\times 4.21\times 25
$$

$$
\Delta{Q}\approx 302.235\,\mathrm{kW}
$$

$E_n$ · Remaining flow error · $2.87159195\,\mathrm{kg/s}$  
$c_p$ · Heat capacity · $4.21\,\mathrm{kJ/(kg\,K)}$  
$\Delta{T}$ · Heater rise · $25\,\mathrm{K}$

#### 8. Relative error

Divide the unaccounted flow by the steady circulation and express it as a percentage.

$$
e_n={r}^{n}
$$

$$
e_n={0.9}^{25}
$$

$$
e_n\approx 0.0717898\;=\;7.17898\,\%
$$

$r$ · Recycle split · $0.9$  
$n$ · Fixed-point iterations · $25$

### How many iterations remove the flow bias?

Each update removes the same fraction of the remaining deviation for a fixed return ratio. A large recycle fraction can leave a substantial bias after ten updates. Compare the true percentage error with the residual in kg/s before accepting a stopping rule.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF15_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Recycle fraction (%) · 70 → 95

Fixed-point iterations (count) · 10 → 60

Relative error (%) · 2.82475 → 4.60698

[Map data](ESF15_map.csv)

### Predict the outcome

Can a residual of 0.01 kg/s hide a 0.2 kg/s error?

At a recycle fraction of 0.95 the amplification is 20. A residual tolerance should follow the allowable output error.

### Core equations

A water circulation train receives make-up, mixes it with cooled recycle, heats the total stream and splits off a product. A return cooler restores the recycle to the make-up temperature before mixing. This boundary removes thermal accumulation and isolates one numerical issue. The recycle is unknown because it depends on the very circulation rate being solved.

$$F_{n+1}=M+rF_n,\qquad F_*=\frac{M}{1-r},\qquad F_*-F_n=\frac{M r^n}{1-r}$$

- $F_n,F_*$ — Iterated and converged circulation (kg/s)
- $M$ — Make-up flow (kg/s)
- $r$ — Recycle fraction (–)
- $n$ — Completed updates (count)

Tear the recycle connection and initialize total circulation at zero. The next estimate is the fresh feed plus the recycled fraction of the current estimate. Each iteration passes a smaller correction around the loop. As the return fraction approaches one, convergence can look quiet while the absolute error remains large. The local residual is attenuated by one minus the recycle fraction.

A second failure is independent of convergence. A constant heat capacity can give the wrong enthalpy rise even at exact flow closure. Rebuild the mixer, heater, splitter, cooler and recycle in DWSIM. Use liquid water at 300 kPa, a 30 °C inlet, negligible pressure drops and the selected temperature rise. Compare a steam-table property package with the constant-capacity calculation. Keep the two errors separate.

### Derivation

**Express the residual at a named iterate**

For circulation Fn, the product estimate is (1 − r)Fn. Subtract it from makeup M to obtain the physical mass defect δn = M − (1 − r)Fn. Substituting the fixed point M = (1 − r)F* gives δn = (1 − r)(F* − Fn). This quantity also equals the next raw update minus the current iterate. Record whether the software reports the step into or out of the displayed state.

**Propagate the error into the utility balance**

Let Δh be the heater enthalpy rise. The omitted heater duty is Δh δn/(1 − r). For a zero starting estimate the first defect equals M, and each update multiplies the defect by r. The missing duty after n updates is Q* rⁿ, where Q* = M Δh/(1 − r). This exact decay relies on a fixed split and unchanged enthalpy rise.

**Calculate a sufficient iteration count**

Requiring Q* rⁿ ≤ ε gives n ≥ ln(ε/Q*)/ln(r) because ln(r) is negative for a partial return. Use the next integer. For 836 kW, ε = 1 kW and r = 0.70, the quotient is 18.865. Eighteen updates leave 1.361 kW unresolved. Nineteen leave 0.953 kW, just satisfying the numerical requirement.

Set consecutive iterates equal. Subtract rF from both sides and solve for the fixed point. At r = 1 and nonzero make-up no finite steady solution exists.

Subtract the iteration equation from the fixed-point equation. The new error is r times its previous value. With zero initial flow this gives Fn = F*(1 − rⁿ).

The balance residual is M rⁿ. Divide by 1 − r and multiply by heat capacity and heater rise to obtain unresolved duty. To guarantee a specified flow error, reduce the residual tolerance in proportion to 1 − r.

### Can a tiny recycle residual hide a large solution error?

Suppose the recycle iteration maps a flow x to 1 + 0.99x in kg/s, where the fresh contribution is 1 kg/s and the recycle factor is 0.99. The fixed point solves 0.01x = 1, giving 100 kg/s. At an iterate of 99 kg/s the next prediction is 99.01 kg/s. A stopping rule that accepts a 0.02 kg/s closure residual would declare convergence, even though the true flow error is still 1 kg/s. For this linear problem the error equals residual divided by (1 − 0.99), so the amplification factor is 100. A small under-relaxation factor can shrink the displayed step even further without reducing the original balance defect. Inspect the unrelaxed residual, tighten the tolerance and compare independent overall balances. For nonlinear flowsheets, estimate the local slope by perturbing the tear stream and repeating one unrelaxed pass.

**Let the return cooler lose effectiveness**

Keep the first example’s flows and 20 K heater rise. Suppose the cooler removes only 75% of the return stream’s temperature excess above fresh water. Define θ as the mixed inlet temperature above 30 °C. The stream leaving the heater is θ + 20 K above fresh water. A quarter of that excess survives cooling and enters the recycle branch. Keep both streams liquid and neglect piping losses.

**Close the temperature loop**

With equal heat capacities the mixer gives θ = 0.70 × 0.25 × (θ + 20). Solving gives θ = 4.242 K. The inlet is 34.242 °C and the product reaches 54.242 °C. Mass flow is unchanged. Holding the heater rise at 20 K still consumes 836 kW, despite the shift in both absolute temperatures.

**Check the external duty and the product specification**

The cooler removes 7 × 4.18 × 0.75 × 24.242 ≈ 532 kW. Product carries 3 × 4.18 × 24.242 ≈ 304 kW above the feed. Their sum closes the energy balance. If the product specification is 50 °C, the solution fails it. Replace the fixed heater rise with an outlet-temperature specification before selecting a new utility duty.

### A green solver status with the wrong duty

A condensate recycle converges quickly after a pressure unit is entered incorrectly. The solver has satisfied its own equations. Compare absolute pressures, mass units, enthalpy reference conventions and the selected fluid package before interpreting the heat duty. Cut one recycle stream and predict its return state manually. Check the component balances, heat transferred across each exchanger and the external energy balance independently. Restart from a second tear estimate. When two tools disagree, isolate a single state with the same independent properties and work outward until the first inconsistent state appears.

### Check your reasoning

**A recycle obeys Fₙ₊₁ = 10 + 0.95Fₙ in kg/s. At Fₙ = 199 kg/s the step is only 0.05 kg/s. Is the true flow error below 0.1 kg/s?**

- Fixed point solves (1 − 0.95)F = 10. Thus F = 200 kg/s.
- Next iterate = 10 + 0.95 × 199 = 199.05 kg/s.
- Current error = 200 − 199 = 1 kg/s, or 20 times the step.

A small residual can mask significant error near unit recycle gain. Use a tolerance tied to the duty decision.

**Two models heat 4 kg/s. Their inlet and outlet enthalpies are 100 and 550 kJ/kg for A, and 400 and 850 kJ/kg for B. Is the 300 kJ/kg offset a heat-duty error?**

- Model A duty = 4 × (550 − 100) = 1800 kW.
- Model B duty = 4 × (850 − 400) = 1800 kW.
- Mixing B outlet with A inlet gives 4 × (850 − 100) = 3000 kW.

A uniform reference shift cancels within either model. Mixing references creates a fictitious 1,200 kW discrepancy.

**A converged exchanger reports hot flow 5 kg/s cooling by 160 kJ/kg and cold flow 4 kg/s warming by 190 kJ/kg. Assume no losses. Does it meet a 1% duty-closure tolerance?**

- Hot-side release = 5 × 160 = 800 kW.
- Cold-side uptake = 4 × 190 = 760 kW. Residual = 40 kW.
- Relative to hot duty the residual is 40 ÷ 800 = 5%, above the 8 kW allowance.

Inspect signs, side assignments and property states before accepting the converged result.

**Find iterated flow (kg/s).**

Recycle fraction 77 % · Fixed-point iterations 10 count · Fresh water 3 kg/s · Heat capacity 4.18 kJ/(kg K) · Heater rise 20 K

#### 1. Recycle split

Convert the reported recycle percentage to a fraction before taking powers.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{77}{100}
$$

$$
r=0.77
$$

$R_{\mathrm{pct}}$ · Recycle fraction (percentage points) · $77$

#### 2. True circulating flow

At steady state the purge must equal the fresh feed.

$$
F_*=\frac{M}{1-r}
$$

$$
F_*=\frac{3}{1-0.77}
$$

$$
F_*\approx 13.0435\,\mathrm{kg/s}
$$

$M$ · Fresh water · $3\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.77$

#### 3. Iterated flow

Starting with zero circulating flow gives a finite geometric series.

$$
F_n=F_*\,\left(1-{r}^{n}\right)
$$

$$
F_n=13.04348\times \left(1-{0.77}^{10}\right)
$$

$$
F_n\approx 12.0878\,\mathrm{kg/s}
$$

$F_*$ · True circulating flow · $13.0434783\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.77$  
$n$ · Fixed-point iterations · $10$

A larger return fraction increases the closed-loop flow and slows convergence. The finite iterate captures both effects.

**Find unresolved heater duty (kW).**

Recycle fraction 90 % · Fixed-point iterations 80 count · Fresh water 4 kg/s · Heat capacity 4.21 kJ/(kg K) · Heater rise 25 K

#### 1. Recycle split

Convert the reported recycle percentage to a fraction before taking powers.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{90}{100}
$$

$$
r=0.9
$$

$R_{\mathrm{pct}}$ · Recycle fraction (percentage points) · $90$

#### 2. True circulating flow

At steady state the purge must equal the fresh feed.

$$
F_*=\frac{M}{1-r}
$$

$$
F_*=\frac{4}{1-0.9}
$$

$$
F_*=40\,\mathrm{kg/s}
$$

$M$ · Fresh water · $4\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$

#### 3. Iterated flow

Starting with zero circulating flow gives a finite geometric series.

$$
F_n=F_*\,\left(1-{r}^{n}\right)
$$

$$
F_n=40\times \left(1-{0.9}^{80}\right)
$$

$$
F_n\approx 39.9913\,\mathrm{kg/s}
$$

$F_*$ · True circulating flow · $40\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$  
$n$ · Fixed-point iterations · $80$

#### 4. Balance residual

Find the next increment after the specified iteration.

$$
\delta_n=M\,{r}^{n}
$$

$$
\delta_n=4\times {0.9}^{80}
$$

$$
\delta_n=0.000873898\,\mathrm{kg/s}
$$

$M$ · Fresh water · $4\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$  
$n$ · Fixed-point iterations · $80$

#### 5. Remaining flow error

The remaining tail contains all future increments.

$$
E_n=\frac{\delta_n}{1-r}
$$

$$
E_n=\frac{0.000873898}{1-0.9}
$$

$$
E_n\approx 0.00873898\,\mathrm{kg/s}
$$

$\delta_n$ · Balance residual · $0.000873898002\,\mathrm{kg/s}$  
$r$ · Recycle split · $0.9$

#### 6. Iterated heater duty

Calculate the heater duty at the current flow estimate.

$$
Q_n=F_n\,c_p\,\Delta{T}
$$

$$
Q_n=39.99126\times 4.21\times 25
$$

$$
Q_n\approx 4209.08\,\mathrm{kW}
$$

$F_n$ · Iterated flow · $39.991261\,\mathrm{kg/s}$  
$c_p$ · Heat capacity · $4.21\,\mathrm{kJ/(kg\,K)}$  
$\Delta{T}$ · Heater rise · $25\,\mathrm{K}$

#### 7. Unresolved heater duty

Translate the missing circulation into the heating duty still omitted.

$$
\Delta{Q}=E_n\,c_p\,\Delta{T}
$$

$$
\Delta{Q}=0.00873898\times 4.21\times 25
$$

$$
\Delta{Q}\approx 0.919778\,\mathrm{kW}
$$

$E_n$ · Remaining flow error · $0.00873898002\,\mathrm{kg/s}$  
$c_p$ · Heat capacity · $4.21\,\mathrm{kJ/(kg\,K)}$  
$\Delta{T}$ · Heater rise · $25\,\mathrm{K}$

Each additional pass multiplies the remaining flow error by the recycle fraction. The unresolved heat follows that same geometric decay.

### Study task

Run the same recycle from three initial conditions at progressively tighter tolerances. Plot balance residual and error in the final utility duty against iteration count. Identify any persistent property-model offset.

A comparison of convergence, balance closure and property errors.

[DWSIM · Process simulation platform](https://dwsim.org/) · [CoolProp · Fluid states and saturation calls](https://coolprop.org/coolprop/HighLevelAPI.html)

## ESF16 · Part-load and seasonal performance

What is the efficiency of a machine that rarely runs at design load?

### Explain the fuel consumed by a quiet line

A boiler supplies a batch dryer in the morning and maintains a smaller header load after production slows. During a stable hour at 400 kW useful output, the running model estimates 528 kW of fuel input. At 1,000 kW output it estimates 1,200 kW. The second condition consumes more fuel and loses more heat in absolute terms. Even so, each useful megawatt-hour costs less fuel there. Explaining this apparent contradiction requires separating the cost of keeping the unit hot from the cost of producing one further unit of steam.

Start with an energy balance over the boiler. Fuel input supplies useful heat, a standing loss and losses that rise with firing rate. If a fraction of input escapes through load-dependent mechanisms, subtract that fraction before paying the standing loss. Solving for fuel produces a straight line with a positive intercept and a slope above unity. This physical argument motivates the fitted form. Many combinations of casing loss, excess air and operating practice could generate a similar line over a limited range.

![The same boiler runs at two firing levels. The standing fuel term remains during each operating hour. Sum delivered heat and fuel separately before calculating seasonal efficiency.](ESF16_equipment.svg)

The same boiler runs at two firing levels. The standing fuel term remains during each operating hour. Sum delivered heat and fuel separately before calculating seasonal efficiency.

### Estimate the fuel curve from the seven test points

The training file contains useful loads from 400 to 1,000 kW in 100 kW steps. Average the two columns separately. The mean load is 700 kW and mean fuel is 864 kW. A straight line through that point still has a free slope. Choose it so that a small change in slope produces no first-order improvement in squared fuel errors. Centring each load about 700 kW makes the slope calculation independent of an arbitrary choice of zero for the horizontal axis.

The estimated fuel increase is 1.12 kW per additional kilowatt of useful output. Returning to the original load scale gives an 80 kW intercept. No training run observed the equipment delivering zero heat. Treat the intercept as a parameter inferred from the running observations. A burner cycling near its minimum firing rate could follow a different curve below 400 kW. The second worked setting places its low point at 340 kW, which would require new evidence before applying the original calibration there.

![Meter totals across a season. The same fuel meter records both operating periods. Weight efficiencies by fuel energy to reconstruct the seasonal ratio.](ESF16_detail.svg)

Meter totals across a season. The same fuel meter records both operating periods. Weight efficiencies by fuel energy to reconstruct the seasonal ratio.

**Why does averaging the two efficiencies by operating hours miss the meter result?**

Compare identical annual duty and operating hours. Exclude time outside the 8,000 running hours and assume no startup fuel. The intercept applies throughout the running periods.

#### 1. Calculate the fuel rates

The standing input is incurred in both periods. At low load the same standing loss takes a larger share of fuel.

$$
F(Q)=a+bQ
$$

$$
F_L=80+1.12(400),\quad F_H=80+1.12(1000)
$$

$$
F_L=528\,\mathrm{kW},\quad F_H=1200\,\mathrm{kW}
$$



#### 2. Integrate the meter readings

Multiply by hours before converting kWh to MWh. The high period uses five times the fuel of the low period.

$$
E_F=\frac{F_Lt_L+F_Ht_H}{1000}
$$

$$
E_F=\frac{528(2500)+1200(5500)}{1000}
$$

$$
E_F=7920\,\mathrm{MWh}
$$



#### 3. Compare the totals

Time weighting gives [(400/528) × 2,500 + (1,000/1,200) × 5,500] / 8,000 = 80.97%, an understatement of 1.10 percentage points. The low period occupies 31.25% of the hours but consumes only 16.67% of annual fuel. Time weighting therefore overemphasizes the less efficient period.

$$
\eta_s=\frac{E_{Q,L}+E_{Q,H}}{E_F}
$$

$$
\eta_s=\frac{1000+5500}{7920}
$$

$$
\eta_s\approx82.07\%
$$



### Distinguish average efficiency from marginal response

At 400 kW the fitted efficiency is 400/528, about 75.8%. At 1,000 kW it is 83.3%. The efficiency of an additional increment within the model is 1/1.12, or 89.3%. This last value answers a different question. If a heat-recovery exchanger reduces boiler output from 700 to 600 kW while the boiler stays on, the fuel reduction is 112 kW. Allocating the entire standing loss in proportion to the avoided output would exaggerate the saving.

The situation changes if recovery allows a second boiler to stop firing. The plant may then avoid an entire standing component for several hours, with a restart cost when demand returns. Before estimating savings from a retrofit, mark which units remain in service in both schedules. Identify the meters capable of distinguishing a reduction on one firing unit from a redistribution of load between two units. An aggregate header reading alone cannot establish which mechanism produced the change.

![The independent week sits above the expected fuel curve. Compare the residual with metering uncertainty.](ESF16_study.svg)

The independent week sits above the expected fuel curve. Compare the residual with metering uncertainty.

### Recover the season from a load-duration record

Rearranging the hourly loads from highest to lowest produces a load-duration curve. For the first worked schedule, the area comprises 5,500 hours at 1,000 kW and 2,500 hours at 400 kW. The two rectangles give 6,500 MWh of service. Under the fitted law the standing term contributes 640 MWh of fuel and the variable term contributes 7,280 MWh. Their sum is 7,920 MWh, so the seasonal efficiency is 82.07%.

The line imposes a powerful restriction. With the same total fired hours and useful heat, any rearrangement of load gives exactly the same predicted fuel use. A constant 812.5 kW for 8,000 hours would give the same result. If two observed schedules meeting those conditions have different fuel totals, investigate omitted mechanisms such as startup losses, changing return-water temperature or curvature in the fuel response. A duration curve discards the order of events, so keep the original chronological record for that investigation.

### Test the model where the schedule changes

For the withheld week, dividing 98 MWh by 168 hours gives a mean duty near 583 kW. That mean lies within the calibration interval. It could still conceal short periods of very low firing or demands above the fitted maximum. A week comprising 98 hours at 1 MW and 70 hours at zero output has exactly the same useful heat. Its fuel use depends on whether those remaining hours represent shutdown, standby or a sequence of starts.

The forecast of 123.2 MWh falls 1.8 MWh below the recorded fuel. Express that discrepancy as a continuous 10.7 kW over the week. A small additional standing loss or a handful of costly transitions could each explain it. Compare residuals during uninterrupted runs with residuals following restarts. Inspect feedwater temperatures and meter timestamps before refitting the intercept. Reusing this week to select a revised model consumes its role as independent evidence, so reserve another period for the next test.

### Distinguish low fire, standby and shutdown

A boiler’s fitted running curve has an 80 kW intercept. Applying it over 1,000 hours of genuine shutdown adds 80 MWh of fictitious fuel. Setting every zero-output hour to zero fuel creates the opposite error when a hot standby boiler is being kept ready. A heat meter alone cannot distinguish those two states.

Use burner status, fuel pulses and header pressure to classify intervals before fitting the running curve. Count startup fuel separately if it is absent from the fit. Then aggregate predictions and measurements over comparable hours. A model that matches the annual total can still underpredict every winter morning and overpredict every weekend. Plot residuals against duty and time since startup on a period excluded from calibration.

### Compare the worked cases

The fuel-weighted efficiency exceeds the time-weighted estimate. The independent week used 1.8 MWh more fuel than predicted.

Longer low-load operation magnifies standing losses. The revised weekly load is a sensitivity test against a fixed reference, so its gap is not a second observed forecast error.

**Case A**

Low-load hours 2500 h · Low output 400 kW · Idle fuel rate 80 kW · Incremental fuel per heat 1.12 – · Validation week heat 98 MWh

#### 1. Low-load fuel

Include the standing loss even at low output.

$$
F_L=a+b\,Q
$$

$$
F_L=80+1.12\times 400
$$

$$
F_L=528\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $80\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.12$  
$Q$ · Low output · $400\,\mathrm{kW}$

#### 2. High-load fuel

Evaluate the same fuel curve at the 1,000 kW high load.

$$
F_H=a+b\,1000
$$

$$
F_H=80+1.12\times 1000
$$

$$
F_H=1200\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $80\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.12$

#### 3. Annual delivered heat

Weight the two heat rates by operating hours and convert kWh to MWh.

$$
H=\frac{t\,Q+\left(8000-t\right)\,1000}{1000}
$$

$$
H=\frac{2500\times 400+\left(8000-2500\right)\times 1000}{1000}
$$

$$
H=6500\,\mathrm{MWh}
$$

$t$ · Low-load hours · $2500\,\mathrm{h}$  
$Q$ · Low output · $400\,\mathrm{kW}$

#### 4. Annual fuel

Apply the same schedule to the two fuel rates.

$$
E=\frac{t\,F_L+\left(8000-t\right)\,F_H}{1000}
$$

$$
E=\frac{2500\times 528+\left(8000-2500\right)\times 1200}{1000}
$$

$$
E=7920\,\mathrm{MWh}
$$

$t$ · Low-load hours · $2500\,\mathrm{h}$  
$F_L$ · Low-load fuel · $528\,\mathrm{kW}$  
$F_H$ · High-load fuel · $1200\,\mathrm{kW}$

#### 5. Seasonal efficiency

Use the ratio of the two energy totals for seasonal efficiency.

$$
\eta_s=\frac{H}{E}
$$

$$
\eta_s=\frac{6500}{7920}
$$

$$
\eta_s\approx 0.820707\;=\;82.0707\,\%
$$

$H$ · Annual delivered heat · $6500\,\mathrm{MWh}$  
$E$ · Annual fuel · $7920\,\mathrm{MWh}$

#### 6. Time-mean efficiency

A time average weights each hour equally even when fuel use differs. Compare with the seasonal value.

$$
\bar{\eta}=\frac{\frac{t\,Q}{F_L}+\frac{\left(8000-t\right)\,1000}{F_H}}{8000}
$$

$$
\bar{\eta}=\frac{\frac{2500\times 400}{528}+\frac{\left(8000-2500\right)\times 1000}{1200}}{8000}
$$

$$
\bar{\eta}\approx 0.809659\;=\;80.9659\,\%
$$

$t$ · Low-load hours · $2500\,\mathrm{h}$  
$Q$ · Low output · $400\,\mathrm{kW}$  
$F_L$ · Low-load fuel · $528\,\mathrm{kW}$  
$F_H$ · High-load fuel · $1200\,\mathrm{kW}$

#### 7. Week fuel forecast

Allow for the standing loss over all 168 hours plus the variable fuel use.

$$
E_w=\frac{168\,a}{1000}+b\,H_w
$$

$$
E_w=\frac{168\times 80}{1000}+1.12\times 98
$$

$$
E_w=123.2\,\mathrm{MWh}
$$

$a$ · Idle fuel rate · $80\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.12$  
$H_w$ · Validation week heat · $98\,\mathrm{MWh}$

#### 8. Forecast minus observed 125 MWh

A positive difference is an overprediction relative to the 125 MWh observation.

$$
\Delta{E}=E_w-125
$$

$$
\Delta{E}=123.2-125
$$

$$
\Delta{E}=-1.8\,\mathrm{MWh}
$$

$E_w$ · Week fuel forecast · $123.2\,\mathrm{MWh}$

**Case B**

Low-load hours 5200 h · Low output 340 kW · Idle fuel rate 105 kW · Incremental fuel per heat 1.08 – · Validation week heat 112 MWh

#### 1. Low-load fuel

Include the standing loss even at low output.

$$
F_L=a+b\,Q
$$

$$
F_L=105+1.08\times 340
$$

$$
F_L=472.2\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $105\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.08$  
$Q$ · Low output · $340\,\mathrm{kW}$

#### 2. High-load fuel

Evaluate the same fuel curve at the 1,000 kW high load.

$$
F_H=a+b\,1000
$$

$$
F_H=105+1.08\times 1000
$$

$$
F_H=1185\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $105\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.08$

#### 3. Annual delivered heat

Weight the two heat rates by operating hours and convert kWh to MWh.

$$
H=\frac{t\,Q+\left(8000-t\right)\,1000}{1000}
$$

$$
H=\frac{5200\times 340+\left(8000-5200\right)\times 1000}{1000}
$$

$$
H=4568\,\mathrm{MWh}
$$

$t$ · Low-load hours · $5200\,\mathrm{h}$  
$Q$ · Low output · $340\,\mathrm{kW}$

#### 4. Annual fuel

Apply the same schedule to the two fuel rates.

$$
E=\frac{t\,F_L+\left(8000-t\right)\,F_H}{1000}
$$

$$
E=\frac{5200\times 472.2+\left(8000-5200\right)\times 1185}{1000}
$$

$$
E=5773.44\,\mathrm{MWh}
$$

$t$ · Low-load hours · $5200\,\mathrm{h}$  
$F_L$ · Low-load fuel · $472.2\,\mathrm{kW}$  
$F_H$ · High-load fuel · $1185\,\mathrm{kW}$

#### 5. Seasonal efficiency

Use the ratio of the two energy totals for seasonal efficiency.

$$
\eta_s=\frac{H}{E}
$$

$$
\eta_s=\frac{4568}{5773.44}
$$

$$
\eta_s\approx 0.791209\;=\;79.1209\,\%
$$

$H$ · Annual delivered heat · $4568\,\mathrm{MWh}$  
$E$ · Annual fuel · $5773.44\,\mathrm{MWh}$

#### 6. Time-mean efficiency

A time average weights each hour equally even when fuel use differs. Compare with the seasonal value.

$$
\bar{\eta}=\frac{\frac{t\,Q}{F_L}+\frac{\left(8000-t\right)\,1000}{F_H}}{8000}
$$

$$
\bar{\eta}=\frac{\frac{5200\times 340}{472.2}+\frac{\left(8000-5200\right)\times 1000}{1185}}{8000}
$$

$$
\bar{\eta}\approx 0.763381\;=\;76.3381\,\%
$$

$t$ · Low-load hours · $5200\,\mathrm{h}$  
$Q$ · Low output · $340\,\mathrm{kW}$  
$F_L$ · Low-load fuel · $472.2\,\mathrm{kW}$  
$F_H$ · High-load fuel · $1185\,\mathrm{kW}$

#### 7. Week fuel forecast

Allow for the standing loss over all 168 hours plus the variable fuel use.

$$
E_w=\frac{168\,a}{1000}+b\,H_w
$$

$$
E_w=\frac{168\times 105}{1000}+1.08\times 112
$$

$$
E_w=138.6\,\mathrm{MWh}
$$

$a$ · Idle fuel rate · $105\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.08$  
$H_w$ · Validation week heat · $112\,\mathrm{MWh}$

#### 8. Forecast minus observed 125 MWh

A positive difference is an overprediction relative to the 125 MWh observation.

$$
\Delta{E}=E_w-125
$$

$$
\Delta{E}=138.6-125
$$

$$
\Delta{E}=13.6\,\mathrm{MWh}
$$

$E_w$ · Week fuel forecast · $138.6\,\mathrm{MWh}$

### Which operating hours penalize efficiency?

At zero low-load hours the selected low duty is irrelevant. At long low-load durations, maintaining the fixed firing component becomes expensive per unit of heat. Check whether the two loads deliver the same annual service before comparing total fuel.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF16_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Low-load hours (h) · 2500 → 5500

Low output (kW) · 400 → 300

Seasonal efficiency (%) · 82.0707 → 78.4796

[Map data](ESF16_map.csv)

### Predict the outcome

Why can two boilers with equal full-load efficiency have different annual fuel use?

The larger standing loss penalizes operation below design load. Matching the design point alone does not establish the slope.

### Core equations

A burner maintains a hot casing even when production is low. A simple fuel curve therefore has a positive intercept and a slope multiplying useful output. Dividing useful heat by this sum gives a curved efficiency relationship even when fuel rate is linear. At low load a larger share of fuel replaces the standing loss.

$$F=a+bQ,\qquad \eta_s=\frac{\sum_i Q_i t_i}{\sum_i (a+bQ_i)t_i}$$

- $F,Q$ — Fuel and useful heat rates (kW)
- $a$ — Standing fuel demand (kW)
- $b$ — Incremental input per output (–)
- $Q_i,t_i$ — Bin load and duration (kW, h)
- $\eta_s$ — Seasonal efficiency (fraction)

The annual model uses 8,000 fired hours at two rates. One rate is adjustable and the high rate is 1,000 kW. Shutdown fuel is excluded. Fit the intercept and slope from the supplied training records by minimizing squared residuals in fuel power. An efficiency fit weights the same errors differently because its denominator contains measurement noise.

The correct seasonal figure divides annual heat by annual fuel. It is a fuel-weighted mean of interval efficiencies. Test the fitted curve against a separate 168-hour week with 98 MWh of heat and 125 MWh of observed fuel. Moving the week slider holds that observation fixed as a sensitivity test. Only the original record represents validation. Check whether mean output lies inside the fitted operating envelope.

### Derivation

**Relate coefficients to an idealized loss mechanism**

Let S be a fixed rate of heat loss and let γ be the fraction of fuel input F consumed in proportional losses. The steady balance is F = Q + S + γF. Dividing by 1 − γ gives b = 1/(1 − γ) and a = bS. For b = 1.12 and a = 80 kW, this interpretation implies γ = 0.1071 and S = 71.43 kW. It remains a hypothesis about the equipment.

**Solve the two normal equations**

Minimize the sum of squared residuals ei = Fi − a − bQi. Differentiating with respect to a and b requires Σei = 0 and ΣQi ei = 0. Subtract the mean load times the first condition from the second. The resulting centred cross-product of load and fuel is 313,600 kW². Dividing by the centred load sum of squares, 280,000 kW², gives 1.12.

**Identify the weights in seasonal efficiency**

Each interval delivers ηi Fi ti of useful energy. Substitute this into the seasonal numerator and distribute the common denominator. The weight on ηi becomes Fi ti divided by total fuel energy. These weights sum to one and shift toward fuel-intensive periods. An hour near peak firing has greater influence than an hour near minimum firing because it consumes more of the season’s input.

For a least-squares line subtract sample means. Divide the sum of paired deviations by the sum of squared load deviations to get b. The fitted line passes through the means, giving a.

Multiply each rate by its duration. Add heat across bins and fuel across bins separately. Divide each total by 1,000 to report MWh. Their ratio is independent of the common conversion factor.

For the withheld week, the standing component contributes 168a/1,000 MWh. Add b times weekly heat, then subtract observed fuel. A positive result is overprediction.

### When is the mean efficiency the wrong annual efficiency?

A boiler operates for 100 hours at a delivered duty of 1 MW with 90% efficiency and for 900 hours at 0.1 MW with 60% efficiency. The time-weighted mean efficiency is (100 × 0.90 + 900 × 0.60) ÷ 1,000 = 63%. The boiler delivers 100 + 90 = 190 MWh. Fuel input is 100/0.90 + 90/0.60 = 261.11 MWh. The annual efficiency is therefore 190/261.11 = 72.77%. Even weighting the two efficiencies by their useful heat outputs gives a different result, approximately 75.79%. To combine operating periods, sum each period’s useful energy and fuel energy separately. When an idle boiler consumes fuel without delivering heat, include its fuel in the denominator as well. A test week with frequent shutdowns can expose this omitted loss even when a curve reproduces every steady operating point.

**Estimate the scatter left after fitting**

For an illustrative uncertainty calculation, assume independent hourly fuel errors with constant variance and exact heat measurements. The seven training residuals in kW are 4, −6, 3, −2, 3, −6 and 4. Their squares total 126 kW². Two estimated parameters leave five degrees of freedom. The residual standard deviation is √(126/5) = 5.02 kW.

**Separate persistent and independent errors**

At mean load 583.33 kW the fitted mean has standard error 5.02√[1/7 + (583.33 − 700)²/280,000] = 2.20 kW. The same fitted coefficients apply throughout the week, contributing about 0.369 MWh of standard uncertainty to the total. Independent future hourly errors contribute 5.02√168/1,000 = 0.065 MWh.

**Investigate the gap**

Combining the two independent contributions in quadrature gives 0.375 MWh. The 1.8 MWh shortfall is about 4.8 times this illustrative standard uncertainty. Check the hourly independence assumption before treating the discrepancy as evidence of a new loss. Positive serial correlation, meter drift and repeated startups can substantially increase the uncertainty of a weekly sum. With only seven calibration points, a longer independent record would also help test whether the assumed constant error variance is credible.

### The annual average hides idle operation

A steam plant reports excellent efficiency at its test point but purchases more fuel than the annual production forecast predicts. Separate standby, warm-up, normal load and peak operation. Estimate each bin’s useful output and input from integrated readings, then rebuild the annual energy account. Keep zero-output hours in purchased energy even when a point efficiency cannot be defined. Look at residuals by outdoor temperature, shift and startup frequency. A model calibrated only on daytime operation may underpredict winter warm-up consumption while appearing accurate on a randomly shuffled test set.

### Check your reasoning

**A boiler supplies 100 MWh at 50% efficiency and another 900 MWh at 90%. Is annual efficiency the average of 50% and 90%?**

- Low-load fuel = 100 ÷ 0.50 = 200 MWh. High-load fuel = 900 ÷ 0.90 = 1000 MWh.
- Total useful heat = 100 + 900 = 1000 MWh. Total fuel = 1200 MWh.
- Seasonal efficiency = 1,000 ÷ 1,200 = 83.33%, compared with the simple mean of 70%.

Use the ratio of integrated energies. Equal weighting of operating points misrepresents their contribution.

**A heater delivers 500 kW for 4,000 h at 80% efficiency and draws 30 kW for 2,000 idle hours. What is efficiency over those 6,000 hours?**

- Useful energy = 500 × 4,000 ÷ 1,000 = 2000 MWh.
- Running fuel = 2,000 ÷ 0.80 = 2500 MWh. Idle demand adds 60 MWh.
- Combined efficiency = 2,000 ÷ 2,560 = 78.125%.

Ignoring idle hours misses 60 MWh of purchased input. Include them in the annual budget.

**Across two withheld days the forecasts are 120 and 80 MWh, while readings are 100 and 100 MWh. Does exact total agreement establish accuracy for daily scheduling?**

- Signed errors are 120 − 100 = 20 MWh and 80 − 100 = -20 MWh.
- Mean signed error = (20 − 20) ÷ 2 = 0 MWh.
- Mean absolute error = (20 + 20) ÷ 2 = 20 MWh, equal to 20% of daily demand.

Cancellation hides a large scheduling error. Compare predictions at the time resolution of the decision.

**Find seasonal efficiency (%).**

Low-load hours 4800 h · Low output 400 kW · Idle fuel rate 80 kW · Incremental fuel per heat 1.12 – · Validation week heat 98 MWh

#### 1. Low-load fuel

Include the standing loss even at low output.

$$
F_L=a+b\,Q
$$

$$
F_L=80+1.12\times 400
$$

$$
F_L=528\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $80\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.12$  
$Q$ · Low output · $400\,\mathrm{kW}$

#### 2. High-load fuel

Evaluate the same fuel curve at the 1,000 kW high load.

$$
F_H=a+b\,1000
$$

$$
F_H=80+1.12\times 1000
$$

$$
F_H=1200\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $80\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.12$

#### 3. Annual delivered heat

Weight the two heat rates by operating hours and convert kWh to MWh.

$$
H=\frac{t\,Q+\left(8000-t\right)\,1000}{1000}
$$

$$
H=\frac{4800\times 400+\left(8000-4800\right)\times 1000}{1000}
$$

$$
H=5120\,\mathrm{MWh}
$$

$t$ · Low-load hours · $4800\,\mathrm{h}$  
$Q$ · Low output · $400\,\mathrm{kW}$

#### 4. Annual fuel

Apply the same schedule to the two fuel rates.

$$
E=\frac{t\,F_L+\left(8000-t\right)\,F_H}{1000}
$$

$$
E=\frac{4800\times 528+\left(8000-4800\right)\times 1200}{1000}
$$

$$
E=6374.4\,\mathrm{MWh}
$$

$t$ · Low-load hours · $4800\,\mathrm{h}$  
$F_L$ · Low-load fuel · $528\,\mathrm{kW}$  
$F_H$ · High-load fuel · $1200\,\mathrm{kW}$

#### 5. Seasonal efficiency

Use the ratio of the two energy totals for seasonal efficiency.

$$
\eta_s=\frac{H}{E}
$$

$$
\eta_s=\frac{5120}{6374.4}
$$

$$
\eta_s\approx 0.803213\;=\;80.3213\,\%
$$

$H$ · Annual delivered heat · $5120\,\mathrm{MWh}$  
$E$ · Annual fuel · $6374.4\,\mathrm{MWh}$

Fixed fuel use consumes a larger share at low load. Add the heat and the fuel of the two periods, then divide the totals.

**Find annual fuel (MWh).**

Low-load hours 5200 h · Low output 610 kW · Idle fuel rate 105 kW · Incremental fuel per heat 1.08 – · Validation week heat 112 MWh

#### 1. Low-load fuel

Include the standing loss even at low output.

$$
F_L=a+b\,Q
$$

$$
F_L=105+1.08\times 610
$$

$$
F_L=763.8\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $105\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.08$  
$Q$ · Low output · $610\,\mathrm{kW}$

#### 2. High-load fuel

Evaluate the same fuel curve at the 1,000 kW high load.

$$
F_H=a+b\,1000
$$

$$
F_H=105+1.08\times 1000
$$

$$
F_H=1185\,\mathrm{kW}
$$

$a$ · Idle fuel rate · $105\,\mathrm{kW}$  
$b$ · Incremental fuel per heat · $1.08$

#### 3. Annual delivered heat

Weight the two heat rates by operating hours and convert kWh to MWh.

$$
H=\frac{t\,Q+\left(8000-t\right)\,1000}{1000}
$$

$$
H=\frac{5200\times 610+\left(8000-5200\right)\times 1000}{1000}
$$

$$
H=5972\,\mathrm{MWh}
$$

$t$ · Low-load hours · $5200\,\mathrm{h}$  
$Q$ · Low output · $610\,\mathrm{kW}$

#### 4. Annual fuel

Apply the same schedule to the two fuel rates.

$$
E=\frac{t\,F_L+\left(8000-t\right)\,F_H}{1000}
$$

$$
E=\frac{5200\times 763.8+\left(8000-5200\right)\times 1185}{1000}
$$

$$
E=7289.76\,\mathrm{MWh}
$$

$t$ · Low-load hours · $5200\,\mathrm{h}$  
$F_L$ · Low-load fuel · $763.8\,\mathrm{kW}$  
$F_H$ · High-load fuel · $1185\,\mathrm{kW}$

The low-load fuel curve has a positive slope. Multiply its change by low-load operating hours only.

### Study task

Design a 12-week validation study with time-ordered splits. Track residuals against outdoor temperature and production shifts. Explain why one aggregate week cannot identify a time trend.

Annual energy demand and a plot of prediction errors.

[NIST · Weighted least squares](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd432.htm) · [US Department of Energy · Steam system resources](https://www.energy.gov/eere/ito/steam-systems)

## ESF17 · Electrification and emissions

Which electricity factor answers the fuel-switching question?

### Specify what disappears when the burner turns down

A food processor proposes replacing part of its steam duty with an electrically driven heat pump. Both systems must deliver water at the same temperature and flow for the same production schedule. Suppose the study uses one megawatt-hour of heat at the user flange as its reference service. If boiler efficiency is measured only to the steam outlet, the analyst must also account for the distribution losses between that outlet and the user. Choose a common delivery point before assigning emissions to either route.

Next decide what equipment will still operate after the change. A small heat pump may lower firing while the boiler keeps a header hot for another line. A larger installation might permit shutdown for an entire season. These alternatives displace different fuel quantities for the same measured heat delivery. In the model the gas efficiency represents the conversion between the service considered and the corresponding fuel displaced. A full-season average may be appropriate for complete replacement yet misleading for a small reduction in output.

![The emissions boundary includes purchased fuel or power for each option. The right column uses the same 75 kg CO₂e/MWh average grid factor for both electric alternatives.](ESF17_equipment.svg)

The emissions boundary includes purchased fuel or power for each option. The right column uses the same 75 kg CO₂e/MWh average grid factor for both electric alternatives.

### Build an emissions account from meter readings

Assume the first worked gas factor of 190 kg CO₂e per MWh of fuel on a lower heating value basis. With efficiency 0.85, delivering one MWh requires 1.1765 MWh of gas, carrying 223.53 kg CO₂e. Dividing a measured useful duty by efficiency reverses the physical conversion. Applying the factor directly to heat delivered would leave out the fuel that paid for the conversion losses. If the billing quantity uses a higher heating value, convert the quantity and factor consistently before comparing the result.

The resistance unit purchases 1/0.98 = 1.0204 MWh of electricity, whereas the heat pump at COP 3 purchases one third of a megawatt-hour. The pump obtains the remaining two thirds from the source under the assumed boundary. The source carries no incremental emissions charge in this calculation. Test that assumption against its previous use. Diverting heat that once preheated another line might trigger additional fuel consumption elsewhere on the site. A heat source discarded through a cooler would have a different counterfactual.

![Electricity use at the meter and shaft. Follow the 105 kW meter reading to the 90 kW shaft. Compare the two estimates with the dashed gas benchmark. This separate test uses a grid factor of 700 kg CO₂e/MWh.](ESF17_detail.svg)

Electricity use at the meter and shaft. Follow the 105 kW meter reading to the 90 kW shaft. Compare the two estimates with the dashed gas benchmark. This separate test uses a grid factor of 700 kg CO₂e/MWh.

**At what grid factor would this heat pump break even with the gas boiler?**

This metering example uses the case A boiler and a separate set of electrical readings. Assume that motor and auxiliary losses do not reach the heat user. If measured COP already includes auxiliaries, count their electricity only once.

#### 1. Reconcile meter and shaft power

Motor efficiency relates useful shaft power to electrical input. Add the separate auxiliary load at the meter.

$$
P_m=\frac{P_s}{\eta_m}+P_a
$$

$$
P_m=\frac{90}{0.90}+5
$$

$$
P_m=105\,\mathrm{kW}
$$



#### 2. Calculate the system COP

For each 300 kW of delivered heat, the meter registers 105 kW. The heat source contributes 210 kW and 15 kW leaves as losses.

$$
\mathrm{COP}_{sys}=\frac{\dot Q}{P_m}
$$

$$
\mathrm{COP}_{sys}=\frac{300}{105}
$$

$$
\mathrm{COP}_{sys}\approx 2.857
$$



#### 3. Find the break-even grid factor

Set the boiler and heat pump intensities equal. Use the gas fuel factor and boiler efficiency from case A.

$$
E_* = \frac{G}{\eta_g}\,\mathrm{COP}_{sys}
$$

$$
E_*=\frac{190}{0.85}\times\frac{300}{105}
$$

$$
E_*\approx638.66\,\mathrm{kg\,CO_2e/MWh_{el}}
$$



#### 4. Check the sign of avoided emissions

Use the test grid factor of 700. The negative result means switching increases emissions. Using only 90 kW would suggest a saving of 13.53 kg CO₂e per MWh of useful heat.

$$
\Delta I=\frac{G}{\eta_g}-E\,\frac{P_m}{\dot Q}
$$

$$
\Delta I=\frac{190}{0.85}-700\times\frac{105}{300}
$$

$$
\Delta I\approx-21.47\,\mathrm{kg\,CO_2e/MWh_{heat}}
$$



### Use two crossings to classify the alternatives

Draw operational emissions per unit of delivered heat on the vertical axis and the electricity factor on the horizontal axis. The boiler gives a horizontal line as long as its efficiency and fuel factor stay fixed. Resistance heating rises with slope 1/0.98. The heat pump rises more gradually, with slope 1/3 for this setting. The resistance line crosses the boiler at about 219.06 kg CO₂e per MWh of electricity. The pump line crosses it at 670.59.

At an illustrative grid factor of 480, the heat pump reduces emissions while the resistance heater increases them. This middle region matters when a design includes electric backup. A report describing both devices as electrification can conceal the fact that their emissions changes have opposite signs. At factors below the first crossing both electric options outperform the gas reference on this boundary. Above the second crossing both perform worse. These statements concern operating emissions only and assume the same electricity factor applies to each added load.

![The point where the heat pump meets the gas line is its grid break-even factor.](ESF17_study.svg)

The point where the heat pump meets the gas line is its grid break-even factor.

### Connect the calculation to the boiler fuel curve

Return to the fitted running relation from the seasonal lesson. A 100 kW cut in useful output reduces firing by 112 kW if the boiler remains on. Sustained for ten hours, that change delivers one MWh of replacement heat and avoids 1.12 MWh of gas. At 190 kg CO₂e per MWh the avoided combustion is 212.8 kg. Applying the assumed whole-unit efficiency of 0.85 would instead credit 223.53 kg to the same project.

At a marginal electricity factor of 480 and COP 3, the additional electricity causes 160 kg CO₂e. Net savings are 52.8 kg using the running slope and 63.53 kg using the whole-unit assumption. Metering the change in firing at matched header conditions would help distinguish these hypotheses. If the heat pump also allows shutdown, identify the hours during which the standing demand actually disappears and include that separate saving once. Avoid applying the shutdown credit to hours when the boiler still serves another user.

### Carry the two electricity scenarios into the decision

An inventory comparison may allocate average grid emissions to the electricity purchased by the facility. An operating decision asks what changes when the facility adds demand during particular hours. A short-term response may depend on the generator that adjusts output, imports or curtailed generation. A long-lived installation can also change future capacity needs. Document which response the assumed marginal factor represents. Two calculations using the same meter data may be consistent and still support different statements about the project.

For each operating window record the useful load, compressor and auxiliary electricity, displaced fuel and the reason for choosing each factor. A simple robustness check holds the gas reference fixed and solves for the minimum COP compatible with the marginal scenario. At 480 and 223.53 kg CO₂e per useful MWh it is approximately 2.15. Compare measured winter performance with that threshold before extending a warm-weather result to the year. If the operating range straddles the crossing, report the hours and heat quantities on each side.

### Weight the grid factor by the right load

Two hours each require 1 MWh of useful heat. Heating COP is four in the first hour and two in the second. The electricity purchases are 0.25 and 0.50 MWh. If the corresponding electricity factors are 100 and 700 kg CO₂e/MWh, the total is 25 plus 350, or 375 kg CO₂e. The arithmetic mean factor of 400 applied to 0.75 MWh gives only 300 kg.

The load-weighted factor is 500 kg CO₂e/MWh of electricity. This correction matters most when poor equipment performance coincides with emissions-intensive supply. Decide separately whether the study describes attributed emissions or the consequence of a small change in consumption. Keep that choice consistent across all hours, state which upstream sources are included and compare with fuel use on the same useful-heat basis.

### Compare the worked cases

Both factors lie below the heat-pump crossing. A larger marginal factor gives a smaller avoided-emissions estimate.

The lower COP and cleaner gas alternative put both grid factors above the threshold. Negative avoided emissions indicate an increase.

**Case A**

Average grid factor 75 kg CO₂e/MWh · Marginal grid factor 480 kg CO₂e/MWh · Heating COP 3 – · Gas efficiency 85 % · Gas factor on LHV 190 kg CO₂e/MWh

#### 1. Boiler intensity

Account for combustion losses per unit of useful heat.

$$
I_g=\frac{G}{\eta_g}
$$

$$
I_g=\frac{190}{0.85}
$$

$$
I_g\approx 223.529\,\mathrm{kg\,CO_2e/MWh}
$$

$G$ · Gas factor on LHV · $190\,\mathrm{kg\,CO_2e/MWh}$  
$\eta_g$ · Gas efficiency · $85\% = 0.85$

#### 2. Resistance intensity

Divide the inventory grid intensity by the resistance heater efficiency.

$$
I_e=\frac{E}{0.98}
$$

$$
I_e=\frac{75}{0.98}
$$

$$
I_e\approx 76.5306\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $75\,\mathrm{kg\,CO_2e/MWh}$

#### 3. Heat pump average

A heat pump supplies several units of heat per unit of purchased electricity.

$$
I_h=\frac{E}{COP}
$$

$$
I_h=\frac{75}{3}
$$

$$
I_h=25\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $75\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $3$

#### 4. Marginal avoided

For an incremental change use the marginal grid factor. Positive values favour switching.

$$
\Delta{I}_m=I_g-\frac{E_m}{COP}
$$

$$
\Delta{I}_m=223.5294-\frac{480}{3}
$$

$$
\Delta{I}_m\approx 63.5294\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $223.529412\,\mathrm{kg\,CO_2e/MWh}$  
$E_m$ · Marginal grid factor · $480\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $3$

#### 5. Break-even grid factor

Solve for the electricity intensity at which the two heat sources tie.

$$
E_*=I_g\,COP
$$

$$
E_*=223.5294\times 3
$$

$$
E_*\approx 670.588\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $223.529412\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $3$

#### 6. Average avoided

Compare the two inventory figures on the same delivered heat basis.

$$
\Delta{I}=I_g-I_h
$$

$$
\Delta{I}=223.5294-25
$$

$$
\Delta{I}\approx 198.529\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $223.529412\,\mathrm{kg\,CO_2e/MWh}$  
$I_h$ · Heat pump average · $25\,\mathrm{kg\,CO_2e/MWh}$

**Case B**

Average grid factor 520 kg CO₂e/MWh · Marginal grid factor 710 kg CO₂e/MWh · Heating COP 2.2 – · Gas efficiency 92 % · Gas factor on LHV 200 kg CO₂e/MWh

#### 1. Boiler intensity

Account for combustion losses per unit of useful heat.

$$
I_g=\frac{G}{\eta_g}
$$

$$
I_g=\frac{200}{0.92}
$$

$$
I_g\approx 217.391\,\mathrm{kg\,CO_2e/MWh}
$$

$G$ · Gas factor on LHV · $200\,\mathrm{kg\,CO_2e/MWh}$  
$\eta_g$ · Gas efficiency · $92\% = 0.92$

#### 2. Resistance intensity

Divide the inventory grid intensity by the resistance heater efficiency.

$$
I_e=\frac{E}{0.98}
$$

$$
I_e=\frac{520}{0.98}
$$

$$
I_e\approx 530.612\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $520\,\mathrm{kg\,CO_2e/MWh}$

#### 3. Heat pump average

A heat pump supplies several units of heat per unit of purchased electricity.

$$
I_h=\frac{E}{COP}
$$

$$
I_h=\frac{520}{2.2}
$$

$$
I_h\approx 236.364\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $520\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $2.2$

#### 4. Marginal avoided

For an incremental change use the marginal grid factor. Positive values favour switching.

$$
\Delta{I}_m=I_g-\frac{E_m}{COP}
$$

$$
\Delta{I}_m=217.3913-\frac{710}{2.2}
$$

$$
\Delta{I}_m\approx -105.336\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $217.391304\,\mathrm{kg\,CO_2e/MWh}$  
$E_m$ · Marginal grid factor · $710\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $2.2$

#### 5. Break-even grid factor

Solve for the electricity intensity at which the two heat sources tie.

$$
E_*=I_g\,COP
$$

$$
E_*=217.3913\times 2.2
$$

$$
E_*\approx 478.261\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $217.391304\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $2.2$

#### 6. Average avoided

Compare the two inventory figures on the same delivered heat basis.

$$
\Delta{I}=I_g-I_h
$$

$$
\Delta{I}=217.3913-236.3636
$$

$$
\Delta{I}\approx -18.9723\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $217.391304\,\mathrm{kg\,CO_2e/MWh}$  
$I_h$ · Heat pump average · $236.363636\,\mathrm{kg\,CO_2e/MWh}$

### Which switching decisions increase emissions?

Find the zero crossing for the incremental electricity factor. A higher COP tolerates a greater marginal intensity. This calculation uses an unchanged gas reference. Compare its sign with the annual inventory at the independent average factor.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF17_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Marginal grid factor (kg CO₂e/MWh) · 480 → 800

Heating COP · 3 → 2.5

Marginal avoided (kg CO₂e/MWh) · 63.5294 → -96.4706

[Map data](ESF17_map.csv)

### Predict the outcome

Can the heat pump improve the inventory while increasing marginal emissions?

Choose an average below the break-even factor and a marginal value above it. The two differences answer separate questions.

### Core equations

A gas boiler burns more than one unit of fuel per unit of useful heat. A heat pump imports only the electrical fraction of that same service and obtains the balance from a thermal source. Normalize all alternatives to one MWh of delivered heat before comparing their emissions. A factor per MWh of gas and a factor per MWh of electricity are attached to different inputs.

$$I_g=G/\eta_g,\qquad I_h=E/COP,\qquad E_*=G\,COP/\eta_g$$

- $I_g,I_h$ — Operational intensity of delivered heat (kg CO₂e/MWh heat)
- $G$ — Gas input factor (kg CO₂e/MWh fuel)
- $\eta_g$ — Boiler efficiency (fraction)
- $E,E_*$ — Actual and break-even grid factors (kg CO₂e/MWh electricity)
- $COP$ — Heating coefficient of performance (–)

An annual average factor describes a specified electricity inventory. A marginal factor estimates which generation responds to a change in demand under a particular time horizon. The two can lead to opposite signs, particularly if heat demand concentrates in cold periods. Keep the inventory result and the consequential scenario in separate columns.

Here the gas factor uses an LHV basis, the resistance boiler is 98% efficient and heat-pump COP includes the selected electrical boundary. All factors are hypothetical. This operational comparison excludes equipment manufacture, refrigerant losses, upstream boundaries outside the selected factors and additional infrastructure. A lifecycle comparison must harmonize those terms before interpreting the difference.

### Derivation

**Build a dimensionally consistent switching condition**

Let H represent the same delivered heat in both options. Gas emissions are H G/ηg and heat-pump emissions are H E/C, where C denotes heating COP. Cancelling the common positive H gives E* = C G/ηg. The product has units of mass per electrical energy because C converts useful heat per unit electricity. A positive difference G/ηg − E/C represents avoided emissions per useful MWh.

**Include a separately metered auxiliary**

Suppose circulation pumps outside the compressor meter use another 0.03 MWh of electricity per MWh delivered. The effective electrical requirement becomes 1/C + 0.03. Set E times that quantity equal to G/ηg. The new threshold is (G/ηg)/(1/C + 0.03). At COP 3 and the first gas reference it falls from 670.59 to 615.22 kg CO₂e per electrical MWh.

**Test the direction and magnitude**

As the separate auxiliary requirement grows, the threshold decreases. At a factor of 480, the additional term raises emissions by 480 × 0.03 = 14.4 kg CO₂e per useful MWh. Savings against the first whole-boiler reference fall from 63.53 to 49.13 kg. If the measured COP already includes the circulation pumps, set the separate term to zero to preserve the meter boundary.

For one unit of heat divide by gas efficiency to obtain required fuel. Multiply by the gas factor. For the electric machine divide by COP and multiply by the grid factor.

Equate the two intensities and multiply through by COP. A grid factor below the crossing favours the heat pump on the selected operational basis.

For variable performance, sum each hour’s heat divided by its own COP times that hour’s grid factor. Dividing an annual average grid factor by the arithmetic mean COP generally misses covariance and load weighting.

### Can electrification lower annual emissions yet raise them during the peak?

Assume a fuel emission factor of 0.20 kg CO₂e/kWh of fuel and a boiler efficiency of 80%. Each kWh of useful boiler heat causes 0.25 kg CO₂e on that accounting boundary. A heat pump at COP 3 breaks even when electricity reaches 0.75 kg CO₂e/kWh. If the annual average electricity factor is 0.10, the attributed heat pump intensity is only 0.033 kg CO₂e/kWh of heat. During a hypothetical peak, however, incremental electricity might carry 0.80 kg CO₂e/kWh while the COP falls to 2. The incremental intensity becomes 0.40 kg CO₂e/kWh of heat, exceeding the boiler reference. These are different questions. Keep annual inventory accounting separate from the consequences of changing dispatch. A credible decision requires aligned time intervals, consistent upstream boundaries and a stated counterfactual for the incremental electricity.

**Find the maximum resistance share**

Assume 1,000 MWh of useful annual heat, a constant electricity factor of 480 kg CO₂e/MWh and the first gas reference. Ignore separately metered auxiliaries here. Let f be the fraction of useful heat supplied by the 98% resistance unit. The remaining share uses the COP 3 heat pump. Each useful MWh supplied by resistance causes 489.80 kg CO₂e versus 160 kg from the pump.

**Solve for a mixed equivalent**

The weighted intensity is 160 + f(489.80 − 160). Equating this to 223.53 gives f ≈ 0.1926. The corresponding break-even backup duty is about 193 MWh of heat in this annual example. The result weights the technologies by heat delivered, so the backup runtime fraction is insufficient unless both units operate at the same output.

**Challenge the procurement assumption**

At 25% backup heat, the combination emits 242.45 kg CO₂e per MWh, an increase of about 18.92 tonnes over the annual gas reference. Obtain a chronological backup estimate before accepting an emissions guarantee. If the backup operates during unusually emissions-intensive periods, replace the common factor with separate interval factors and recalculate the threshold. Express the result per unit of useful heat in both comparisons.

### The carbon factor must match the question

A proposed heat pump replaces a boiler during production hours but relies on an electric boiler during cold peaks. The annual corporate inventory uses an average electricity factor. An assessment of incremental grid demand may instead require a time-dependent marginal scenario. Preserve each factor’s geography, date, units and emissions boundary. Match electricity purchases and backup consumption to the same intervals as the displaced fuel. Compare equal useful heat and record any increase in auxiliary demand. Keep direct combustion and upstream contributions visible so the analyst can change the accounting scope without rebuilding the energy balance.

### Check your reasoning

**For an assumed fuel factor of 0.20 kg CO₂e/kWh fuel, boiler efficiency 80% and heating COP 3, where does electric heating with the pump break even?**

- Boiler intensity = 0.20 ÷ 0.80 = 0.25 kg CO₂e/kWh heat.
- For electricity factor g, pump intensity is g ÷ 3. Set g ÷ 3 = 0.25.
- Break-even g = 3 × 0.25 = 0.75 kg CO₂e/kWh electricity.

Below this scenario threshold the pump has lower operating emissions. Resistive heating would have a different threshold.

**A pump draws 100 kWh when the assumed factor is 0.1 kg CO₂e/kWh and 300 kWh when it is 0.5. Can the simple mean factor represent these two equal-length periods?**

- Interval emissions = 100 × 0.1 + 300 × 0.5 = 160 kg CO₂e.
- Load-weighted factor = 160 ÷ 400 = 0.40 kg CO₂e/kWh.
- The simple mean gives (0.1 + 0.5) ÷ 2 × 400 = 120 kg CO₂e.

The unweighted result understates emissions by 40 kg CO₂e because demand coincides with the higher factor.

**A 1,000 kWh heat duty is split between 800 kWh from a COP 4 heat pump and 200 kWh from ideal resistance. The assumed grid factor is 0.6 kg CO₂e/kWh. Is a claim of 150 kg CO₂e valid?**

- Pump electricity = 800 ÷ 4 = 200 kWh.
- Resistance adds 200 kWh, giving 400 kWh imported and an overall COP of 2.5.
- Emissions = 400 × 0.6 = 240 kg CO₂e. The all-pump assumption misses 90 kg CO₂e.

Apply the duty split before multiplying by the emissions factor.

**Find average avoided (kg CO₂e/MWh).**

Average grid factor 680 kg CO₂e/MWh · Marginal grid factor 480 kg CO₂e/MWh · Heating COP 3 – · Gas efficiency 85 % · Gas factor on LHV 190 kg CO₂e/MWh

#### 1. Boiler intensity

Account for combustion losses per unit of useful heat.

$$
I_g=\frac{G}{\eta_g}
$$

$$
I_g=\frac{190}{0.85}
$$

$$
I_g\approx 223.529\,\mathrm{kg\,CO_2e/MWh}
$$

$G$ · Gas factor on LHV · $190\,\mathrm{kg\,CO_2e/MWh}$  
$\eta_g$ · Gas efficiency · $85\% = 0.85$

#### 2. Resistance intensity

Divide the inventory grid intensity by the resistance heater efficiency.

$$
I_e=\frac{E}{0.98}
$$

$$
I_e=\frac{680}{0.98}
$$

$$
I_e\approx 693.878\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $680\,\mathrm{kg\,CO_2e/MWh}$

#### 3. Heat pump average

A heat pump supplies several units of heat per unit of purchased electricity.

$$
I_h=\frac{E}{COP}
$$

$$
I_h=\frac{680}{3}
$$

$$
I_h\approx 226.667\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $680\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $3$

#### 4. Marginal avoided

For an incremental change use the marginal grid factor. Positive values favour switching.

$$
\Delta{I}_m=I_g-\frac{E_m}{COP}
$$

$$
\Delta{I}_m=223.5294-\frac{480}{3}
$$

$$
\Delta{I}_m\approx 63.5294\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $223.529412\,\mathrm{kg\,CO_2e/MWh}$  
$E_m$ · Marginal grid factor · $480\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $3$

#### 5. Break-even grid factor

Solve for the electricity intensity at which the two heat sources tie.

$$
E_*=I_g\,COP
$$

$$
E_*=223.5294\times 3
$$

$$
E_*\approx 670.588\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $223.529412\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $3$

#### 6. Average avoided

Compare the two inventory figures on the same delivered heat basis.

$$
\Delta{I}=I_g-I_h
$$

$$
\Delta{I}=223.5294-226.6667
$$

$$
\Delta{I}\approx -3.13725\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $223.529412\,\mathrm{kg\,CO_2e/MWh}$  
$I_h$ · Heat pump average · $226.666667\,\mathrm{kg\,CO_2e/MWh}$

The emissions assigned to electrical heat rise with the grid factor. The fuel displaced at equal useful service stays fixed.

**Find marginal avoided (kg CO₂e/MWh).**

Average grid factor 520 kg CO₂e/MWh · Marginal grid factor 720 kg CO₂e/MWh · Heating COP 2.2 – · Gas efficiency 92 % · Gas factor on LHV 200 kg CO₂e/MWh

#### 1. Boiler intensity

Account for combustion losses per unit of useful heat.

$$
I_g=\frac{G}{\eta_g}
$$

$$
I_g=\frac{200}{0.92}
$$

$$
I_g\approx 217.391\,\mathrm{kg\,CO_2e/MWh}
$$

$G$ · Gas factor on LHV · $200\,\mathrm{kg\,CO_2e/MWh}$  
$\eta_g$ · Gas efficiency · $92\% = 0.92$

#### 2. Resistance intensity

Divide the inventory grid intensity by the resistance heater efficiency.

$$
I_e=\frac{E}{0.98}
$$

$$
I_e=\frac{520}{0.98}
$$

$$
I_e\approx 530.612\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $520\,\mathrm{kg\,CO_2e/MWh}$

#### 3. Heat pump average

A heat pump supplies several units of heat per unit of purchased electricity.

$$
I_h=\frac{E}{COP}
$$

$$
I_h=\frac{520}{2.2}
$$

$$
I_h\approx 236.364\,\mathrm{kg\,CO_2e/MWh}
$$

$E$ · Average grid factor · $520\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $2.2$

#### 4. Marginal avoided

For an incremental change use the marginal grid factor. Positive values favour switching.

$$
\Delta{I}_m=I_g-\frac{E_m}{COP}
$$

$$
\Delta{I}_m=217.3913-\frac{720}{2.2}
$$

$$
\Delta{I}_m\approx -109.881\,\mathrm{kg\,CO_2e/MWh}
$$

$I_g$ · Boiler intensity · $217.391304\,\mathrm{kg\,CO_2e/MWh}$  
$E_m$ · Marginal grid factor · $720\,\mathrm{kg\,CO_2e/MWh}$  
$COP$ · Heating COP · $2.2$

A higher marginal factor increases the emissions caused by additional power. The sign of the avoided total tests whether the switch reduces emissions.

### Study task

Combine an hourly thermal load with two explicit electricity-factor scenarios. Identify hours in which the preferred technology changes and quantify annual differences between load-weighted and unweighted factors.

Break-even grid intensity with separate average and marginal scenarios.

[GHG Protocol · Scope 2 guidance](https://ghgprotocol.org/scope-2-guidance) · [US DOE · Industrial heat pumps for steam and fuel savings](https://www.energy.gov/sites/prod/files/2014/05/f15/heatpump.pdf)

## ESF18 · Economics of useful energy

How many operating hours justify a new heat pump?

### Decide which heat purchases the project can avoid

A manufacturer buys hot water from a neighbouring utility plant at CAD 65 per MWh delivered. A proposed one-megawatt heat pump would cover the steady portion of demand. The existing supplier would still cover maintenance and peaks. Start the valuation at the heat meter where responsibility changes hands. A megawatt-hour counts toward the proposed project only when it meets the required conditions and reduces the bill for purchased heat. Electricity consumed during a failed trial still costs money even if the supplier must cover the entire load.

Read the supply contract alongside the operating record. If a minimum annual purchase commitment remains in force, displacing heat below that commitment may save no cash. The base model assumes every useful megawatt-hour from the pump avoids the full tariff. That assumption makes annual avoided purchases proportional to useful output. If the contract has a minimum, split each year into the avoidable portion and the committed balance before applying the tariff. This change can affect utilization more than a small change in compressor efficiency.

![The compressor requires an initial investment and a replacement in year eight. Dollar values sit at their payment dates. The annual comparison uses a common 1 MW useful heat service.](ESF18_equipment.svg)

The compressor requires an initial investment and a replacement in year eight. Dollar values sit at their payment dates. The annual comparison uses a common 1 MW useful heat service.

### Construct the physical denominator

For each interval take the smallest of useful demand, heat obtainable from the source and equipment capacity at the required temperature. Multiply by the interval duration and sum through the year. Dividing annual output by rated capacity gives equivalent full-load hours. A one-megawatt unit delivering 0.75 MW for 6,000 hours supplies 4,500 MWh. The same annual output could come from running at rated duty for 4,500 hours. Both records enter the base model at the same utilization.

The two schedules can have different costs. At part load the compressor may operate at a different COP and the electrical peak may shift. Calculate seasonal COP by dividing delivered heat by total electricity across those intervals. If the price varies with time, divide total energy charges by total purchased electricity to recover a single equivalent energy price. Preserve any demand charges separately. This procedure explains exactly which features of an hourly schedule survive in the simplified calculation and which need another term.

![Timing a compressor replacement. The compressor is replaced once in year eight. The original exchangers remain in service throughout the project.](ESF18_detail.svg)

Timing a compressor replacement. The compressor is replaced once in year eight. The original exchangers remain in service throughout the project.

**Why does a 100 kCAD future payment move the heat cost above the purchased heat price?**

Use the case A capital cost of 650 kCAD, annual fixed cost of 12 kCAD, electricity at 88 CAD/MWh and COP of 3. Change utilization to 2,300 full-load hours each year. Assume year-end payments, no downtime and no residual value.

#### 1. Discount the compressor

The payment belongs at the end of year eight. The heat exchangers need no second purchase in this test.

$$
K_R=\frac{K_8}{(1+r)^8}
$$

$$
K_R=\frac{100}{(1.06)^8}
$$

$$
K_R\approx62.74\,\mathrm{kCAD}
$$



#### 2. Discount useful heat

Annual heat is 2,300 MWh. Apply the same real discount rate to the 15 equal deliveries. The annuity factor is 9.712249.

$$
E=H\frac{1-(1+r)^{-N}}{r}
$$

$$
E=2300\frac{1-(1.06)^{-15}}{0.06}
$$

$$
E\approx22338.17\,\mathrm{MWh}
$$



#### 3. Add the replacement cost per unit

The model without replacement gives 63.65 CAD/MWh, including electricity. Adding the discounted compressor puts heat above the 65 CAD/MWh reference.

$$
L=L_0+\frac{1000K_R}{E}
$$

$$
L=63.6489+\frac{1000(62.7412)}{22338.17}
$$

$$
L\approx66.46\,\mathrm{CAD/MWh}
$$



### Translate the project into dated cash flows

Use the first worked setting. The plant pays CAD 650,000 for installation at the start. Each year it pays CAD 12,000 for fixed maintenance and purchases 1,500 MWh of electricity to deliver 4,500 MWh of useful heat at COP 3. With the stated power price of CAD 88 per MWh, the annual energy bill is CAD 132,000. The avoided heat bill is CAD 292,500. Subtracting both recurring costs leaves CAD 148,500 per year before the scheduled replacement.

At the end of year eight the project also spends CAD 100,000. With a 6% real discount rate, its present burden is about CAD 62,741. Treating replacement as an immediate expense overstates its effect. Omitting it because it falls outside a short payback window overstates project value. Write all future prices in currency with the same purchasing power as the initial quote. A nominal forecast requires a corresponding nominal discount rate and an explicit price path.

![Read the crossings with the dashed alternative. Fixed cost per unit falls with annual output.](ESF18_study.svg)

Read the crossings with the dashed alternative. Fixed cost per unit falls with annual output.

### Recover a tariff that gives zero project value

Imagine selling all the project’s useful heat at one constant real tariff. Its present revenue equals the tariff multiplied by the sum of annual heat quantities weighted by their payment dates. Equate that revenue to the present value of all costs. The resulting tariff is the levelized cost of delivered heat. On the first setting the discounted quantity is about 43,705 MWh. The physical heat produced over fifteen years is 67,500 MWh. The difference reflects the timing of receipts.

Capital, replacement and fixed maintenance together amount to CAD 829,288 in present value. Spread over the discounted quantity, they contribute CAD 18.97 per MWh. Electricity adds CAD 29.33 per MWh. Keeping the intermediate values unrounded gives CAD 48.31 per MWh. The difference from the CAD 65 purchase tariff is worth roughly CAD 729,528 today. Recalculate the result directly from the year-by-year cash flows. This independent route is particularly effective at exposing errors of a thousand in the capital-cost units.

### Find the assumption worth negotiating

Convert the fixed present cost into an equivalent annual charge of approximately CAD 85,386. Every useful megawatt-hour earns CAD 65 less CAD 88/3 in avoided variable expense. The project therefore needs about 2,394 equivalent full-load hours per year under these assumptions. At 4,500 hours it can tolerate a substantial loss of operating time before the investment changes sign. At a proposed site near the crossing, a reliable source availability agreement could matter more than a modest equipment discount.

Now hold 4,500 hours and solve for the maximum initial investment. The present value of recurring benefits less the discounted replacement is about CAD 1.380 million. Compare that ceiling with the full installed scope, including interconnections and any required upgrades. A supplier quote that excludes electrical infrastructure cannot settle the decision. Report the remaining cost allowance alongside the source and operating assumptions that support it. The allowance shrinks immediately if the tariff ceases to be fully avoidable.

### Separate a dispatch choice from an investment choice

A heat pump already installed at the site operates at a COP of three and buys electricity at CAD 90/MWh. Its variable electricity cost is CAD 30/MWh of heat. A competing heat contract charges CAD 50/MWh. Ignoring other variable costs, running the pump saves CAD 20 for each useful MWh. The sunk installation expense does not change that hourly choice.

For a proposed installation with CAD 60,000 in equivalent annual fixed charges, the same margin requires 3,000 MWh of useful heat per year. A 1 MW unit therefore needs 3,000 equivalent full-load hours. Check whether the coincident source actually supports them. Include avoidable maintenance and future replacements in a forward comparison, and count a retained backup expense only to the extent it changes between alternatives.

### Compare the worked cases

Annual utilization spreads the fixed charges enough to beat the purchased heat contract. The switching price leaves room above the assumed tariff.

Lower utilization and higher capital cost move the break-even power price below the assumed tariff. A positive technical COP cannot establish project value.

**Case A**

Annual full-load hours 4500 h · Real discount rate 6 % · Electricity 88 CAD/MWh · Seasonal COP 3 – · Incremental installed cost 650 kCAD

#### 1. Real discount fraction

Use a fractional discount rate in the present value factors.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{6}{100}
$$

$$
r=0.06
$$

$R_{\mathrm{pct}}$ · Real discount rate (percentage points) · $6$

#### 2. 15-year annuity factor

Sum the present value of 15 equal end-of-year payments.

$$
A=\frac{1-{\left(1+r\right)}^{-15}}{r}
$$

$$
A=\frac{1-{\left(1+0.06\right)}^{-15}}{0.06}
$$

$$
A\approx 9.71225\,\mathrm{y}
$$

$r$ · Real discount fraction · $0.06$

#### 3. Present fixed cost

Add the year-eight replacement and annual fixed costs to the initial capital in thousands of dollars.

$$
C=K+\frac{100}{{\left(1+r\right)}^{8}}+12\,A
$$

$$
C=650+\frac{100}{{\left(1+0.06\right)}^{8}}+12\times 9.712249
$$

$$
C\approx 829.288\,\mathrm{kCAD}
$$

$K$ · Incremental installed cost · $650\,\mathrm{kCAD}$  
$r$ · Real discount fraction · $0.06$  
$A$ · 15-year annuity factor · $9.71224899\,\mathrm{y}$

#### 4. Present heat at 1 MW

At 1 MW of output, each full-load hour supplies 1 MWh. Discount heat on the same schedule as costs.

$$
E=H\,A
$$

$$
E=4500\times 9.712249
$$

$$
E\approx 43705.1\,\mathrm{MWh}
$$

$H$ · Annual full-load hours · $4500\,\mathrm{h}$  
$A$ · 15-year annuity factor · $9.71224899\,\mathrm{y}$

#### 5. Levelized cost above sunk assets

Convert fixed costs to dollars before dividing by discounted heat. Add the variable electricity charge.

$$
L=\frac{1000\,C}{E}+\frac{p}{COP}
$$

$$
L=\frac{1000\times 829.2882}{43705.12}+\frac{88}{3}
$$

$$
L\approx 48.308\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $829.288225\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $43705.1204\,\mathrm{MWh}$  
$p$ · Electricity · $88\,\mathrm{CAD/MWh}$  
$COP$ · Seasonal COP · $3$

#### 6. Break-even power price

Solve for the electricity price that matches the 65 CAD/MWh heat benchmark.

$$
p_*=\left(65-\frac{1000\,C}{E}\right)\,COP
$$

$$
p_*=\left(65-\frac{1000\times 829.2882}{43705.12}\right)\times 3
$$

$$
p_*\approx 138.076\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $829.288225\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $43705.1204\,\mathrm{MWh}$  
$COP$ · Seasonal COP · $3$

#### 7. NPV vs purchased heat

Discount the unit savings over the delivered heat and convert dollars to thousands.

$$
NPV=\frac{\left(65-L\right)\,E}{1000}
$$

$$
NPV=\frac{\left(65-48.30796\right)\times 43705.12}{1000}
$$

$$
NPV\approx 729.528\,\mathrm{kCAD}
$$

$L$ · Levelized cost above sunk assets · $48.3079573\,\mathrm{CAD/MWh}$  
$E$ · Present heat at 1 MW · $43705.1204\,\mathrm{MWh}$

**Case B**

Annual full-load hours 2300 h · Real discount rate 9 % · Electricity 114 CAD/MWh · Seasonal COP 2.4 – · Incremental installed cost 870 kCAD

#### 1. Real discount fraction

Use a fractional discount rate in the present value factors.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{9}{100}
$$

$$
r=0.09
$$

$R_{\mathrm{pct}}$ · Real discount rate (percentage points) · $9$

#### 2. 15-year annuity factor

Sum the present value of 15 equal end-of-year payments.

$$
A=\frac{1-{\left(1+r\right)}^{-15}}{r}
$$

$$
A=\frac{1-{\left(1+0.09\right)}^{-15}}{0.09}
$$

$$
A\approx 8.06069\,\mathrm{y}
$$

$r$ · Real discount fraction · $0.09$

#### 3. Present fixed cost

Add the year-eight replacement and annual fixed costs to the initial capital in thousands of dollars.

$$
C=K+\frac{100}{{\left(1+r\right)}^{8}}+12\,A
$$

$$
C=870+\frac{100}{{\left(1+0.09\right)}^{8}}+12\times 8.060688
$$

$$
C\approx 1016.91\,\mathrm{kCAD}
$$

$K$ · Incremental installed cost · $870\,\mathrm{kCAD}$  
$r$ · Real discount fraction · $0.09$  
$A$ · 15-year annuity factor · $8.06068843\,\mathrm{y}$

#### 4. Present heat at 1 MW

At 1 MW of output, each full-load hour supplies 1 MWh. Discount heat on the same schedule as costs.

$$
E=H\,A
$$

$$
E=2300\times 8.060688
$$

$$
E\approx 18539.6\,\mathrm{MWh}
$$

$H$ · Annual full-load hours · $2300\,\mathrm{h}$  
$A$ · 15-year annuity factor · $8.06068843\,\mathrm{y}$

#### 5. Levelized cost above sunk assets

Convert fixed costs to dollars before dividing by discounted heat. Add the variable electricity charge.

$$
L=\frac{1000\,C}{E}+\frac{p}{COP}
$$

$$
L=\frac{1000\times 1016.915}{18539.58}+\frac{114}{2.4}
$$

$$
L\approx 102.351\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $1016.91489\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $18539.5834\,\mathrm{MWh}$  
$p$ · Electricity · $114\,\mathrm{CAD/MWh}$  
$COP$ · Seasonal COP · $2.4$

#### 6. Break-even power price

Solve for the electricity price that matches the 65 CAD/MWh heat benchmark.

$$
p_*=\left(65-\frac{1000\,C}{E}\right)\,COP
$$

$$
p_*=\left(65-\frac{1000\times 1016.915}{18539.58}\right)\times 2.4
$$

$$
p_*\approx 24.3576\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $1016.91489\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $18539.5834\,\mathrm{MWh}$  
$COP$ · Seasonal COP · $2.4$

#### 7. NPV vs purchased heat

Discount the unit savings over the delivered heat and convert dollars to thousands.

$$
NPV=\frac{\left(65-L\right)\,E}{1000}
$$

$$
NPV=\frac{\left(65-102.351\right)\times 18539.58}{1000}
$$

$$
NPV\approx -692.472\,\mathrm{kCAD}
$$

$L$ · Levelized cost above sunk assets · $102.351011\,\mathrm{CAD/MWh}$  
$E$ · Present heat at 1 MW · $18539.5834\,\mathrm{MWh}$

### Where does the investment break even?

The zero contour divides positive and negative present values. Low annual use can leave too little volume to recover fixed expenses even with inexpensive electricity. The map assumes a 1 MW thermal installation and unchanged demand for 15 years.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF18_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Annual full-load hours (h) · 4500 → 1800

Electricity (CAD/MWh) · 88 → 60

NPV vs purchased heat (kCAD) · 729.528 → -42.5961

[Map data](ESF18_map.csv)

### Predict the outcome

Does cheap electricity guarantee a positive NPV?

Short utilization can prevent the project from recovering fixed costs. First evaluate the cost with power price set analytically to zero.

### Core equations

A one-megawatt heating project replaces purchased useful heat at CAD 65 per MWh. The installed investment is incremental. Both options share the same sunk infrastructure. The pump consumes electricity at a constant seasonal COP. A fixed annual maintenance charge remains even in a low-utilization year, so capital and fixed costs per MWh rise when operating hours fall.

$$A=\frac{1-(1+r)^{-15}}r,\quad L=\frac{1000[K+100(1+r)^{-8}+12A]}{HA}+\frac{p}{COP}$$

- $A$ — Present value factor for annual payments (years)
- $r$ — Annual real discount rate (fraction)
- $L$ — Levelized useful heat cost (CAD/MWh)
- $K$ — Initial installed cost (kCAD)
- $H$ — Annual heat from 1 MW unit (MWh/y)
- $p$ — Power price (CAD/MWh)
- $COP$ — Seasonal heating coefficient (–)

Assume a 15-year life, real cash flows at each year end, CAD 12,000 annual maintenance, a CAD 100,000 replacement at the end of year eight and no residual value. The input cost is in thousands of Canadian dollars. A one-megawatt unit delivers one MWh per equivalent full-load hour. No grants, taxes, escalation, demand charges or outage penalties enter this comparison.

A useful unit cost must compare like services at equal dates. Discount each annual quantity by the same factors as the cost stream to obtain the constant real tariff that exactly recovers project expenditure. This weighting is an economic equivalence. It does not reduce the physical quantity of heat. A negative break-even electricity price means free electricity would still leave fixed costs too high.

### Derivation

**Collapse a series of annual receipts**

Let v = 1/(1 + r) be the one-year discount factor. For a constant year-end payment the present multiplier is A = v + v² + … + v¹⁵. Subtract vA from A, leaving v − v¹⁶. Dividing by 1 − v gives [1 − (1 + r)⁻¹⁵]/r. The first term is discounted because the first operating receipt arrives after one year.

**Separate fixed obligations from the contribution margin**

Convert the initial cost K from thousands to CAD. Define fixed present cost F = 1,000K + 100,000v⁸ + 12,000A. Each annual MWh of useful heat earns margin m = 65 − p/C, with p the electricity price and C the seasonal COP. Annual production H gives project value HmA − F. All terms now have the same currency and valuation date.

**Solve for the decision boundary**

Setting project value to zero yields H* = F/(mA) for positive margin. If m is zero or negative, additional hours cannot recover positive fixed cost. Alternatively divide the zero-value equation by HA and solve for p to obtain C[65 − F/(HA)]. The latter is a ceiling on the electricity energy price for that utilization. It excludes independent peak charges.

Discount fifteen equal end-of-year payments as a geometric series. Subtract the series multiplied by 1/(1+r) from itself to obtain A. Its zero-rate limit is fifteen.

Add capital at time zero, replacement at year eight and the annuity of annual maintenance. Convert kCAD to CAD before dividing by present heat.

Add the electric cost per unit of useful heat. Equate L with 65 and solve for power price. Multiply the cost advantage by discounted heat and divide by 1,000 to obtain incremental NPV in kCAD.

### Can a cheaper heat source become more expensive at low utilization?

Compare two hypothetical heaters over ten years at a real discount rate of 8%, with no salvage value. An efficient unit costs CAD 100,000 more initially and saves CAD 20 per MWh of delivered heat. Its extra fixed annual maintenance is CAD 2,000. The annuity present-value factor is [1 − (1.08)⁻¹⁰] ÷ 0.08 = 6.710. Recovering the extra capital requires about CAD 14,903 per year, giving a break-even annual output of (14,903 + 2,000) ÷ 20 = 845 MWh to the nearest MWh. At 600 MWh/year the net annual benefit is CAD 10,000, worth only about CAD 67,100 today. At 1,000 MWh/year it rises to CAD 18,000, worth about CAD 120,780 today. The preferred option switches even though unit energy prices stay fixed. Check expected production hours before ranking equipment by variable cost.

**Introduce a monthly demand charge**

Assume the first setting and a hypothetical CAD 22 per kW monthly demand tariff. At full duty the pump draws 1,000/3 = 333.33 kW. If that entire draw increases the billed site maximum in every month, annual demand cost is 12 × 22 × 1,000/3 = CAD 88,000. Treat the monthly payments as a year-end total for consistency with the screening model.

**Identify the critical tariff**

The original equivalent annual benefit is CAD 729,528 divided by 9.71225, or about CAD 75,114. Across twelve monthly peaks of 333.33 kW each, the break-even charge is CAD 18.78 per kW per month. At CAD 22 the investment value falls to approximately negative CAD 125,150. This switch in value occurs with unchanged delivered heat, electricity consumption and energy price.

**Test measured coincidence**

If the metered increase in each monthly maximum is only 100 kW, the additional annual cost falls to CAD 26,400. The revised project value is about positive CAD 473,124. Reconstruct each billing interval with and without the proposed load, then apply the tariff to the difference in monthly maxima. A compressor rating alone does not establish the billed increment.

### A cheap megawatt-hour that cannot be delivered

A project estimate spreads annual fixed cost across every hour of nameplate capability. Maintenance, low demand and source interruptions leave many hours without useful output. Build the denominator from heat actually delivered at the user’s required temperature. Discount capital, replacements, residual value and operating expenses on a consistent real or nominal basis. Compare incremental cash flows against the same service alternative, with explicit assumptions about what happens during outages. Metered energy, peak import and contracted capacity can each appear on a bill. A low commodity price alone does not settle the investment decision.

### Check your reasoning

**Annualized fixed cost is CAD 120,000 for a 1 MW heater. Variable expense is CAD 30/MWh heat. Does a cost estimate at 6,000 full-load hours hold at 3,000 hours?**

- At 6,000 MWh, fixed cost = 120,000 ÷ 6,000 = 20 CAD/MWh. Total = 50 CAD/MWh.
- At 3,000 MWh, fixed cost = 120,000 ÷ 3,000 = 40 CAD/MWh.
- Revised total = 40 + 30 = 70 CAD/MWh. Relative rise = 40%.

The output assumption changes the ranking against a CAD 60/MWh alternative.

**A project costs CAD 100,000 now and saves CAD 60,000 at each of the next two year-ends. A CAD 15,000 replacement is due at year two. At 10%, is NPV positive?**

- Year-one present saving = 60,000 ÷ 1.10 = 54545.45 CAD.
- Year-two net receipt = 60,000 − 15,000 = 45000 CAD. Discounted value = 37190.08 CAD.
- NPV = −100,000 + 60,000/1.10 + 45,000/1.10² ≈ -8264.46 CAD.

The negative value reverses the conclusion from simply adding undiscounted receipts. Retain full precision until the end.

**Purchased heat costs CAD 65/MWh. A heat pump has COP 3 and fixed charges of CAD 20 per MWh delivered at planned utilization. Is electricity at CAD 150/MWh competitive?**

- Allowable electricity expense = 65 − 20 = 45 CAD/MWh heat.
- Break-even electricity price = 45 × 3 = 135 CAD/MWh electricity.
- At the quoted price, delivered cost = 20 + 150 ÷ 3 = 70 CAD/MWh heat.

The pump exceeds the heat purchase price by CAD 5/MWh at this utilization. Higher operating hours could dilute fixed expense.

**Find levelized cost above sunk assets (CAD/MWh).**

Annual full-load hours 6900 h · Real discount rate 6 % · Electricity 88 CAD/MWh · Seasonal COP 3 – · Incremental installed cost 650 kCAD

#### 1. Real discount fraction

Use a fractional discount rate in the present value factors.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{6}{100}
$$

$$
r=0.06
$$

$R_{\mathrm{pct}}$ · Real discount rate (percentage points) · $6$

#### 2. 15-year annuity factor

Sum the present value of 15 equal end-of-year payments.

$$
A=\frac{1-{\left(1+r\right)}^{-15}}{r}
$$

$$
A=\frac{1-{\left(1+0.06\right)}^{-15}}{0.06}
$$

$$
A\approx 9.71225\,\mathrm{y}
$$

$r$ · Real discount fraction · $0.06$

#### 3. Present fixed cost

Add the year-eight replacement and annual fixed costs to the initial capital in thousands of dollars.

$$
C=K+\frac{100}{{\left(1+r\right)}^{8}}+12\,A
$$

$$
C=650+\frac{100}{{\left(1+0.06\right)}^{8}}+12\times 9.712249
$$

$$
C\approx 829.288\,\mathrm{kCAD}
$$

$K$ · Incremental installed cost · $650\,\mathrm{kCAD}$  
$r$ · Real discount fraction · $0.06$  
$A$ · 15-year annuity factor · $9.71224899\,\mathrm{y}$

#### 4. Present heat at 1 MW

At 1 MW of output, each full-load hour supplies 1 MWh. Discount heat on the same schedule as costs.

$$
E=H\,A
$$

$$
E=6900\times 9.712249
$$

$$
E\approx 67014.5\,\mathrm{MWh}
$$

$H$ · Annual full-load hours · $6900\,\mathrm{h}$  
$A$ · 15-year annuity factor · $9.71224899\,\mathrm{y}$

#### 5. Levelized cost above sunk assets

Convert fixed costs to dollars before dividing by discounted heat. Add the variable electricity charge.

$$
L=\frac{1000\,C}{E}+\frac{p}{COP}
$$

$$
L=\frac{1000\times 829.2882}{67014.52}+\frac{88}{3}
$$

$$
L\approx 41.7081\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $829.288225\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $67014.518\,\mathrm{MWh}$  
$p$ · Electricity · $88\,\mathrm{CAD/MWh}$  
$COP$ · Seasonal COP · $3$

More hours spread the present value of fixed charges over more useful heat. The energy cost per unit stays fixed.

**Find npv vs purchased heat (kCAD).**

Annual full-load hours 2300 h · Real discount rate 12.25 % · Electricity 114 CAD/MWh · Seasonal COP 2.4 – · Incremental installed cost 870 kCAD

#### 1. Real discount fraction

Use a fractional discount rate in the present value factors.

$$
r=\frac{R_{\mathrm{pct}}}{100}
$$

$$
r=\frac{12.25}{100}
$$

$$
r=0.1225
$$

$R_{\mathrm{pct}}$ · Real discount rate (percentage points) · $12.25$

#### 2. 15-year annuity factor

Sum the present value of 15 equal end-of-year payments.

$$
A=\frac{1-{\left(1+r\right)}^{-15}}{r}
$$

$$
A=\frac{1-{\left(1+0.1225\right)}^{-15}}{0.1225}
$$

$$
A\approx 6.72092\,\mathrm{y}
$$

$r$ · Real discount fraction · $0.1225$

#### 3. Present fixed cost

Add the year-eight replacement and annual fixed costs to the initial capital in thousands of dollars.

$$
C=K+\frac{100}{{\left(1+r\right)}^{8}}+12\,A
$$

$$
C=870+\frac{100}{{\left(1+0.1225\right)}^{8}}+12\times 6.720922
$$

$$
C\approx 990.325\,\mathrm{kCAD}
$$

$K$ · Incremental installed cost · $870\,\mathrm{kCAD}$  
$r$ · Real discount fraction · $0.1225$  
$A$ · 15-year annuity factor · $6.72092192\,\mathrm{y}$

#### 4. Present heat at 1 MW

At 1 MW of output, each full-load hour supplies 1 MWh. Discount heat on the same schedule as costs.

$$
E=H\,A
$$

$$
E=2300\times 6.720922
$$

$$
E\approx 15458.1\,\mathrm{MWh}
$$

$H$ · Annual full-load hours · $2300\,\mathrm{h}$  
$A$ · 15-year annuity factor · $6.72092192\,\mathrm{y}$

#### 5. Levelized cost above sunk assets

Convert fixed costs to dollars before dividing by discounted heat. Add the variable electricity charge.

$$
L=\frac{1000\,C}{E}+\frac{p}{COP}
$$

$$
L=\frac{1000\times 990.3254}{15458.12}+\frac{114}{2.4}
$$

$$
L\approx 111.565\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $990.325357\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $15458.1204\,\mathrm{MWh}$  
$p$ · Electricity · $114\,\mathrm{CAD/MWh}$  
$COP$ · Seasonal COP · $2.4$

#### 6. Break-even power price

Solve for the electricity price that matches the 65 CAD/MWh heat benchmark.

$$
p_*=\left(65-\frac{1000\,C}{E}\right)\,COP
$$

$$
p_*=\left(65-\frac{1000\times 990.3254}{15458.12}\right)\times 2.4
$$

$$
p_*\approx 2.24386\,\mathrm{CAD/MWh}
$$

$C$ · Present fixed cost · $990.325357\,\mathrm{kCAD}$  
$E$ · Present heat at 1 MW · $15458.1204\,\mathrm{MWh}$  
$COP$ · Seasonal COP · $2.4$

#### 7. NPV vs purchased heat

Discount the unit savings over the delivered heat and convert dollars to thousands.

$$
NPV=\frac{\left(65-L\right)\,E}{1000}
$$

$$
NPV=\frac{\left(65-111.5651\right)\times 15458.12}{1000}
$$

$$
NPV\approx -719.808\,\mathrm{kCAD}
$$

$L$ · Levelized cost above sunk assets · $111.565056\,\mathrm{CAD/MWh}$  
$E$ · Present heat at 1 MW · $15458.1204\,\mathrm{MWh}$

A higher discount rate reduces the weight of later operating cash flows. Test that effect alongside the discounted replacement expense.

### Study task

Build a two-dimensional utilization and price sensitivity. Solve for the zero-NPV curve, then repeat after adding a replacement during the project life. Explain which operating regimes change recommendation.

A levelized cost per unit of useful heat and a switching price.

[National Laboratory of the Rockies · Levelized cost method](https://www.nlr.gov/analysis/tech-lcoe-documentation) · [US DOE · Industrial heat pumps for steam and fuel savings](https://www.energy.gov/sites/prod/files/2014/05/f15/heatpump.pdf)

## ESF19 · Uncertainty and model validation

How can more correlation reduce prediction uncertainty?

### A heat pump passes its average test but approaches a feeder limit

A plant intends to reserve 435 kW of electrical capacity for a heat pump. The process requires 1,200 kW of heat, and an operating map predicts a heating coefficient of performance of 3.0. Dividing gives 400 kW of expected electrical input to first order. A 35 kW margin looks comfortable until the engineer asks what the estimate represents. Is it the average electrical demand at a repeatable condition, the next meter reading, or the highest demand during a full shift?

Choose the object of the prediction before calculating an interval. Suppose the grid constraint applies to an interval average. Build the thermal duty, coefficient of performance and electrical validation reading over comparable intervals. An instantaneous compressor current spike may matter for a different equipment assessment, but it cannot be substituted for a billed demand average. Likewise a shift total divided by shift length removes the variation that can produce peak intervals. The lesson describes a single operating condition and one future observation on a consistent time basis.

![Flow and temperature measurements determine the heat rate. A model converts heat to expected electricity use. Compare the predicted interval with a separately metered power value.](ESF19_equipment.svg)

Flow and temperature measurements determine the heat rate. A model converts heat to expected electricity use. Compare the predicted interval with a separately metered power value.

### Trace the uncertainty back to its physical origin

On the water side, a flowmeter and two temperature probes give an estimated duty through mass flow times specific heat times temperature rise. An offset common to both probes cancels in their difference. A gain error in the flowmeter acts directly on the duty. The coefficient of performance might come from a regression using the same inlet and outlet temperatures. In that case the temperature errors affect two model quantities, and the direction of their influence depends on the slopes of the fitted performance surface.

Consider an extreme case in which the reported coefficient is calculated by dividing this same measured heat by the electrical reading being checked. Substituting that coefficient back into heat divided by coefficient reproduces the electrical reading exactly. The equality would survive a serious error in the heat meter. For a meaningful test, estimate performance from an earlier campaign or an independent map, freeze the fitted coefficients, and compare against future electrical data. Record the measurement dependencies that persist between the calibration and prediction periods.

![Correlation in a ratio. The same fractional error direction in heat and COP partially cancels in their ratio. Opposite directions reinforce each other.](ESF19_detail.svg)

Correlation in a ratio. The same fractional error direction in heat and COP partially cancels in their ratio. Opposite directions reinforce each other.

**Would the upper end of a two-sided 95% prediction interval fit under 440 kW?**

Hold the relative standard uncertainties at 3% for heat and 5% for COP. The two correlations are sensitivity tests. This separate screen uses 440 kW as a hypothetical limit, distinct from the 435 kW allocation in the opening example. Assume a first-order approximation, an independent residual and an approximately normal combined prediction error. A prediction interval does not guarantee capacity.

#### 1. Propagate the correlated inputs

The derivative with respect to COP is negative. At a positive correlation of 0.80 the covariance term subtracts from relative variance.

$$
V=a^2+b^2-2\rho ab
$$

$$
V=0.03^2+0.05^2-2(0.8)(0.03)(0.05)
$$

$$
V=0.0010
$$



#### 2. Include the model residual

For expected power 400 kW the propagated input uncertainty is 12.65 kW. The independent 12 kW component adds in variance, even if the input errors partially cancel.

$$
s=\sqrt{P^2V+s_r^2}
$$

$$
s=\sqrt{400^2(0.001)+12^2}
$$

$$
s\approx17.44\,\mathrm{kW}
$$



#### 3. Test the upper endpoint

Changing correlation to −0.40 raises relative variance to 0.0046 and the endpoint to 458.14 kW. Estimate covariance from paired errors or the underlying measurements before accepting either assumption.

$$
P_U=P+1.96s
$$

$$
P_U=400+1.96(17.4356)
$$

$$
P_U\approx434.17\,\mathrm{kW}
$$



### Compute a prediction interval for the proposed operating point

Assume relative standard uncertainties of 3% for heat duty and 5% for the coefficient, with a correlation of 0.40. Taken separately, the two first-order contributions to electrical uncertainty have magnitudes of 12 and 20 kW. The sensitivities have opposite signs. Their combined variance is 12² + 20² − 2 × 0.40 × 12 × 20 = 352 kW². The standard uncertainty of the estimated input is therefore 18.76 kW. If the correlation were omitted, the same calculation would give 23.32 kW.

Now include the specified 12 kW independent scatter representing unexplained variation and future observation error. Its variance adds 144 kW², giving a predictive standard deviation of √496 = 22.27 kW. An approximate central 95% normal prediction interval runs from 356.35 to 443.65 kW. A reserved observation of 440 kW lies inside this interval, about 1.80 predictive standard deviations above the central estimate. The model remains plausible for that observation even though the measured draw exceeds the 435 kW allocation. Model validation and compliance answer different questions.

![A common positive sensor error partly cancels when dividing one measurement by another.](ESF19_study.svg)

A common positive sensor error partly cancels when dividing one measurement by another.

### Translate the distribution into a design decision

If the decision concerns an upper electrical allocation, calculate the probability above that limit. In the illustrative normal model the standardized distance to 435 kW is 35/22.27 = 1.57. The upper tail contains about 5.8% of the probability. The one-sided 95th percentile is about 436.6 kW. A design criterion allowing at most a 5% exceedance probability in one interval would therefore be missed. The appropriate tolerance must come from the operating requirement and consequences, rather than a customary choice of statistical confidence.

Would a more precise heat meter resolve the concern? Holding correlation and all other inputs fixed, halving heat uncertainty from 3% to 1.5% reduces the predictive standard deviation to 22.00 kW. Halving performance uncertainty from 5% to 2.5% instead reduces it to 17.09 kW. The latter change would lower the one-sided 95th percentile to about 428.1 kW. Before committing to either improvement, reconstruct the covariance after the change. Altering a shared sensor can also alter correlation, making a simple one-input sensitivity study an imperfect forecast.

### Look for evidence the interval model has failed

The ratio responds more strongly to a downward error in the coefficient than to an equal upward error. At 1,200 kW of heat, coefficients of 2.7 and 3.3 give 444.44 and 363.64 kW. Their midpoint is 404.04 kW, above the original 400 kW. This curvature explains why the ratio of average inputs can differ from average electrical demand. Small relative errors favour the linear approximation. Wider distributions require a physically credible positive range for performance and an explicit check of the upper tail.

For independent validation, plot standardized residuals against source temperature, load and time. A run of positive errors on cold mornings suggests a missing mechanism such as a performance penalty during warm-up. Increasing the scatter until every point fits would hide that pattern. Compare coverage within each operating regime, report the number of withheld intervals and examine how many genuinely independent events they represent. Repeated hours from one cold spell offer less evidence about winter extremes than equally many observations from separate weather events.

### Distinguish calibration uncertainty from repeatability

Suppose a meter has a common calibration uncertainty of 2% and independent reading noise of 4%, each expressed as a relative standard deviation. Averaging 16 equal, independent readings reduces the random contribution to 1%. The common component persists. Combining those independent contributions in quadrature gives approximately 2.24%, compared with an incorrect 1.12% if the entire single-reading uncertainty were divided by four.

More frequent logging cannot remove a fixed calibration error. A separate reference instrument may be worth more than another month of observations. When the same instrument enters both sides of a ratio, model its shared component explicitly before adding independent errors. If the resulting prediction lies near an equipment limit, test the decision using plausible joint extremes and check the interval against unseen readings.

### Compare the worked cases

The 440 kW reading is within the approximate interval, close to its upper edge. It merits follow-up across more records.

Negative correlation reinforces the two error contributions. The wider interval weakens the ability of a single observation to discriminate between models.

**Case A**

Error correlation 0.4 – · Useful heat 1200 kW · Heat uncertainty 3 % · Expected COP 3 – · COP uncertainty 5 %

#### 1. Estimated input

Use the predicted heat duty and coefficient of performance at the same operating point.

$$
P=\frac{Q}{C}
$$

$$
P=\frac{1200}{3}
$$

$$
P=400\,\mathrm{kW}
$$

$Q$ · Useful heat · $1200\,\mathrm{kW}$  
$C$ · Expected COP · $3$

#### 2. Relative variance

The denominator has a negative derivative, so positive correlation reduces ratio uncertainty.

$$
V={a}^{2}+{b}^{2}-2\,\rho\,a\,b
$$

$$
V={0.03}^{2}+{0.05}^{2}-2\times 0.4\times 0.03\times 0.05
$$

$$
V=0.0022
$$

$a$ · Heat uncertainty · $3\% = 0.03$  
$b$ · COP uncertainty · $5\% = 0.05$  
$\rho$ · Error correlation · $0.4$

#### 3. Standard uncertainty

Take the square root of relative variance before scaling by the predicted load.

$$
u_P=P\,\sqrt{V}
$$

$$
u_P=400\times \sqrt{0.0022}
$$

$$
u_P\approx 18.7617\,\mathrm{kW}
$$

$P$ · Estimated input · $400\,\mathrm{kW}$  
$V$ · Relative variance · $0.0022$

#### 4. Predictive deviation

Add the independent 12 kW residual uncertainty in quadrature.

$$
s=\sqrt{{u_P}^{2}+{12}^{2}}
$$

$$
s=\sqrt{{18.76166}^{2}+{12}^{2}}
$$

$$
s\approx 22.2711\,\mathrm{kW}
$$

$u_P$ · Standard uncertainty · $18.761663\,\mathrm{kW}$

#### 5. Lower 95% limit

Subtract 1.96 predictive standard deviations for the lower normal limit.

$$
P_L=P-1.96\,s
$$

$$
P_L=400-1.96\times 22.27106
$$

$$
P_L\approx 356.349\,\mathrm{kW}
$$

$P$ · Estimated input · $400\,\mathrm{kW}$  
$s$ · Predictive deviation · $22.2710575\,\mathrm{kW}$

#### 6. Upper 95% limit

Add the same margin for the upper normal limit.

$$
P_U=P+1.96\,s
$$

$$
P_U=400+1.96\times 22.27106
$$

$$
P_U\approx 443.651\,\mathrm{kW}
$$

$P$ · Estimated input · $400\,\mathrm{kW}$  
$s$ · Predictive deviation · $22.2710575\,\mathrm{kW}$

#### 7. Residual for 440 kW reading

Standardize the distance from the prediction to the 440 kW threshold.

$$
z=\frac{440-P}{s}
$$

$$
z=\frac{440-400}{22.27106}
$$

$$
z\approx 1.79605\,\sigma
$$

$P$ · Estimated input · $400\,\mathrm{kW}$  
$s$ · Predictive deviation · $22.2710575\,\mathrm{kW}$

**Case B**

Error correlation -0.7 – · Useful heat 1300 kW · Heat uncertainty 5 % · Expected COP 3.2 – · COP uncertainty 6 %

#### 1. Estimated input

Use the predicted heat duty and coefficient of performance at the same operating point.

$$
P=\frac{Q}{C}
$$

$$
P=\frac{1300}{3.2}
$$

$$
P=406.25\,\mathrm{kW}
$$

$Q$ · Useful heat · $1300\,\mathrm{kW}$  
$C$ · Expected COP · $3.2$

#### 2. Relative variance

The denominator has a negative derivative, so positive correlation reduces ratio uncertainty.

$$
V={a}^{2}+{b}^{2}-2\,\rho\,a\,b
$$

$$
V={0.05}^{2}+{0.06}^{2}-2\times \left(-0.7\right)\times 0.05\times 0.06
$$

$$
V=0.0103
$$

$a$ · Heat uncertainty · $5\% = 0.05$  
$b$ · COP uncertainty · $6\% = 0.06$  
$\rho$ · Error correlation · $-0.7$

#### 3. Standard uncertainty

Take the square root of relative variance before scaling by the predicted load.

$$
u_P=P\,\sqrt{V}
$$

$$
u_P=406.25\times \sqrt{0.0103}
$$

$$
u_P\approx 41.2299\,\mathrm{kW}
$$

$P$ · Estimated input · $406.25\,\mathrm{kW}$  
$V$ · Relative variance · $0.0103$

#### 4. Predictive deviation

Add the independent 12 kW residual uncertainty in quadrature.

$$
s=\sqrt{{u_P}^{2}+{12}^{2}}
$$

$$
s=\sqrt{{41.22987}^{2}+{12}^{2}}
$$

$$
s\approx 42.9407\,\mathrm{kW}
$$

$u_P$ · Standard uncertainty · $41.229872\,\mathrm{kW}$

#### 5. Lower 95% limit

Subtract 1.96 predictive standard deviations for the lower normal limit.

$$
P_L=P-1.96\,s
$$

$$
P_L=406.25-1.96\times 42.94068
$$

$$
P_L\approx 322.086\,\mathrm{kW}
$$

$P$ · Estimated input · $406.25\,\mathrm{kW}$  
$s$ · Predictive deviation · $42.940684\,\mathrm{kW}$

#### 6. Upper 95% limit

Add the same margin for the upper normal limit.

$$
P_U=P+1.96\,s
$$

$$
P_U=406.25+1.96\times 42.94068
$$

$$
P_U\approx 490.414\,\mathrm{kW}
$$

$P$ · Estimated input · $406.25\,\mathrm{kW}$  
$s$ · Predictive deviation · $42.940684\,\mathrm{kW}$

#### 7. Residual for 440 kW reading

Standardize the distance from the prediction to the 440 kW threshold.

$$
z=\frac{440-P}{s}
$$

$$
z=\frac{440-406.25}{42.94068}
$$

$$
z\approx 0.785968\,\sigma
$$

$P$ · Estimated input · $406.25\,\mathrm{kW}$  
$s$ · Predictive deviation · $42.940684\,\mathrm{kW}$

### When does shared error reduce uncertainty?

The same relative error in both numerator and denominator partly cancels for positive correlation. At high positive correlation, increasing a very small denominator uncertainty toward the common component can reduce the total. The independent residual term sets a floor.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF19_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Error correlation · 0.4 → 0.95

COP uncertainty (%) · 5 → 3

Predictive deviation (kW) · 22.2711 → 12.5857

[Map data](ESF19_map.csv)

### Predict the outcome

If both relative uncertainties match, what happens as correlation tends to one?

The first-order input variance tends to zero. The independent 12 kW contribution survives, so the prediction interval retains a finite width.

### Core equations

Heat-pump input is a ratio of useful heat to COP. An upward fluctuation in the numerator raises the ratio. An upward fluctuation in the denominator lowers it. Shared sensors can drive both in the same direction, reducing the uncertainty of the ratio. An assumption of independent errors may therefore distort the decision in either direction.

$$P=Q/C,\quad u_P^2=P^2(a^2+b^2-2\rho ab),\quad s=\sqrt{u_P^2+12^2}$$

- $P,Q$ — Electrical input and heating duty (kW)
- $C$ — Heating COP (–)
- $a,b$ — Relative standard uncertainties of Q and C (fractions)
- $\rho$ — Correlation of input errors (–)
- $u_P$ — Standard uncertainty of predicted mean (kW)
- $s$ — Predictive standard deviation (kW)

The gradient converts measurement errors into local changes in electric power. Its two components have opposite signs, which explains the negative covariance term. If COP was itself calculated from the same heat and electrical meters, treating it as a fresh independent observation double counts information. Start with the raw measurement chain and construct its covariance before propagation.

Distinguish uncertainty about expected power from scatter of a future reading. Here a separate independent 12 kW standard deviation combines observation error and model scatter. The interval uses an approximate normal multiplier of 1.96. The 440 kW check is a synthetic observation at the nominal case. Use direct sampling when input distributions are wide, constrained or appreciably skewed.

### Derivation

**Expand about the nominal point**

Write heat and performance as Q(1 + ε) and C(1 + δ), where ε and δ are zero-mean relative errors. Divide the perturbed power by P = Q/C. Expanding (1 + ε)/(1 + δ) through second order gives 1 + ε − δ + δ² − εδ. The first two error terms govern the local spread. The last two show why the nominal ratio can be a biased estimate of the mean.

**Separate bias and variance**

With standard deviations a and b and correlation ρ, the approximate relative mean shift is b² − ρab. For the specified case this gives 0.05² − 0.40 × 0.03 × 0.05 = 0.0019, equivalent to 0.76 kW. The first-order relative variance is a² + b² − 2ρab. The lesson retains the nominal centre because this estimated shift is small relative to the predictive spread.

**Check numerical and physical bounds**

Rewrite the relative variance as (a − b)² + 2ab(1 − ρ). It cannot be negative for a valid correlation. At perfect positive correlation the standard uncertainty is P times the absolute difference of a and b. At perfect negative correlation it is P(a + b). Add the independent observation variance only after converting these relative terms to squared kilowatts.

Linearize the ratio about the input means. Divide the differential by P to obtain dP/P = dQ/Q − dC/C. Keep the first-order terms.

Square, average and use the definition of correlation. The cross term is negative twice the correlation times both relative uncertainties. Multiply by P² for absolute variance.

Add independent scatter in variance units. Compare the signed observed difference with the resulting standard deviation. Simulate correlated normal pairs in the notebook and compare the empirical interval with the linearized limits.

### Can calibration error cancel in an efficiency ratio?

Let useful heat be 800 kW and fuel input 1,000 kW, so the efficiency is 0.80. Assume each reading has 2% relative standard uncertainty. A first-order expansion for the ratio gives relative variance 0.02² + 0.02² − 2ρ × 0.02², where ρ is their correlation. Independent readings give 2.83% relative standard uncertainty, or 0.0226 absolute efficiency. At correlation +0.9 the result falls to 0.89% relative, or 0.0072 absolute. At correlation −0.9 it grows to 3.90% relative, or 0.0312 absolute. A shared multiplicative calibration factor cancels exactly in a ratio if it is the only error and affects both readings identically. Separate random errors still remain. Identify common reference instruments and sampling conditions before drawing correlated samples. Validate predictions against data that do not simply repeat the same shared bias.

**Change the event from one interval to a shift**

Use the same illustrative prediction with mean 400 kW and standard deviation 22.27 kW. Suppose the allocation is raised to 440 kW and the plant experiences eight independent intervals at this condition. A single interval is below the limit with probability Φ[(440 − 400)/22.27] ≈ 0.96376, where Φ denotes the standard normal cumulative distribution.

**Find the probability of any exceedance**

Under independence the probability that all eight stay below the allocation is 0.96376⁸ ≈ 0.7443. The probability of at least one exceedance is about 25.6%. For 95% probability that the whole shift stays within its allocation, each interval must meet a cumulative probability of 0.95 raised to the power 1/8. Rounding the resulting allocation upward to the next tenth gives 455.5 kW.

**Remove the independence assumption**

A conservative alternative allocates a failure probability of 0.05/8 to each interval. The union bound then limits the shift exceedance probability to 5% regardless of dependence, provided each marginal prediction holds. Rounding the corresponding normal allocation upward gives 455.7 kW. Validate the marginal model before using either result for planning.

### Two uncertain measurements share a sensor

A performance test derives useful heat and COP from the same water flowmeter. Dividing heat by COP largely cancels the shared signal. Treating the two quantities as independent can inflate the estimated uncertainty, while omitting a shared calibration bias from a sum can understate it. Draw the dependency graph down to the raw sensors and retain their covariance. Compare a first-order calculation with resampling from the raw measurements. Use a separate electrical meter for validation. Reserve data before fitting and assess both the range and the time structure of residuals.

### Check your reasoning

**Heat is 1,200 kW and COP is 3. Both have 5% relative standard uncertainty and correlation 0.8. Does the independent-error estimate apply to electrical demand?**

- Demand = 1,200 ÷ 3 = 400 kW. For a ratio, subtract twice the relative covariance.
- Relative variance = 0.05² + 0.05² − 2 × 0.8 × 0.05² = 0.001.
- Linearized standard uncertainty = 400 √0.001 = 12.65 kW. Independence would give 28.28 kW.

Positive correlation reduces uncertainty here because the same-direction perturbations partially cancel in a ratio.

**A fitted demand has mean 400 kW and model standard uncertainty 8 kW. Independent observation noise is 15 kW. Does a new reading of 430 kW fall outside the approximate normal 95% prediction interval?**

- Predictive deviation = √(8² + 15²) = 17 kW.
- Half-width = 1.96 × 17 = 33.32 kW. Bounds are 366.68 and 433.32 kW.
- Standardized error = (430 − 400) ÷ 17 = 1.76.

The reading falls inside the prediction interval. Using uncertainty of the fitted mean alone would flag it incorrectly.

**The model covers 78 of 100 independent held-out observations with nominal 95% intervals. Is this consistent with the intended calibration?**

- Observed coverage = 78 ÷ 100 = 78%. The shortfall is 17 percentage points.
- Under independent 95% coverage, expected misses = 100 × 0.05 = 5. Standard deviation = √(100 × 0.05 × 0.95) = 2.18 misses.
- Observed misses = 22. The excess is (22 − 5) ÷ √4.75 = 7.80 standard deviations.

Investigate undercoverage, regime changes and dependence. This diagnostic score is not an exact binomial tail probability.

**Find predictive deviation (kW).**

Error correlation 0.55 – · Useful heat 1200 kW · Heat uncertainty 3 % · Expected COP 3 – · COP uncertainty 5 %

#### 1. Estimated input

Use the predicted heat duty and coefficient of performance at the same operating point.

$$
P=\frac{Q}{C}
$$

$$
P=\frac{1200}{3}
$$

$$
P=400\,\mathrm{kW}
$$

$Q$ · Useful heat · $1200\,\mathrm{kW}$  
$C$ · Expected COP · $3$

#### 2. Relative variance

The denominator has a negative derivative, so positive correlation reduces ratio uncertainty.

$$
V={a}^{2}+{b}^{2}-2\,\rho\,a\,b
$$

$$
V={0.03}^{2}+{0.05}^{2}-2\times 0.55\times 0.03\times 0.05
$$

$$
V=0.00175
$$

$a$ · Heat uncertainty · $3\% = 0.03$  
$b$ · COP uncertainty · $5\% = 0.05$  
$\rho$ · Error correlation · $0.55$

#### 3. Standard uncertainty

Take the square root of relative variance before scaling by the predicted load.

$$
u_P=P\,\sqrt{V}
$$

$$
u_P=400\times \sqrt{0.00175}
$$

$$
u_P\approx 16.7332\,\mathrm{kW}
$$

$P$ · Estimated input · $400\,\mathrm{kW}$  
$V$ · Relative variance · $0.00175$

#### 4. Predictive deviation

Add the independent 12 kW residual uncertainty in quadrature.

$$
s=\sqrt{{u_P}^{2}+{12}^{2}}
$$

$$
s=\sqrt{{16.7332}^{2}+{12}^{2}}
$$

$$
s\approx 20.5913\,\mathrm{kW}
$$

$u_P$ · Standard uncertainty · $16.7332005\,\mathrm{kW}$

Positive covariance offsets some error in a ratio. Independent residual scatter still contributes to the prediction interval.

**Find lower 95% limit (kW).**

Error correlation -0.7 – · Useful heat 1440 kW · Heat uncertainty 5 % · Expected COP 3.2 – · COP uncertainty 6 %

#### 1. Estimated input

Use the predicted heat duty and coefficient of performance at the same operating point.

$$
P=\frac{Q}{C}
$$

$$
P=\frac{1440}{3.2}
$$

$$
P=450\,\mathrm{kW}
$$

$Q$ · Useful heat · $1440\,\mathrm{kW}$  
$C$ · Expected COP · $3.2$

#### 2. Relative variance

The denominator has a negative derivative, so positive correlation reduces ratio uncertainty.

$$
V={a}^{2}+{b}^{2}-2\,\rho\,a\,b
$$

$$
V={0.05}^{2}+{0.06}^{2}-2\times \left(-0.7\right)\times 0.05\times 0.06
$$

$$
V=0.0103
$$

$a$ · Heat uncertainty · $5\% = 0.05$  
$b$ · COP uncertainty · $6\% = 0.06$  
$\rho$ · Error correlation · $-0.7$

#### 3. Standard uncertainty

Take the square root of relative variance before scaling by the predicted load.

$$
u_P=P\,\sqrt{V}
$$

$$
u_P=450\times \sqrt{0.0103}
$$

$$
u_P\approx 45.67\,\mathrm{kW}
$$

$P$ · Estimated input · $450\,\mathrm{kW}$  
$V$ · Relative variance · $0.0103$

#### 4. Predictive deviation

Add the independent 12 kW residual uncertainty in quadrature.

$$
s=\sqrt{{u_P}^{2}+{12}^{2}}
$$

$$
s=\sqrt{{45.67001}^{2}+{12}^{2}}
$$

$$
s\approx 47.2202\,\mathrm{kW}
$$

$u_P$ · Standard uncertainty · $45.670012\,\mathrm{kW}$

#### 5. Lower 95% limit

Subtract 1.96 predictive standard deviations for the lower normal limit.

$$
P_L=P-1.96\,s
$$

$$
P_L=450-1.96\times 47.22023
$$

$$
P_L\approx 357.448\,\mathrm{kW}
$$

$P$ · Estimated input · $450\,\mathrm{kW}$  
$s$ · Predictive deviation · $47.2202287\,\mathrm{kW}$

Scaling the load changes both expected input and propagated uncertainty. Subtract the interval half-width from the revised prediction.

### Study task

Run a seeded simulation of 10,000 correlated measurements. Compare empirical 95% coverage with a linearized interval across three correlation values and two instrument precisions. Report the largest coverage error.

A prediction interval and the measurement most likely to change the choice.

[NIST TN 1297 · Propagation of uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) · [NIST · Weighted least squares](https://www.itl.nist.gov/div898/handbook/pmd/section4/pmd432.htm)

## ESF20 · Capstone · Utility-system selection

Can a plant electrify its process-water loop without a larger feeder?

### Freeze a service specification before choosing equipment

A British Columbia food processor must keep the cold room at its specified conditions while supplying hot water to production. A compressor upgrade competes with the existing chiller for space on the same electrical connection. The energy team proposes using exhaust recovery first, then a heat pump drawing on a separate water circuit. Draw the two thermal sources as distinct streams and mark the electricity meter upstream of both refrigeration and heating. A change in refrigeration demand changes electrical headroom even if neither thermal source changes.

Write one row per operating hour. Record original useful heating demand, cooling duty, direct recovery that actually reaches the water, heating COP, available evaporator heat and import limit. Preserve this row when comparing options. A scheme that sheds refrigeration or lowers water temperature changes the service being delivered. If production can move in time, evaluate that as a separate operating proposal with its own product schedule, storage and acceptance criteria.

![Three independent heat contributions sum to 1,200 kW. The electrical connection leaves only 250 kW for the pump after other loads. The boiler must provide the remaining useful heat.](ESF20_equipment.svg)

Three independent heat contributions sum to 1,200 kW. The electrical connection leaves only 250 kW for the pump after other loads. The boiler must provide the remaining useful heat.

### Follow the first morning peak in the design file

At hour 7 the plant needs 1,200 kW of useful heat and 300 kW of cooling. Direct recovery supplies only 60 kW, leaving 1,140 kW for the heating equipment. The chiller takes 100 kW at its stated cooling COP, bringing existing site demand to 850 kW. The original boiler would consume 1,500 kW of fuel without the retrofit. A boiler serving the same facility after direct recovery would consume 1,425 kW. That intermediate comparison isolates the saving from the recovery exchanger.

The pump at heating COP 3.2 could supply all 1,140 kW by drawing 356.25 kW of electricity and 783.75 kW of source heat. The available source provides up to 800 kW, yet total import would be 1,206.25 kW. The 1,100 kW connection leaves room for only 250 kW of compressor demand. At this power the pump delivers 800 kW, the boiler supplies 340 kW and fuel use is 425 kW. Dividing the 340 kW of missing heat by the 106.25 kW electrical shortfall gives the heating COP of 3.2.

![Grid headroom and residual heat. The chiller and other electrical loads take priority. Allocate the remaining feeder capacity before choosing a backup heat source.](ESF20_detail.svg)

Grid headroom and residual heat. The chiller and other electrical loads take priority. Allocate the remaining feeder capacity before choosing a backup heat source.

**Does the electrical limit bind before the available source heat runs out?**

Study case A separately from the design-week hours. This test uses COP 3 and 300 kW of recovery. Direct recovery is a distinct stream from the 800 kW available to the heat pump evaporator. At COP 3 the full 900 kW residual duty would draw 600 kW of source heat, within the source budget.

#### 1. Reserve the existing loads

A 300 kW cooling demand at COP 3 adds 100 kW to 750 kW of base electricity. The remaining connection is available to the heat pump.

$$
P_{\rm free}=G-P_0-\frac{Q_L}{COP_L}
$$

$$
P_{\rm free}=1100-750-\frac{300}{3}
$$

$$
P_{\rm free}=250\,\mathrm{kW}
$$



#### 2. Apply the grid constraint

Direct recovery reduces the heating duty to 900 kW. The feeder allows only 750 kW of heat, drawing 500 kW from the source.

$$
Q_{HP}=\min(D,COP_H P_{\rm free})
$$

$$
Q_{HP}=\min(900,3(250))
$$

$$
Q_{HP}=750\,\mathrm{kW}
$$



#### 3. Convert the residual to fuel

The hybrid reaches the limit with no reserve. Review every coincident hour and operating margin before selecting a nameplate rating or considering retirement.

$$
F_b=\frac{D-Q_{HP}}{\eta_b}
$$

$$
F_b=\frac{900-750}{0.80}
$$

$$
F_b=187.5\,\mathrm{kW}
$$



### Identify which constraint is worth relaxing

At hour 9 the exhaust exchanger delivers 300 kW. The extra 240 kW reduces the remaining demand to 900 kW. The hybrid pump still runs at the same 250 kW electrical limit. Its output stays at 800 kW and the boiler now supplies 100 kW. All of the extra recovery displaces boiler heat, cutting fuel by 300 kW. If electrical imports had been unrestricted, the same improvement would instead have reduced compressor input by 75 kW.

The overnight condition changes the answer again. With 180 kW of cooling, existing electrical demand is 810 kW. The source provides 460 kW at a heating COP of 2.9. It can support about 702.1 kW of delivered heat against a 740 kW requirement. The compressor draws 242.1 kW, leaving nearly 48 kW of unused import capacity. More feeder capacity alone would deliver no additional pump heat. An electric trim heater could cover this small remaining duty within the existing connection under the assumed 98% efficiency.

![The base refrigeration and other electrical loads are included. The hybrid supplies any heat shortfall with gas.](ESF20_study.svg)

The base refrigeration and other electrical loads are included. The hybrid supplies any heat shortfall with gas.

### Test the equipment sizes hidden by dispatch

The hourly calculation lets the boiler supply any residual and assumes the compressor can accept every requested electrical input. Turn these implicit permissions into explicit proposed ratings. Record the largest delivered heat, shaft or electrical requirement, source extraction and supplemental heat separately. The hour setting the compressor’s peak electricity can differ from the hour setting its largest heat output. A manufacturer should receive the associated source temperature, sink temperature and flow for each design point.

Select the equipment on the design record and record the choices before opening the winter file. On the second run, retain the same capacities. For every hour, cap the modelled pump output by the available nameplate duty at the new conditions. Cap boiler heat by the proposed useful rating and record any remaining shortfall. Increasing capacity during the test can be a valid redesign, but the amended selection needs a fresh validation period. Repeated daily profiles test the stated scenarios and provide little evidence about rare events.

### Write a recommendation that another engineer can challenge

Report the largest violation in kilowatts, the total unserved energy in kilowatt-hours and the longest continuous shortfall. Two isolated one-hour peaks and one continuous two-hour peak can have identical energy deficits. A thermal store may cover the first pattern with a smaller tank if it can recharge between events. Check whether the existing base load ever exceeds the import ceiling by itself. A heating substitution cannot restore service in that hour without some change elsewhere on the electrical system.

Carry forward annual costs and emissions only for designs that deliver the required service or explicitly price the service deficit. Keep fuel and electricity in separate columns through that calculation. For the leading alternatives, identify one observation that would reverse the decision. A flow test on the source circuit may be more valuable than another estimate of feeder cost if the design spends most of its constrained hours with unused electrical headroom. State the condition under which that conclusion changes.

### Translate an import constraint into useful heating capacity

With 850 kW already committed on a 1,100 kW connection, only 250 kW remains. At COP three the pump can deliver 750 kW if its independent source supplies at least 500 kW. After a separate recovery exchanger removes 300 kW from a 1,200 kW load, the remaining 900 kW demand therefore needs 150 kW of backup heat. An 80% boiler consumes 187.5 kW of fuel to supply it.

This is a heat deficit. The electrical shortfall for an unconstrained pump is only 50 kW. Confusing the two leads to a threefold sizing error. Reduce the available source to 400 kW and the pump can now supply only 600 kW while drawing 200 kW. Even with 50 kW of unused import capacity, the same pump cannot cover the remaining heat. Record which constraint binds in each hour.

### Compare the worked cases

The pump can cover the residual heat thermally, but the feeder falls 50 kW short. Limiting compressor power to 250 kW leaves 150 kW of useful heat for the boiler.

Source availability also binds in winter. Check both constraints before choosing the backup rating. Gas fuel includes the efficiency penalty.

**Case A**

Process water duty 1200 kW · Cooling duty 300 kW · Independent recovery 300 kW · Heating COP 3 – · Separate source limit 800 kW · Import limit 1100 kW

#### 1. Other loads plus chiller

Combine the 750 kW nonthermal load with refrigeration at a cooling COP of three.

$$
B=750+\frac{L}{3}
$$

$$
B=750+\frac{300}{3}
$$

$$
B=850\,\mathrm{kW}
$$

$L$ · Cooling duty · $300\,\mathrm{kW}$

#### 2. Residual heat

Credit direct heat recovery once before sizing the heating equipment.

$$
D=Q-R
$$

$$
D=1200-300
$$

$$
D=900\,\mathrm{kW}
$$

$Q$ · Process water duty · $1200\,\mathrm{kW}$  
$R$ · Independent recovery · $300\,\mathrm{kW}$

#### 3. Available pump heat

Compare residual demand with the heating capacity allowed by the source.

$$
H=\min\left(D,\,\frac{S\,C}{C-1}\right)
$$

$$
H=\min\left(900,\,\frac{800\times 3}{3-1}\right)
$$

$$
H=900\,\mathrm{kW}
$$

$D$ · Residual heat · $900\,\mathrm{kW}$  
$S$ · Separate source limit · $800\,\mathrm{kW}$  
$C$ · Heating COP · $3$

#### 4. Source extraction

Subtract compressor work from heat output to find the source withdrawal.

$$
Q_s=H\,\left(1-\frac{1}{C}\right)
$$

$$
Q_s=900\times \left(1-\frac{1}{3}\right)
$$

$$
Q_s=600\,\mathrm{kW}
$$

$H$ · Available pump heat · $900\,\mathrm{kW}$  
$C$ · Heating COP · $3$

#### 5. HP plus resistance import

Add compressor demand and resistance backup at 98% efficiency to the base demand.

$$
P_f=B+\frac{H}{C}+\frac{D-H}{0.98}
$$

$$
P_f=850+\frac{900}{3}+\frac{900-900}{0.98}
$$

$$
P_f=1150\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $850\,\mathrm{kW}$  
$H$ · Available pump heat · $900\,\mathrm{kW}$  
$C$ · Heating COP · $3$  
$D$ · Residual heat · $900\,\mathrm{kW}$

#### 6. Resistance-only import

Calculate the grid requirement if all residual heat came from resistance heating.

$$
P_e=B+\frac{D}{0.98}
$$

$$
P_e=850+\frac{900}{0.98}
$$

$$
P_e\approx 1768.37\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $850\,\mathrm{kW}$  
$D$ · Residual heat · $900\,\mathrm{kW}$

#### 7. HP plus resistance overload

Only positive exceedance creates a capacity deficit.

$$
\Delta{P}=\max\left(0,\,P_f-G\right)
$$

$$
\Delta{P}=\max\left(0,\,1150-1100\right)
$$

$$
\Delta{P}=50\,\mathrm{kW}
$$

$P_f$ · HP plus resistance import · $1150\,\mathrm{kW}$  
$G$ · Import limit · $1100\,\mathrm{kW}$

#### 8. Heat under feeder cap

Convert remaining grid headroom into heating capacity and impose the thermal limit.

$$
H_h=\min\left(H,\,\max\left(0,\,G-B\right)\,C\right)
$$

$$
H_h=\min\left(900,\,\max\left(0,\,1100-850\right)\times 3\right)
$$

$$
H_h=750\,\mathrm{kW}
$$

$H$ · Available pump heat · $900\,\mathrm{kW}$  
$G$ · Import limit · $1100\,\mathrm{kW}$  
$B$ · Other loads plus chiller · $850\,\mathrm{kW}$  
$C$ · Heating COP · $3$

#### 9. Hybrid boiler fuel

Supply the residual service from an 80% efficient boiler.

$$
F_h=\frac{D-H_h}{0.8}
$$

$$
F_h=\frac{900-750}{0.8}
$$

$$
F_h=187.5\,\mathrm{kW}
$$

$D$ · Residual heat · $900\,\mathrm{kW}$  
$H_h$ · Heat under feeder cap · $750\,\mathrm{kW}$

#### 10. Original boiler fuel

For the baseline gas plant use the original load before heat recovery.

$$
F_g=\frac{Q}{0.8}
$$

$$
F_g=\frac{1200}{0.8}
$$

$$
F_g=1500\,\mathrm{kW}
$$

$Q$ · Process water duty · $1200\,\mathrm{kW}$

#### 11. Hybrid import

Check the hybrid electrical demand independently against the connection limit.

$$
P_h=B+\frac{H_h}{C}
$$

$$
P_h=850+\frac{750}{3}
$$

$$
P_h=1100\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $850\,\mathrm{kW}$  
$H_h$ · Heat under feeder cap · $750\,\mathrm{kW}$  
$C$ · Heating COP · $3$

#### 12. Unavoidable overload

An overload that persists with the heat pump off cannot be resolved by switching heat sources.

$$
P_o=\max\left(0,\,B-G\right)
$$

$$
P_o=\max\left(0,\,850-1100\right)
$$

$$
P_o=0\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $850\,\mathrm{kW}$  
$G$ · Import limit · $1100\,\mathrm{kW}$

**Case B**

Process water duty 1550 kW · Cooling duty 210 kW · Independent recovery 180 kW · Heating COP 2.4 – · Separate source limit 550 kW · Import limit 1150 kW

#### 1. Other loads plus chiller

Combine the 750 kW nonthermal load with refrigeration at a cooling COP of three.

$$
B=750+\frac{L}{3}
$$

$$
B=750+\frac{210}{3}
$$

$$
B=820\,\mathrm{kW}
$$

$L$ · Cooling duty · $210\,\mathrm{kW}$

#### 2. Residual heat

Credit direct heat recovery once before sizing the heating equipment.

$$
D=Q-R
$$

$$
D=1550-180
$$

$$
D=1370\,\mathrm{kW}
$$

$Q$ · Process water duty · $1550\,\mathrm{kW}$  
$R$ · Independent recovery · $180\,\mathrm{kW}$

#### 3. Available pump heat

Compare residual demand with the heating capacity allowed by the source.

$$
H=\min\left(D,\,\frac{S\,C}{C-1}\right)
$$

$$
H=\min\left(1370,\,\frac{550\times 2.4}{2.4-1}\right)
$$

$$
H\approx 942.857\,\mathrm{kW}
$$

$D$ · Residual heat · $1370\,\mathrm{kW}$  
$S$ · Separate source limit · $550\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 4. Source extraction

Subtract compressor work from heat output to find the source withdrawal.

$$
Q_s=H\,\left(1-\frac{1}{C}\right)
$$

$$
Q_s=942.8571\times \left(1-\frac{1}{2.4}\right)
$$

$$
Q_s=550\,\mathrm{kW}
$$

$H$ · Available pump heat · $942.857143\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 5. HP plus resistance import

Add compressor demand and resistance backup at 98% efficiency to the base demand.

$$
P_f=B+\frac{H}{C}+\frac{D-H}{0.98}
$$

$$
P_f=820+\frac{942.8571}{2.4}+\frac{1370-942.8571}{0.98}
$$

$$
P_f\approx 1648.72\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $820\,\mathrm{kW}$  
$H$ · Available pump heat · $942.857143\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$  
$D$ · Residual heat · $1370\,\mathrm{kW}$

#### 6. Resistance-only import

Calculate the grid requirement if all residual heat came from resistance heating.

$$
P_e=B+\frac{D}{0.98}
$$

$$
P_e=820+\frac{1370}{0.98}
$$

$$
P_e\approx 2217.96\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $820\,\mathrm{kW}$  
$D$ · Residual heat · $1370\,\mathrm{kW}$

#### 7. HP plus resistance overload

Only positive exceedance creates a capacity deficit.

$$
\Delta{P}=\max\left(0,\,P_f-G\right)
$$

$$
\Delta{P}=\max\left(0,\,1648.717-1150\right)
$$

$$
\Delta{P}\approx 498.717\,\mathrm{kW}
$$

$P_f$ · HP plus resistance import · $1648.7172\,\mathrm{kW}$  
$G$ · Import limit · $1150\,\mathrm{kW}$

#### 8. Heat under feeder cap

Convert remaining grid headroom into heating capacity and impose the thermal limit.

$$
H_h=\min\left(H,\,\max\left(0,\,G-B\right)\,C\right)
$$

$$
H_h=\min\left(942.8571,\,\max\left(0,\,1150-820\right)\times 2.4\right)
$$

$$
H_h=792\,\mathrm{kW}
$$

$H$ · Available pump heat · $942.857143\,\mathrm{kW}$  
$G$ · Import limit · $1150\,\mathrm{kW}$  
$B$ · Other loads plus chiller · $820\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 9. Hybrid boiler fuel

Supply the residual service from an 80% efficient boiler.

$$
F_h=\frac{D-H_h}{0.8}
$$

$$
F_h=\frac{1370-792}{0.8}
$$

$$
F_h=722.5\,\mathrm{kW}
$$

$D$ · Residual heat · $1370\,\mathrm{kW}$  
$H_h$ · Heat under feeder cap · $792\,\mathrm{kW}$

#### 10. Original boiler fuel

For the baseline gas plant use the original load before heat recovery.

$$
F_g=\frac{Q}{0.8}
$$

$$
F_g=\frac{1550}{0.8}
$$

$$
F_g=1937.5\,\mathrm{kW}
$$

$Q$ · Process water duty · $1550\,\mathrm{kW}$

#### 11. Hybrid import

Check the hybrid electrical demand independently against the connection limit.

$$
P_h=B+\frac{H_h}{C}
$$

$$
P_h=820+\frac{792}{2.4}
$$

$$
P_h=1150\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $820\,\mathrm{kW}$  
$H_h$ · Heat under feeder cap · $792\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 12. Unavoidable overload

An overload that persists with the heat pump off cannot be resolved by switching heat sources.

$$
P_o=\max\left(0,\,B-G\right)
$$

$$
P_o=\max\left(0,\,820-1150\right)
$$

$$
P_o=0\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $820\,\mathrm{kW}$  
$G$ · Import limit · $1150\,\mathrm{kW}$

### Where can the boiler stay off?

Direct recovery reduces the duty before the pump starts. A larger feeder limit releases electrical capacity. Both paths reduce fuel until another constraint binds. The map holds the source ceiling and cooling load fixed. The minimum feeder setting must also accommodate the base load.

![Circle = case A. Diamond = trial. Other inputs stay at case A.](ESF20_map.svg)

Circle = case A. Diamond = trial. Other inputs stay at case A.

Independent recovery (kW) · 300 → 0

Import limit (kW) · 1100 → 1100

Hybrid boiler fuel (kW) · 187.5 → 562.5

[Map data](ESF20_map.csv)

### Predict the outcome

Does a hybrid always satisfy the import limit?

At 600 kW of cooling and a 900 kW limit the existing 950 kW load already violates the cap. No choice of heating technology alone can close that gap.

### Core equations

A hypothetical BC food plant needs refrigeration and hot water during the same production window. Its other electricity demand is 750 kW. A chiller with COP 3 serves the specified cooling duty. Capture heat from a separate exhaust stream first. Then allocate residual process heat between a heat pump and backup. The source ceiling is independent of that exhaust recovery.

$$D=Q-R,\quad B=750+L/3,\quad H=\min[D,S/(1-1/C),C\max(0,G-B)]$$

- $D,Q,R$ — Residual load, original heat and recovery (kW)
- $B$ — Base electrical load including cooling (kW)
- $L$ — Cooling load (kW)
- $H$ — Hybrid pump heat (kW)
- $S$ — Available source heat (kW)
- $C$ — Heating COP (–)
- $G$ — Site import ceiling (kW)

Compare the original 80% gas boiler, a 98% resistance heater after recovery, a pump with resistance backup and a grid-limited pump with gas backup. The pump is limited by process demand and source extraction. In the hybrid case it is also limited by the positive difference between the import ceiling and the existing electrical load. A negative difference cannot be repaired by shutting down the heating compressor.

Hold the process rate, water temperature and cooling demand equal. Test a winter case after choosing the equipment on design data. Report peak power separately from energy. A short exceedance may justify thermal storage, while a full-season shortfall may favour a feeder upgrade. This screen assumes adequate backup and heat-pump nameplate capacity. The downloadable design assignment asks you to remove those assumptions and defend your decision.

### Derivation

**Express each physical limit in terms of delivered heat**

Let D be heat still required after recovery and H the useful pump output. The pump consumes H/C of electrical power and extracts H(1 − 1/C) from its source. For C above unity the source inequality is equivalent to H ≤ SC/(C − 1). The demand bound is H ≤ D. These two limits describe the maximum thermal contribution before checking electrical import.

**Separate a feasible dispatch from an impossible base condition**

The electrical balance requires B + H/C ≤ G. If B ≤ G, this gives H ≤ C(G − B). If B exceeds G, no nonnegative pump heat can satisfy the inequality. Using the positive part of G − B produces a zero compressor setpoint in that case. Retain the separate overload B − G to prevent a false feasibility claim.

**Calculate the marginal value of capacity**

When the grid alone binds, an additional kilowatt of connection permits C more kilowatts of pump heat and saves C/0.8 kilowatts of boiler fuel. The source must also supply C − 1 additional kilowatts. At design hour 7 with C = 3.2, the first extra kilowatt permits a fuel reduction of 4 kW. Stop applying that slope when another constraint becomes active.

Subtract recovery once. Convert cooling to electricity using cooling COP and add other simultaneous demand. The positive remainder under the feeder ceiling can run the compressor.

Convert source capacity into maximum pump duty using the source fraction 1 − 1/C. Compare with both residual demand and the grid-based heat ceiling. Take the smallest feasible duty.

Divide uncovered heat by 0.8 to get gas fuel. Check B + H/C against G separately. For the fully electric comparison remove the grid cap on the pump and serve its remaining heat with resistance at 98%. Report any overload explicitly.

### Can the annual winner fail on a single winter afternoon?

A plant needs 1,200 kW of hot water and normally draws 850 kW for other services. Import is capped at 1,100 kW, leaving 250 kW for a heat pump. At COP 3 this allows at most 750 kW of heat, provided the source can supply 500 kW. Now suppose winter source availability drops to 380 kW at the same COP. The source constraint limits heating to 380 ÷ (1 − 1/3) = 570 kW. Electrical input falls to 190 kW and the remaining 630 kW of heat must be supplied elsewhere. A boiler at 80% efficiency would require 787.5 kW of fuel on the specified basis. A design based solely on the electrical limit would undersize backup by 180 kW of useful heat. Test source availability and grid headroom together for every critical period before ranking feasible options by annual cost.

**Convert the peak into a thermal inventory**

Consider only the two morning hours at 340 kW of missing useful heat. A hot-water tank must deliver 680 kWh to replace the boiler over this event. Assume 90% of stored sensible heat reaches the user and a usable 25 K temperature swing. Required input is 755.6 kWh. At 4.18 kJ/(kg K) and 1,000 kg/m³, active volume is 755.6 × 3,600/(4.18 × 25 × 1,000) ≈ 26.0 m³. Allow separately for unusable volume and temperature stratification in a detailed design.

**Find a charging window**

Suppose a separate four-hour window offers a heating COP of 3 and sufficient additional compressor capacity. Charging needs 188.9 kW of heat, 63.0 kW electrical headroom and 125.9 kW of spare source capacity throughout the window. The tank must also deliver at least 340 kW at the temperature required by the wash loop.

**Test the proposed window against the record**

The design night already uses all 460 kW of available source heat. Even the unused electrical capacity of about 48 kW falls below the charging requirement. This tank alone cannot displace the morning boiler on that schedule. Identify another charging source or schedule and repeat the inventory balance through the evening peak.

### The winter peak decides the shortlist

A food processor needs hot water even when its refrigeration compressors are idle. A summer heat-recovery study paired peak cooling with winter hot-water demand. Rebuild the alternatives using synchronized intervals, distinguishing separately available waste heat from heat already recovered. Include cooling auxiliaries and all concurrent electrical loads at the same import meter. Verify the minimum supply temperature, product rate and service duration before comparing emissions or cost. Record any heat or electrical constraint that forces the backup unit to run. A proposal with the best annual average can still fail a single critical shift.

### Check your reasoning

**A plant has 850 kW of other load and a 1,100 kW import cap. Independent recovery reduces a 1,200 kW heat demand by 300 kW. With COP 3 and sufficient source heat, can the pump cover the balance within the cap?**

- Residual duty = 1,200 − 300 = 900 kW. Free electrical capacity = 1,100 − 850 = 250 kW.
- Required input = 900 ÷ 3 = 300 kW. Excess import = 50 kW.
- At the cap, the pump supplies 250 × 3 = 750 kW. A boiler at 80% efficiency needs (900 − 750) ÷ 0.80 = 187.5 kW fuel.

The all-pump design exceeds the import limit. The hybrid closes both balances if the boiler and pump can deliver the required temperatures.

**A COP 3 unit serves 900 kW of residual heat. In winter only 400 kW of source heat is available. Other plant load is 850 kW. Can ideal resistance backup keep total import below 1,100 kW?**

- Maximum heat-pump output = 400 ÷ (1 − 1/3) = 600 kW.
- Pump electricity = 600 ÷ 3 = 200 kW. Resistance backup adds 900 − 600 = 300 kW.
- Total import = 850 + 200 + 300 = 1350 kW. Overload = 250 kW.

Resistance restores thermal service but violates the electrical constraint. Evaluate a non-electric backup or reduce simultaneous load.

**A two-hour peak needs 1,200 kW of heat at COP 3. Other demand is 850 kW and the import cap is 1,100 kW. Recovery supplies 300 kW of heat for two hours later in the day. How much peak electricity must still be covered?**

- The later recovery provides 300 × 2 = 600 kWh of heat. Without storage it contributes zero during the peak.
- Peak import = 850 + 1,200 ÷ 3 = 1250 kW. The gap is 150 kW.
- Peak electrical shortfall = 150 × 2 = 300 kWh. Coincident recovery would reduce this to 100 kWh.

Equal daily savings can imply very different infrastructure needs. Pass the chronological demand profile to the storage analysis.

**Find hp plus resistance import (kW).**

Process water duty 1575 kW · Cooling duty 300 kW · Independent recovery 300 kW · Heating COP 3 – · Separate source limit 800 kW · Import limit 1100 kW

#### 1. Other loads plus chiller

Combine the 750 kW nonthermal load with refrigeration at a cooling COP of three.

$$
B=750+\frac{L}{3}
$$

$$
B=750+\frac{300}{3}
$$

$$
B=850\,\mathrm{kW}
$$

$L$ · Cooling duty · $300\,\mathrm{kW}$

#### 2. Residual heat

Credit direct heat recovery once before sizing the heating equipment.

$$
D=Q-R
$$

$$
D=1575-300
$$

$$
D=1275\,\mathrm{kW}
$$

$Q$ · Process water duty · $1575\,\mathrm{kW}$  
$R$ · Independent recovery · $300\,\mathrm{kW}$

#### 3. Available pump heat

Compare residual demand with the heating capacity allowed by the source.

$$
H=\min\left(D,\,\frac{S\,C}{C-1}\right)
$$

$$
H=\min\left(1275,\,\frac{800\times 3}{3-1}\right)
$$

$$
H=1200\,\mathrm{kW}
$$

$D$ · Residual heat · $1275\,\mathrm{kW}$  
$S$ · Separate source limit · $800\,\mathrm{kW}$  
$C$ · Heating COP · $3$

#### 4. Source extraction

Subtract compressor work from heat output to find the source withdrawal.

$$
Q_s=H\,\left(1-\frac{1}{C}\right)
$$

$$
Q_s=1200\times \left(1-\frac{1}{3}\right)
$$

$$
Q_s=800\,\mathrm{kW}
$$

$H$ · Available pump heat · $1200\,\mathrm{kW}$  
$C$ · Heating COP · $3$

#### 5. HP plus resistance import

Add compressor demand and resistance backup at 98% efficiency to the base demand.

$$
P_f=B+\frac{H}{C}+\frac{D-H}{0.98}
$$

$$
P_f=850+\frac{1200}{3}+\frac{1275-1200}{0.98}
$$

$$
P_f\approx 1326.53\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $850\,\mathrm{kW}$  
$H$ · Available pump heat · $1200\,\mathrm{kW}$  
$C$ · Heating COP · $3$  
$D$ · Residual heat · $1275\,\mathrm{kW}$

Once the heat pump saturates, extra heating requires resistance power. The import rises much faster per unit of heat beyond that point.

**Find hybrid boiler fuel (kW).**

Process water duty 1550 kW · Cooling duty 500 kW · Independent recovery 180 kW · Heating COP 2.4 – · Separate source limit 550 kW · Import limit 1150 kW

#### 1. Other loads plus chiller

Combine the 750 kW nonthermal load with refrigeration at a cooling COP of three.

$$
B=750+\frac{L}{3}
$$

$$
B=750+\frac{500}{3}
$$

$$
B\approx 916.667\,\mathrm{kW}
$$

$L$ · Cooling duty · $500\,\mathrm{kW}$

#### 2. Residual heat

Credit direct heat recovery once before sizing the heating equipment.

$$
D=Q-R
$$

$$
D=1550-180
$$

$$
D=1370\,\mathrm{kW}
$$

$Q$ · Process water duty · $1550\,\mathrm{kW}$  
$R$ · Independent recovery · $180\,\mathrm{kW}$

#### 3. Available pump heat

Compare residual demand with the heating capacity allowed by the source.

$$
H=\min\left(D,\,\frac{S\,C}{C-1}\right)
$$

$$
H=\min\left(1370,\,\frac{550\times 2.4}{2.4-1}\right)
$$

$$
H\approx 942.857\,\mathrm{kW}
$$

$D$ · Residual heat · $1370\,\mathrm{kW}$  
$S$ · Separate source limit · $550\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 4. Source extraction

Subtract compressor work from heat output to find the source withdrawal.

$$
Q_s=H\,\left(1-\frac{1}{C}\right)
$$

$$
Q_s=942.8571\times \left(1-\frac{1}{2.4}\right)
$$

$$
Q_s=550\,\mathrm{kW}
$$

$H$ · Available pump heat · $942.857143\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 5. HP plus resistance import

Add compressor demand and resistance backup at 98% efficiency to the base demand.

$$
P_f=B+\frac{H}{C}+\frac{D-H}{0.98}
$$

$$
P_f=916.6667+\frac{942.8571}{2.4}+\frac{1370-942.8571}{0.98}
$$

$$
P_f\approx 1745.38\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $916.666667\,\mathrm{kW}$  
$H$ · Available pump heat · $942.857143\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$  
$D$ · Residual heat · $1370\,\mathrm{kW}$

#### 6. Resistance-only import

Calculate the grid requirement if all residual heat came from resistance heating.

$$
P_e=B+\frac{D}{0.98}
$$

$$
P_e=916.6667+\frac{1370}{0.98}
$$

$$
P_e\approx 2314.63\,\mathrm{kW}
$$

$B$ · Other loads plus chiller · $916.666667\,\mathrm{kW}$  
$D$ · Residual heat · $1370\,\mathrm{kW}$

#### 7. HP plus resistance overload

Only positive exceedance creates a capacity deficit.

$$
\Delta{P}=\max\left(0,\,P_f-G\right)
$$

$$
\Delta{P}=\max\left(0,\,1745.384-1150\right)
$$

$$
\Delta{P}\approx 595.384\,\mathrm{kW}
$$

$P_f$ · HP plus resistance import · $1745.38387\,\mathrm{kW}$  
$G$ · Import limit · $1150\,\mathrm{kW}$

#### 8. Heat under feeder cap

Convert remaining grid headroom into heating capacity and impose the thermal limit.

$$
H_h=\min\left(H,\,\max\left(0,\,G-B\right)\,C\right)
$$

$$
H_h=\min\left(942.8571,\,\max\left(0,\,1150-916.6667\right)\times 2.4\right)
$$

$$
H_h=560\,\mathrm{kW}
$$

$H$ · Available pump heat · $942.857143\,\mathrm{kW}$  
$G$ · Import limit · $1150\,\mathrm{kW}$  
$B$ · Other loads plus chiller · $916.666667\,\mathrm{kW}$  
$C$ · Heating COP · $2.4$

#### 9. Hybrid boiler fuel

Supply the residual service from an 80% efficient boiler.

$$
F_h=\frac{D-H_h}{0.8}
$$

$$
F_h=\frac{1370-560}{0.8}
$$

$$
F_h=1012.5\,\mathrm{kW}
$$

$D$ · Residual heat · $1370\,\mathrm{kW}$  
$H_h$ · Heat under feeder cap · $560\,\mathrm{kW}$

A larger cooling duty draws more chiller electricity at COP 3. That leaves less power for heating under the same feeder cap. Both the independent source and direct heat recovery remain fixed.

### Study task

Freeze the design-week capacities. Use the winter week to test whether a two-hour thermal store could reduce backup fuel. Report its starting and ending inventory, losses and all unserved intervals.

A process flow diagram, stream and exergy tables, model files and a decision memo.

[US DOE · Industrial heat pumps for steam and fuel savings](https://www.energy.gov/sites/prod/files/2014/05/f15/heatpump.pdf) · [US EPA · Combined heat and power](https://www.epa.gov/chp/what-chp) · [National Laboratory of the Rockies · Levelized cost method](https://www.nlr.gov/analysis/tech-lcoe-documentation)
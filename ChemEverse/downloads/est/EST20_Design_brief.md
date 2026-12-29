# EST20 • Can the existing grid connection support a food plant?

You are the owner's engineer for a synthetic BC plant. Preserve production heat, cooling, and other electric loads throughout each normal week. Resolve an independent four-hour critical-load duty even if the least-cost normal design fails it. A defensible rejection of every bid is a valid result. None of the parameters represents a vendor guarantee.

## 1. Reconcile design demand

Each CSV has 168 ordered one-hour records, starting at hour 0. Use EST20_design.csv first. Keep EST20_winter.csv closed until the design is frozen. The ESF20 fields load, recover and source denote useful heating demand, directly recovered heat, and the independent low-grade heat source in thermal kW. Cool is refrigeration duty in thermal kW. COP is dimensionless. Limit is the existing 1,100 kW purchase limit. The proposed option overrides this last column. EST20_postretrofit.csv supplies the reconstructed design demand, with an optional load-shift test.

Subtract direct recovery once. Cap heat-pump heat at the lesser of residual duty and source × COP/(COP − 1). Supply the remainder with resistance heat at 98%. Add 750 kW of other demand, refrigeration duty divided by 3 and the two heating inputs. Rebuild one interval of each type by hand. Explain why the weekly net load alone cannot size the store.

## 2. Compare bids and build a dispatch ledger

Run `python EST20_dispatch.py design` from the extracted folder. The model uses only standard Python. Save a copy of the trace and summary CSVs before rerunning. Existing, battery, hot tank, hybrid, reinforcement and a small upgrade with a battery use the equipment and illustrative costs in OPTIONS. Nameplate battery capacity includes a 10% floor and a 90% ceiling. Both inventories start at 50%. Both conversion efficiencies are 95%. The thermal store is specified in usable kWh of heat, loses 0.1% per hour before dispatch and is assumed hot enough for the user. The assumed heat exchanger rating applies both ways. No credit is taken for energy below the service temperature.

Thermal discharge replaces resistance heating first. On a surplus the battery recharges before the tank. The heat pump may only recharge the tank with remaining source heat and import headroom. The rule is transparent and intentionally greedy. Demonstrate a case where a different priority or an earlier reserve commitment changes a decision. Record the first failure, maximum shortfall, missing AC energy and each closing inventory separately. Missing AC is the hypothetical extra electricity needed to fulfil all service. A positive value means the assumed operation is infeasible. Do not claim its thermal duty was delivered. An end inventory below its start borrows energy. An end inventory above the start requires a recheck with curtailed charging for an exactly repeatable schedule.

## 3. Freeze before testing

Record ratings, connection side, reserve floor, assumed efficiencies, thermal quality and control logic. Make a prediction for the first violation. Run `python EST20_dispatch.py winter` without retuning. The outage tests start at hour 18 and end just before hour 22. Production pauses during isolation. A 180 kW critical AC load remains, without solar or grid support. Assume island-capable equipment solely for this energy screen. Report the island deficit separately from the remaining week. Check converter headroom, local apparent power, the critical bus and the common auxiliary. Identify the additional protection, thermal and dynamic studies needed before design approval.

Stress the model with 20% less battery capacity, a 10 kW additional plant auxiliary during production and 15% less recoverable source heat, individually and together. Test moving 20 kW from hours 9–17 inclusive to hours 0–5 inclusive at 30 kW per hour each day. Preserve daily kWh. Verify that the load can move without losing service. Keep the frozen result separate from any redesign.

## 4. Defend the investment

Use a 15-year life, 6% real annual discount rate, 85 CAD/MWh for imports, annual fixed operating expense of 2% of initial project capital, and one replacement at the end of year eight. The cost fields are thousands of constant CAD. For a teaching year use 39 design weeks and 13 winter weeks with no outages. Discount annual end-of-year costs. Compare feasible designs at equal service. Report the incremental capital that a reliable alternative could justify before the ranking reverses. Test electricity price ±25% and 4–9% discount rates. Treat forced outages separately. Provide a budget for any added backup and identify the evidence needed to validate it.

Submit an electrical single-line and thermal network, equipment and cost schedule, reproducible ledger with balance residuals, exception log, sensitivity table and a two-page recommendation. Include one rejected alternative and one measurement that could change your decision.

| Criterion | Points | Evidence |
|---|---:|---|
| Physical validity | 30 | Common service, inventory and loss balances, thermal and branch limits |
| Reproducibility | 25 | Versioned inputs, runnable model, hand check, unit conventions and ledger |
| Independent validation | 25 | Frozen design, winter and outage tests, sensitivity and unrepaired exceptions |
| Decision | 20 | Feasibility before cost, alternatives, investment case, uncertainties and next test |


## 5. Resolve the rejected bids

Keep the six original offers and their exceptions on the record. If none qualifies, evaluate these separate classroom redesigns in BACKUPS. Both use a 1,700 kVA incoming branch at 0.95 power factor. Include all normal auxiliaries in the base load. Assume the heating demand requires 70 °C supply and 45 °C return. For the original tanks assume an 85 °C hot layer, 55 °C cold layer and at least 5 K required terminal approach in counterflow. Check both differences. The tank model assumes displacement with no loss of temperature grade until the usable layer is exhausted. Reject that model if mixing invalidates this premise. Check for spare heat-pump source before assuming daily refills.

| Redesign | Grid kW | Connection + emergency capital, kCAD | Year 8 replacement, kCAD |
|---|---:|---:|---:|
| Full reinforcement and standby generation | 1,550 | 1,100 + 350 | 40 |
| Compact reinforcement and UPS | 1,450 | 880 + 475 | 205 |

Each emergency system can independently deliver 220 kW net and 820 kWh usable AC per event. Assume a separate 250 kVA island bus at 0.90 power factor, protected controls, immediate transfer and independent auxiliaries. The generator includes a transfer bridge. The UPS starts fully charged. Budget includes conversion and auxiliary losses. Refuelling or recharge occurs outside this single-event test. No emergency system support is allowed for normal peaks. Exclude event costs from normal-year economics. These synthetic assumptions require verification of protection, transfer, inrush, stored energy and restoration before engineering use.

Run qualify on design data before opening winter. Freeze both alternatives and the control rule. Then call validate_redesign(save_trace=True). The original missing_AC_kW column records demand before backup. Use remaining_gap_kW after backup. Report which alternative wins and why. Positive headroom means the second option could accept additional capital at its existing replacement cost. Explain why a common import price can affect both totals without moving the crossover.

# Instructor benchmark for self-checking

All amounts are in Canadian dollars (CAD) unless stated otherwise. \$k = \$1,000 · \$M = \$1 million · \$B = \$1 billion. US\$ denotes US dollars and US\$k denotes thousands of US dollars.

Read after recording your own vote. All data are synthetic and all cash flows use constant Canadian dollars at the committee date.

The 1,000 kg feed produces 750 kg powder and 675 kg accepted mass. Eight lots pass. Dividing accepted mass by 10 lots or multiplying the powder mass by 0.8 would mix two different sample weightings. Apply a common reading correction of −0.2 S/m and only 504 kg clear both limits. Apply +0.2 S/m and 709 kg pass. These bounds test common bias. They give no probability for random future lot failures.

Multiply US\$2,000,000 by 1.2 and 1.25 CAD/USD to obtain \$3,000,000 in equipment cost. Installation doubles that to \$6 million. Site services bring field cost to \$7 million. Add \$700,000 in contingency and \$300,000 in owner costs for \$8 million. The contractor’s offer includes material, separation losses and disposal. Adding the sponsor’s feed cost to that fee would double count it.

## From screening to dated cash

| Case | Pre-tax screen NPV, \$k | Dated NPV, \$k | Maximum year-end project deficit including year 0, \$k | Dated floor, \$/kg |
| --- | ---: | ---: | ---: | ---: |
| Owned | −5,050.61 | −7,394.244 | 9,244.986 | 70.2060 |
| Toll | 4,608.43 | 2,413.249 | 411.370 | 45.6151 |
| Owned after notice | −9,007.63 | −11,030.338 | 13,044.986 | 92.0232 |
| Toll after notice | 268.75 | −586.634 | 1,172.116 | 54.1894 |

For the initial toll case, year one ships 45 tonnes but pays for 60. Revenue is 2,340 \$k and processing costs 2,520. Support costs 150. Tax is zero. Receivables less supplier credit are (45 × 2,340 − 30 × 2,520) / 365 = 81.370 \$k. Year-one cash is −411.370 \$k. For the delayed offer, keep paying support. The first two years consume 300 \$k. Year three bears the minimum at the new fee. Delaying sales does not extend the contract.

The owned case receives 40% debt at inception. Initial equity is 4,800 \$k and the year-end equity column deducts service. Project NPV uses full initial cost and excludes loan proceeds and service. Worst signed coverage compares available cash to service during years 1–5 only. A price covering the return target still leaves the first payment exposed.

A defensible initial vote is to negotiate a conditional toll agreement, subject to qualification, a 411.37 \$k funding plan and proof that the contractor’s plant is protected for this powder. The register holds no hazard study, test or permit, so no vote can release construction money yet. The delayed offer needs at least \$54.19/kg at the gate or a fee concession before it clears the dated hurdle. Defer commitments. The 820 \$k trial result assumes build or stop after a signal. To carry it into this comparison, rebuild both signal branches using conditional route values and current delay. Do not count the same delay twice. If no credible experiment changes the vote, preserve the option to stop.

## Model conventions

Run comparison.py to regenerate annual_comparison.csv. It uses the same physical ceiling on both routes. Delay is in whole calendar years. The 50%, 80%, 100% ramp starts on release, within a fixed ten-year horizon. Owned fixed cost is 1,800 \$k/y and variable cost is \$18/kg feed. Annual straight-line depreciation is one tenth of plant investment, starting in year 1 even under delayed selling. Tax is 25% of positive operating profit with no loss credits or interest deduction. Sustaining 100 \$k/y and final closure 200 \$k are after-tax outlays. Net trade balances use 45 receivable days, 20 inventory days for the owned line only and 30 supplier days. Release all balances at closure. No inventory, owned assets or project loan applies to tolling. Year-end cash flows discount at 10%. The screen and dated model have different scopes.

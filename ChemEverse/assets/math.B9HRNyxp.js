`A supplier wants to measure the discharge run on the PFD. Which document should be requested?|Dimensioned piping layout|Process stream table|Instrument index|The PFD preserves connection order. Rerouting an arrow can change its length on paper without moving a nozzle. Use dimensioned geometry and include vertical runs in the take-off.
A project estimate prices 1,070 m³ of new water every day. How much is counted twice?|70 m³/d|40 m³/d|30 m³/d|Trace each return separately. Media returns 10, UF returns 30 and the press returns 30. Deduct the full 70 before multiplying by the incoming water tariff.
The press is missing from the overall balance. Which outlet must be restored?|10 m³/d wet cake equivalent|40 m³/d underflow|30 m³/d filtrate|Underflow is internal. The press sends 30 back to the inlet and exports 10. Restoring 40 would incorrectly discard the recycle as well.
The line to sheet 02 appears twice in a take-off. Which key reconciles the entries?|100-RW-105-A1|V-101 only|FIC-105 only|Match the complete line ID and endpoints V-101 and MX-201 on the continuation. Keep both drawing references and one physical line record.
A buyer enters 53.5 m³/h as P-101 process flow. Which daily value should the balance use?|1,070 m³/d|1,284 m³/d|1,000 m³/d|Dividing the selected rating by 1.2 removes the provision for capacity margin. Multiplication by 24 returns 1,070. Inlet feed alone excludes the three return streams.
A reviewer treats the product tank envelope as entirely usable. Which basis should be used first?|247.5 m³ working storage|All external dimensions multiplied|Eight hours of raw feed|Multiply 742.5 m³/d by 8/24. Reserve the distinction between working level, internal geometric volume and external envelope. The layout is an allowance only.
E-301 removes 250.8 kW. Cooling water flows at 6 kg/s. What rise closes the example?|10 K|15 K|6 K|Divide duty by 6 × 4.18. A 15 K rise would absorb 376.2 kW and create a 125.4 kW mismatch. This comparison assumes no heat loss.
The bore is revised from 102 to 96 mm at unchanged flow. What happens to velocity?|Increases by about 13%|Increases by 6%|Falls by 11%|For identical flow the velocity ratio is (102/96)² = 1.129. The nominal size may remain unchanged. Update the hydraulic model against the actual bore.
Velocity doubles at fixed local K. What happens to the local pressure loss?|Multiplies by four|Doubles|Stays constant|The same loss coefficient multiplies velocity squared. At K = 4 the example changes from 4.5 to 18 kPa. The coefficient is assumed independent of the flow change.
Effective Kv falls from 40 to 25 at fixed water flow. What is the loss ratio?|2.56|1.60|0.625|Compute (40/25)². At 20 m³/h the corresponding losses are 0.25 and 0.64 bar. This simplified comparison cannot predict actual installed flow.
FI-405 and FIC-405 share one FT. How many independent physical flow measurements are documented?|One|Two|Three|The transmitter supplies the measured value to display and control functions. Additional functions do not create redundant process measurements.
A 12 mA temperature signal is shown as 37.5 °C. What should be compared first?|Receiving scale and transmitter range|Pump rating and line size|Tank volume and residence time|The 0–50 °C channel maps midpoint current to 25 °C. A display of 37.5 matches half of a 0–75 span. Check the receiving configuration before attributing sensor drift.
Both boundary flow signals read 20 m³/h but the tank rises. Which record helps discriminate the causes?|Independent level trend and return totals|Controller tag suffix|The valve body diameter alone|Zero indicated difference predicts constant inventory only if the boundary is complete. Check time alignment, unmetered returns and independent evidence of inventory change.
A 72% request enters two equal sequential output ranges. What is the second output on its own scale?|44%|22%|72%|Subtract the 50-point offset then normalize the remaining 22 points by the second span of 50. The earlier 22-point increment is not yet a normalized output.
A reviewer acknowledges DQ-06. Can the held report be released immediately?|No, first reconcile valid records|Yes, acknowledgement establishes accuracy|Yes, replace missing flow with zero|An acknowledged quality event can still cover missing data. Retain the affected interval and the independent comparison before changing its reporting status.
A marked-up sheet gives an equipment pressure but no study reference. What is the proper document disposition?|Retain an evidence request|Infer acceptance from the operating pressure|Close because the tag exists|Cross-reference the responsible pressure review and its revision. The educational record contains no substantiation for device suitability or plant protection.
At 742.5 m³/d product and 247.5 m³/d concentrate, what extra evidence is needed for a salt balance?|Concentrations on each relevant stream|Only the operating hours|Only the water temperature|Compute each solute rate from consistent volumetric flow and concentration units. Water closure alone cannot establish rejection, salt removal or product quality.
The flux was already averaged across unavailable hours. What happens if the same downtime allowance is applied again?|Area is overstated|Area is understated|No effect|An availability of 90% applied twice would change 825 m² to roughly 917 m² on the second pass. Record whether the selected flux is gross or net before applying factors.
A line has two valve rows and three instrument rows. A direct join produces how many records?|Six|Five|One|A many-to-many join produces 2 × 3 pairs. Group child records by line before joining if the objective is to count or sum physical lines.
A utility estimate charges 12 m³ rinse every day. What is the missing input?|Rinse campaigns per year|Normal air consumption|Number of stream table columns|Twelve cubic metres is per campaign. For 20 campaigns the annual volume is 240 m³. Daily billing would imply 350 campaigns on the example operating calendar.
During a day the reuse tank gains 6 m³. How much leaves if production is 742.5 m³?|736.5 m³|748.5 m³|742.5 m³|Write production minus delivered volume equals change in storage. A gain reduces delivery. A loss would increase it over the same interval.
Which change verifies R01?|TK-101 receives the screen discharge|SC-101 returns to itself|The title block changes alone|Revision B identifies the original self-reference. In revision C verify both the line destination and TK-101 inlet record. A new issue date alone supplies no evidence.
The register audit passes but no membrane pilot results are available. What is the defensible recommendation?|Proceed to verification with a documented condition|Certify the water quality|Delete the open assumption|Record the unresolved performance basis, assign process engineering ownership and request representative sampling and pilot results. Completeness checks do not establish physical performance.`.split(`
`).map(e=>e.split(`|`));var e={"+":[`a+b`,(e,t)=>e+t,`Add quantities on the same basis.`],"-":[`a-b`,(e,t)=>e-t,`Subtract the second value from the first. Retain the sign.`],"*":[`a*b`,(e,t)=>e*t,`Multiply the unit factor by the stated quantity.`],"/":[`a/b`,(e,t)=>e/t,`Divide the total by the stated basis.`],"%":[`100*a/b`,(e,t)=>100*e/t,`Divide by the reference, then express the ratio as a percentage.`],r:[`a*b/100`,(e,t)=>e*t/100,`Convert the percentage to a fraction before scaling.`],h:[`a*b/24`,(e,t)=>e*t/24,`Convert the daily flow to hourly flow before applying the factor.`],v:[`4*a/3600/(pi*(b/1000)**2)`,(e,t)=>4*e/3600/(Math.PI*(t/1e3)**2),`Convert bore to metres and hourly flow to m³/s, then divide by circular area.`],p:[`a*b/3600`,(e,t)=>e*t/3600,`Pressure rise in kPa times m³/s gives hydraulic kW. Exclude drive losses.`],i:[`4+16*a/b`,(e,t)=>4+16*e/t,`Scale the zero-based measurement to a 16 mA span and add the live zero.`],t:[`(a-4)*b/16`,(e,t)=>(e-4)*t/16,`Remove the live zero then scale by the upper range.`],k:[`(a/b)**2`,(e,t)=>(e/t)**2,`For the simplified water example at relative density one, square flow divided by effective Kv.`],u:[`a*b**2/2`,(e,t)=>e*t*t/2,`At 1,000 kg/m³ multiply velocity squared by K/2 to obtain kPa.`],q:[`4.18*a*b`,(e,t)=>4.18*e*t,`Assume constant water heat capacity 4.18 kJ/(kg K). Multiply mass rate by temperature change.`],f:[`1000*a/24/b`,(e,t)=>1e3*e/24/t,`Convert net daily permeate to litres per hour then divide by the net flux.`]},t=`Net reuse margin|742.5 delivery m³/d|-|700 demand m³/d|m³/d
Overall recovery|742.5 delivery m³/d|%|1000 incoming m³/d|%
Annual production|742.5 daily m³|*|350 operating days|m³/year
Wash return|10 media m³/d|+|30 UF m³/d|m³/d
Total return|40 wash m³/d|+|30 filtrate m³/d|m³/d
Equalization inflow|1000 feed m³/d|+|70 returns m³/d|m³/d
Clarifier overflow|1070 feed m³/d|-|40 sludge m³/d|m³/d
Press liquid yield|30 filtrate m³/d|%|40 sludge equivalent m³/d|%
Media discharge|1030 inlet m³/d|-|10 wash m³/d|m³/d
Process sheet average|30 assets|/|6 drawings|items/sheet
Unverified continuations|18 recorded links|-|14 verified links|links
Record coverage|16 confirmed|%|20 expected|%
Transfer duty|1070 water m³/d|/|24 hours|m³/h
Pump rating|1070 water m³/d|h|1.2 margin factor|m³/h
Duty vs rating|44.583 duty m³/h|%|53.5 rating m³/h|%
Equalization storage|1070 gross m³/d|h|4 hours|m³
Product storage|742.5 reuse m³/d|h|8 hours|m³
Tank plan area|247.5 volume m³|/|3 working depth m|m²
Hydraulic power|250 rise kPa|p|20 flow m³/h|kW
Shaft power|1.389 hydraulic kW|/|0.75 efficiency fraction|kW
Exchanger load|4 water kg/s|q|15 temperature change K|kW
RO feed velocity|41.25 flow m³/h|v|102 bore mm|m/s
Illustrative run volume|0.008171 area m²|*|48 developed length m|m³
Pipe transit|48 length m|/|1.402 speed m/s|s
Local loss|4 coefficient K|u|1.5 velocity m/s|kPa
Combined coefficient|2.5 elbow group K|+|1.3 fitting group K|dimensionless
Series losses|4.5 fitting kPa|+|12 pipe kPa|kPa
Valve differential|20 flow m³/h|k|40 effective Kv m³/h|bar
Reduced opening case|20 flow m³/h|k|25 effective Kv m³/h|bar
Travel error|58 command %|-|54 feedback %|points
Transmitter output|37.5 flow m³/h|i|75 full scale m³/h|mA
Indicated flow|16 signal mA|t|75 full scale m³/h|m³/h
Span utilisation|41.25 flow m³/h|%|75 range m³/h|%
Temperature indication|12 signal mA|t|50 upper range °C|°C
Flow comparison|12 signal mA|t|75 upper range m³/h|m³/h
Channel offset|25 receiver °C|-|24.6 reference °C|K
Flow error|42.92 target m³/h|-|41 measured m³/h|m³/h
Inventory gain|1.92 net m³/h|*|2 elapsed h|m³
Pressure reference|230 gauge kPa|+|101 ambient kPa|kPa abs
Follower target|30 leader m³/h|*|0.4 flow ratio|m³/h
Proportional increment|2 gain points per unit|*|3 deviation change|points
Second range demand|72 command %|-|50 split %|points above split
Invalid intervals|96 recorded intervals|-|91 accepted intervals|intervals
Lost duration|5 invalid intervals|*|15 minutes per interval|min
Availability|91 valid intervals|%|96 total intervals|%
Pressure record gap|12 required records|-|9 verified records|records
Converted gauge reading|1200 gauge kPa|+|101 local atmosphere kPa|kPa abs
Document review effort|12 records|*|0.75 hours per record|h
Membrane product|990 inlet m³/d|r|75 recovery %|m³/d
Concentrate|990 inlet m³/d|-|742.5 reuse m³/d|m³/d
Sensible heat rate|11.574074 water kg/s|q|20 rise K|kW
Net UF area|990 permeate m³/d|f|50 net flux L per m² h|m²
Net RO area|742.5 product m³/d|f|18 net flux L per m² h|m²
Clarifier area|1070 feed m³/d|h|1.25 inverse loading h/m|m²
Repeated line IDs|73 occurrences|-|66 unique IDs|rows
Mean instrument density|48 functions|/|6 process sheets|functions/sheet
Valve record match|81 matched|%|84 expected|%
Coincident air|6 actuators|*|12 NL/min each|NL/min
Rinse campaign|6 bays|*|2 m³ per bay|m³
Daily electricity|1000 water m³/d|*|1.1 specific kWh/m³|kWh/d
Transfer duration|247.5 inventory m³|/|30.9375 delivery m³/h|h
Storage rise|2 net m³/h|*|3 hours|m³
True use during filling|742.5 production m³|-|6 storage gain m³|m³
Open after first review|25 comments|-|18 verified closures|comments
Recheck fraction|7 remaining|%|25 original|%
Final residual|25 comments|-|25 verified closures|comments
Discipline hours|6 reviewers|*|3 meeting hours|person-hours
Evidence gap|32 requested files|-|28 current files|files
Evidence coverage|28 current|%|32 required|%
Net delivery|990 RO inlet m³/d|r|75 recovery %|m³/d
Sensitivity at lower recovery|990 RO inlet m³/d|r|70 recovery %|m³/d
Annual unit cost|399662.5 OPEX CAD/year|/|259875 annual product m³|CAD/m³`.split(`
`).map((t,n)=>{let[r,i,a,o,s]=t.split(`|`),c=parseFloat(i),l=parseFloat(o),[u,d,f]=e[a],p=u.replaceAll(`a`,`B1`).replaceAll(`b`,`B2`).replaceAll(`pi`,`PI()`).replaceAll(`**`,`^`);return{id:`atlas-`+n,title:r,x:i.slice(i.indexOf(` `)+1),y:o.slice(o.indexOf(` `)+1),a:c,b:l,unit:s,op:a,py:u,xl:p,calc:d,reason:f,equation:u.replaceAll(`**`,`^`).replaceAll(`*`,` × `).replaceAll(`pi`,`π`)}}),n=e=>t.slice(e*3,e*3+3),r=Object.fromEntries(t.slice(0,69).map(e=>[e.id,{title:e.title,make(t){let n=e.a,r=e.b,i=Math.abs(t*31)%7+1;e.op===`t`?n=5+i*2:[`%`,`i`].includes(e.op)?r+=i:n+=i;let a=e.calc(n,r);return{prompt:e.x+` = `+n+`. `+e.y+` = `+r+`. Calculate `+e.title.toLowerCase()+`.`,answers:[{label:e.title,value:a,unit:e.unit,tol:.01}],solution:[e.reason,e.equation+` → `+a.toFixed(4)+` `+e.unit],inputs:[n,r]}}}]));export{n,r as t};
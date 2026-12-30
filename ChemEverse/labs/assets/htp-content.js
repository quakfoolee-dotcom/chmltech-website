const rigs={
 "13": {
  "tag": "H-401",
  "name": "Composite wall",
  "action": "Sweep thickness",
  "unit": "K",
  "controls": [
   [
    "Heat flux",
    100,
    1500,
    50,
    800,
    "W/m²"
   ],
   [
    "Thickness",
    5,
    50,
    1,
    20,
    "mm"
   ],
   [
    "Conductivity",
    0.3,
    5,
    0.1,
    1,
    "W/(m K)"
   ],
   [
    "Contact resistance",
    0,
    0.02,
    0.001,
    0.005,
    "m² K/W"
   ],
   [
    "Probe zero",
    -2,
    2,
    0.05,
    0,
    "K"
   ],
   [
    "Probe σ",
    0,
    1,
    0.01,
    0,
    "K"
   ]
  ],
  "hidden": [
   2,
   3,
   4
  ],
  "cases": [
   "Reference wall",
   "Perfect contacts",
   "Poor contacts",
   "Conductive slab",
   "Probe offset",
   "Low signal"
  ],
  "presets": [
   {},
   {
    "3": 0
   },
   {
    "3": 0.02
   },
   {
    "2": 5
   },
   {
    "4": 1
   },
   {
    "0": 100,
    "2": 5,
    "3": 0,
    "5": 0.4
   }
  ],
  "note": "Use one steady reading at each thickness from 5 to 50 mm in 5 mm steps. The cold plate remains at 20 °C. Both interface resistances are included in the measured span.",
  "prompt": "Follow heat from H-401 through the two contacts and S-401 to E-401. The coolant removes heat. It never passes through the specimen.",
  "parts": [
   [
    "H-401",
    "Hot plate",
    "The prescribed net flux crosses a unit area. Electrical input and lateral leakage are outside the model.",
    "Which power reading would require a loss correction?"
   ],
   [
    "S-401",
    "Test specimen",
    "Thickness changes the bulk resistance. The total contact resistance stays fixed through a sweep.",
    "Why would changing the clamping load bias the slope?"
   ],
   [
    "E-401",
    "Cooled plate",
    "The cold surface stays at 20 °C. Coolant flow and its temperature rise are unspecified.",
    "Can the duty in watts be found without the area?"
   ],
   [
    "TT-401A",
    "Hot-side sensor",
    "The indicated hot temperature includes the net error assigned to the temperature difference.",
    "What happens to the intercept if this sensor reads high?"
   ],
   [
    "TT-401B",
    "Cold-side sensor",
    "The cold plate supplies the exact reference. The measurement span includes both contact faces.",
    "Which term disappears if the taps move to the specimen faces?"
   ]
  ],
  "tasks": [
   [
    "Map the thermal path",
    "Trace the two temperatures and the coolant on the P&ID.",
    "The measured span crosses three series resistances."
   ],
   [
    "Close the drop",
    "Predict the temperature difference at the default point.",
    "The bulk accounts for 16 K and the contacts for 4 K."
   ],
   [
    "Test a shortcut",
    "Infer conductivity by assigning the full drop to the slab.",
    "The estimate is 0.80 W/(m K), 20% below the input."
   ],
   [
    "Fit the wall",
    "Sweep thickness and inspect the area resistance plot.",
    "The slope is 1.00 m K/W and the intercept is 0.005 m² K/W."
   ],
   [
    "Remove contacts",
    "Repeat with perfect contacts.",
    "The slope stays fixed and apparent conductivity loses its thickness dependence."
   ],
   [
    "Compare thin slabs",
    "Contrast the 5 and 50 mm points for poor contacts.",
    "The thin specimen has the largest relative contact penalty."
   ],
   [
    "Change the material",
    "Select Conductive slab and repeat the fit.",
    "A smaller bulk drop increases relative sensitivity to the same additive offset."
   ],
   [
    "Check flux scaling",
    "Double flux from 400 to 800 W/m² at fixed thickness.",
    "The drop doubles and ideal resistance remains constant."
   ],
   [
    "Diagnose a zero",
    "Repeat Probe offset at two heat fluxes.",
    "An additive kelvin offset shifts the intercept by the offset divided by flux."
   ],
   [
    "Find weak readings",
    "Run Low signal at three seeds and count rejected inversions.",
    "A small or negative drop makes inversion unreliable."
   ],
   [
    "Test identifiability",
    "Try repeating a single thickness before fitting.",
    "Replicates constrain scatter but cannot determine a slope."
   ],
   [
    "Defend a result",
    "Use Challenge and propose a test to separate offset from contact loss.",
    "Repeat the sweep at a second flux and compare slopes and intercepts."
   ]
  ]
 },
 "14": {
  "tag": "H-402",
  "name": "Heated tube",
  "action": "Sweep Reynolds number",
  "unit": "K",
  "controls": [
   [
    "Reynolds number",
    10000,
    80000,
    500,
    30000,
    ""
   ],
   [
    "Prandtl number",
    1,
    8,
    0.5,
    5,
    ""
   ],
   [
    "Tube bore",
    10,
    50,
    1,
    25,
    "mm"
   ],
   [
    "Wall flux",
    2000,
    20000,
    500,
    10000,
    "W/m²"
   ],
   [
    "Probe zero",
    -2,
    2,
    0.05,
    0,
    "K"
   ],
   [
    "Probe σ",
    0,
    1,
    0.01,
    0,
    "K"
   ]
  ],
  "hidden": [
   4
  ],
  "cases": [
   "Reference tube",
   "Low Prandtl",
   "Wide tube",
   "High flux",
   "Wall offset",
   "Small film rise"
  ],
  "presets": [
   {},
   {
    "1": 1
   },
   {
    "2": 50
   },
   {
    "3": 20000
   },
   {
    "4": 0.5
   },
   {
    "2": 10,
    "3": 2000,
    "5": 0.12
   }
  ],
  "note": "Use 29 points from Re 10,000 to 80,000. The bulk reference is 30 °C at the measurement station. Constant fluid conductivity is 0.60 W/(m K).",
  "prompt": "Follow the fluid through H-402. TT-402A and TT-402B measure a local wall-to-bulk difference at one section. The indicated rise is not the axial heating of the stream.",
  "parts": [
   [
    "FT-402",
    "Flow station",
    "A prescribed flow condition fixes Reynolds number for each reading. No density or viscosity conversion is assumed.",
    "Can a unique mass flow be obtained from Reynolds number alone?"
   ],
   [
    "H-402",
    "Heated test tube",
    "A uniform net wall flux drives heating of a smooth, developed internal flow.",
    "What happens if part of the electrical duty heats the surroundings?"
   ],
   [
    "TT-402A",
    "Wall sensor",
    "The indicated inner wall temperature shares the differential channel error.",
    "How would an external skin probe change this measurement?"
   ],
   [
    "TT-402B",
    "Bulk reference",
    "The local mixing-cup temperature is fixed at 30 °C. It represents a cross-section energy average.",
    "Why is a centreline thermometer only a proxy?"
   ],
   [
    "TDI-402",
    "Film rise indicator",
    "The display subtracts bulk temperature from wall temperature. A small rise amplifies relative error.",
    "Which end of the sweep loses precision first?"
   ]
  ],
  "tasks": [
   [
    "Identify the station",
    "Trace wall and bulk temperature signals to the differential display.",
    "Both temperatures refer to the same axial station."
   ],
   [
    "Recover film h",
    "Calculate the default film coefficient from flux and rise.",
    "A rise near 2.493 K gives about 4,011 W/(m² K)."
   ],
   [
    "Convert to Nu",
    "Use the bore in metres and conductivity 0.60 W/(m K).",
    "The reference Nusselt number is about 167.1."
   ],
   [
    "Estimate the exponent",
    "Fit the log-transformed sweep at fixed Pr.",
    "Ideal readings recover a slope of 0.8."
   ],
   [
    "Check Reynolds scaling",
    "Compare Re 20,000 and 40,000 at equal flux.",
    "The heat transfer coefficient increases by a factor of about 1.74."
   ],
   [
    "Change Prandtl number",
    "Compare reference and Low Prandtl at equal Re.",
    "The normalization removes the prescribed Pr effect."
   ],
   [
    "Test diameter",
    "Double bore at fixed Re, Pr and flux.",
    "Nusselt number stays fixed and the film rise doubles."
   ],
   [
    "Double flux",
    "Compare the reference point with High flux.",
    "Film rise doubles while the ideal coefficient stays constant."
   ],
   [
    "Assess probe bias",
    "Run Wall offset and inspect the fitted exponent.",
    "A positive offset flattens the fitted trend."
   ],
   [
    "Find a weak signal",
    "Run Small film rise and examine the largest Re values.",
    "The rise approaches sensor scatter. Invalid inversions must be counted."
   ],
   [
    "Test repeatability",
    "Repeat one noisy sweep with the same seed and then a new seed.",
    "Replay checks reproducibility. A new seed samples different scatter."
   ],
   [
    "Challenge a correlation",
    "Use Challenge and change flux while holding the flow range fixed.",
    "A fitted exponent that shifts with flux can indicate additive probe bias."
   ]
  ]
 },
 "15": {
  "tag": "H-403",
  "name": "Double-pipe exchanger",
  "action": "Map hot flow",
  "unit": "kW",
  "controls": [
   [
    "Hot inlet",
    45,
    85,
    1,
    70,
    "°C"
   ],
   [
    "Cold inlet",
    10,
    30,
    1,
    20,
    "°C"
   ],
   [
    "Hot flow",
    0.05,
    0.5,
    0.01,
    0.2,
    "kg/s"
   ],
   [
    "Cold flow",
    0.05,
    0.5,
    0.01,
    0.25,
    "kg/s"
   ],
   [
    "Flow arrangement",
    0,
    1,
    1,
    1,
    "",
    [
     "Parallel",
     "Counterflow"
    ]
   ],
   [
    "Line loss",
    0,
    15,
    1,
    5,
    "%"
   ],
   [
    "Core UA",
    0.2,
    1.2,
    0.05,
    0.6,
    "kW/K"
   ],
   [
    "Probe zero",
    -2,
    2,
    0.05,
    0,
    "K"
   ],
   [
    "Probe σ",
    0,
    1,
    0.01,
    0,
    "K"
   ]
  ],
  "hidden": [
   5,
   7
  ],
  "cases": [
   "Reference duty",
   "Parallel flow",
   "Balanced capacities",
   "Insulated delivery",
   "Reduced UA",
   "Probe bias"
  ],
  "presets": [
   {},
   {
    "4": 0
   },
   {
    "3": 0.2
   },
   {
    "5": 0
   },
   {
    "6": 0.4
   },
   {
    "7": -1
   }
  ],
  "note": "Map 46 hot flows from 0.05 to 0.50 kg/s. The two streams have equal specific heat, 4.18 kJ/(kg K). Line loss is a fraction of the core duty. Probe error applies to the delivered cold outlet.",
  "prompt": "Trace the two independent streams and locate TT-403C before the loss and TT-403D after it. Both drawings show the reference counterflow case. The bench can also model parallel flow.",
  "parts": [
   [
    "E-403",
    "Exchanger core",
    "The insulated core transfers equal energy between streams. Conductance UA includes both films and the wall.",
    "Which outlet belongs in a core log mean?"
   ],
   [
    "TT-403A",
    "Hot feed",
    "The hot inlet is an exact boundary condition. Hot and cold mass flows are imposed separately.",
    "How does inlet temperature affect maximum possible duty?"
   ],
   [
    "TT-403B",
    "Hot outlet",
    "The drop on the hot side sets the independent core duty.",
    "Which heat capacity rate multiplies this temperature drop?"
   ],
   [
    "TT-403C",
    "Core cold outlet",
    "This reading precedes delivery losses. It closes the heat balance over the exchanger alone.",
    "Which temperature pairs define the counterflow ends?"
   ],
   [
    "TT-403D",
    "Delivery probe",
    "The final cold temperature includes line loss, bias and scatter. It sets the useful duty at the user.",
    "Can this probe alone distinguish a line loss from a bias?"
   ]
  ],
  "tasks": [
   [
    "Choose a boundary",
    "Mark the exchanger outlet and the user delivery point.",
    "Only the delivery point includes the downstream loss."
   ],
   [
    "Find the limiting side",
    "Compare capacity rates at the reference setting.",
    "The hot stream limits transfer at 0.836 kW/K."
   ],
   [
    "Bound the duty",
    "Compute the ideal maximum heat transfer for the given inlets.",
    "The maximum is 41.8 kW before applying effectiveness."
   ],
   [
    "Close the core",
    "Recover heat from both streams before the line loss.",
    "Both estimates give about 18.208 kW."
   ],
   [
    "Audit the delivery",
    "Compare the final reading with the core duty.",
    "The delivery supplies about 17.297 kW. The line removes 0.910 kW."
   ],
   [
    "Recover conductance",
    "Pair the correct terminal temperatures and use the log mean.",
    "The core log mean is 30.346 K and UA is 0.600 kW/K."
   ],
   [
    "Test balanced flow",
    "Select Balanced capacities and compare the terminal differences.",
    "The differences agree. Use their common value for the log mean."
   ],
   [
    "Reverse flow",
    "Compare parallel and counterflow at fixed UA.",
    "Parallel flow gives a smaller duty for this case."
   ],
   [
    "Locate the threshold",
    "Map hot flow and find the first point above 15 kW.",
    "Bracket the crossing. A point estimate is only a screening result."
   ],
   [
    "Separate two losses",
    "Compare Reduced UA and Insulated delivery at reference flow.",
    "Reduced UA changes both duties. Insulating delivery changes only the final reading."
   ],
   [
    "Test the probe",
    "Estimate the duty error from a 1 K shift on TT-403D.",
    "The error magnitude at 0.25 kg/s is 1.045 kW."
   ],
   [
    "Defend the guarantee",
    "In Challenge repeat at two cold flows and propose an independent check.",
    "Check probe calibration and inlet conditions before assigning a loss or accepting duty."
   ]
  ]
 },
 "16": {
  "tag": "H-404",
  "name": "Cooling specimen",
  "action": "Run cooling curve",
  "unit": "°C",
  "controls": [
   [
    "Elapsed time",
    0,
    600,
    5,
    120,
    "s"
   ],
   [
    "Film coefficient",
    10,
    200,
    5,
    80,
    "W/(m² K)"
   ],
   [
    "Volume / area",
    1,
    15,
    1,
    5,
    "mm"
   ],
   [
    "Solid conductivity",
    1,
    50,
    1,
    15,
    "W/(m K)"
   ],
   [
    "Probe lag",
    0,
    120,
    5,
    0,
    "s"
   ],
   [
    "Probe zero",
    -2,
    2,
    0.05,
    0,
    "K"
   ],
   [
    "Probe σ",
    0,
    1,
    0.01,
    0,
    "K"
   ]
  ],
  "hidden": [
   1,
   4,
   5
  ],
  "cases": [
   "Reference cooling",
   "Small specimen",
   "Slow probe",
   "Biot boundary",
   "Internal gradients",
   "Noisy tail"
  ],
  "presets": [
   {},
   {
    "2": 2
   },
   {
    "4": 60
   },
   {
    "1": 100,
    "2": 5,
    "3": 5
   },
   {
    "1": 150,
    "2": 10,
    "3": 2
   },
   {
    "2": 2,
    "6": 0.5
   }
  ],
  "note": "Sample every 5 s through 600 s. The specimen and probe start at 80 °C in a 20 °C bath. The volumetric heat capacity is 3.60 MJ/(m³ K). Time selects an instant on this cooling history.",
  "prompt": "Follow energy from the specimen to the bath. The bath is a fixed-temperature boundary with a batch charge. There is no continuous process stream. The P&ID identifies the two temperature channels and stirrer.",
  "parts": [
   [
    "V-404",
    "Stirred bath",
    "The bath has a fixed 20 °C bulk temperature. A real finite bath would absorb heat and warm up.",
    "How would a drifting bath affect the inferred time constant?"
   ],
   [
    "M-404",
    "Agitator",
    "Mixing motivates the uniform bath assumption. The film coefficient is prescribed separately.",
    "Can speed alone establish the boundary coefficient?"
   ],
   [
    "S-404",
    "Solid specimen",
    "Volume divided by exposed area sets the characteristic length. The model assumes a uniform solid temperature.",
    "Which dimensionless ratio checks this approximation?"
   ],
   [
    "TT-404A",
    "Specimen probe",
    "A first-order sensing element can lag the solid temperature. Offset and noise are applied after lag.",
    "Where does the lag have the greatest effect on slope?"
   ],
   [
    "TT-404B",
    "Bath probe",
    "The model uses the bath as an exact reference when calculating excess temperature.",
    "Why is a small final excess hard to measure?"
   ]
  ],
  "tasks": [
   [
    "Read the boundary",
    "Identify both probes and the heat sink on the process drawing.",
    "Heat leaves the solid and enters an ideal fixed-temperature bath."
   ],
   [
    "Compute Biot number",
    "Use the volume-to-area length in metres.",
    "The reference Biot number is 0.0267."
   ],
   [
    "Check the time scale",
    "Predict the time required for the original excess to fall to 1/e.",
    "The time constant is 225 s."
   ],
   [
    "Read the probe",
    "Estimate temperature after 120 s with no lag.",
    "The ideal solid and the indication both reach 55.199 °C."
   ],
   [
    "Fit the decay",
    "Run the reference curve and fit the log of normalized excess.",
    "The negative reciprocal of the slope is 225 s."
   ],
   [
    "Change geometry",
    "Select Small specimen and compare time constants.",
    "A 2 mm characteristic length gives 90 s."
   ],
   [
    "Diagnose lag",
    "Compare Slow probe against the reference during the first minute.",
    "The probe stays warmer and the early decay looks slower."
   ],
   [
    "Inspect the limit",
    "Select Biot boundary and inspect the validity flag.",
    "At Bi = 0.1 the strict screening test fails."
   ],
   [
    "Challenge uniformity",
    "Run Internal gradients and examine the fitted curve.",
    "Even a perfect fit to synthetic data cannot validate a uniform solid."
   ],
   [
    "Inspect the tail",
    "Run Noisy tail and count the points excluded from the log fit.",
    "Late excess values approach zero. Noise can reverse their sign."
   ],
   [
    "Test repeatability",
    "Change the noise seed and compare early and late estimates.",
    "Late estimates are sensitive to relative error in the remaining excess."
   ],
   [
    "Select a model",
    "In Challenge propose a test that separates sensor and specimen time scales.",
    "Calibrate the probe independently and compare multiple internal temperatures."
   ]
  ]
 }
};

const rigs={
 "17": {
  "tag": "MS-501",
  "name": "Two-chamber diffusion cell",
  "action": "Run diffusion curve",
  "unit": "mol/m³",
  "controls": [
   [
    "Elapsed time",
    0,
    240,
    0.25,
    60,
    "min"
   ],
   [
    "Diffusivity",
    0.5,
    3,
    0.1,
    1.5,
    "nm²/ns"
   ],
   [
    "Membrane thickness",
    20,
    200,
    5,
    50,
    "μm"
   ],
   [
    "Active area",
    10,
    100,
    5,
    50,
    "cm²"
   ],
   [
    "Sensor zero",
    -0.2,
    0.2,
    0.005,
    0,
    "mol/m³"
   ],
   [
    "Sensor σ",
    0,
    0.1,
    0.005,
    0,
    "mol/m³"
   ]
  ],
  "hidden": [
   1,
   4
  ],
  "cases": [
   "Reference membrane",
   "Double thickness",
   "Half area",
   "Rapid diffusion",
   "Receiver offset",
   "Noisy tail"
  ],
  "presets": [
   {},
   {
    "2": 100
   },
   {
    "3": 25
   },
   {
    "1": 3,
    "2": 20,
    "3": 100
   },
   {
    "4": 0.05
   },
   {
    "5": 0.025
   }
  ],
  "note": "Record 49 points every 5 min. For rapid transfer, select early times manually in 0.25 min increments. Each well-mixed chamber holds 100 mL. Only the receiver indication has measurement error.",
  "prompt": "Trace net solute transport across M-501. The liquids stay in their chambers. In the reference case, check both indicated concentrations against the initial inventory before fitting a decay.",
  "parts": [
   [
    "V-501A",
    "Donor cell",
    "The initial concentration is 10 mol/m³. A stir bar maintains a uniform donor concentration.",
    "What initial inventory does 100 mL contain?"
   ],
   [
    "M-501",
    "Diffusion barrier",
    "A fixed active area separates the cells. The model assumes unit partitioning and negligible film resistance.",
    "What happens if a stagnant film adds resistance?"
   ],
   [
    "V-501B",
    "Receiver cell",
    "The initially solute-free receiver approaches 5 mol/m³. The model neglects sampling losses.",
    "Why would removing samples shift the final concentration?"
   ],
   [
    "AI-501A",
    "Donor analyser",
    "The independent donor channel is ideal. Challenge mode suppresses this reading.",
    "How can this channel expose a receiver offset?"
   ],
   [
    "AI-501B",
    "Receiver analyser",
    "The receiver signal includes the specified zero error and random scatter.",
    "Why does one small offset matter most near equilibrium?"
   ]
  ],
  "tasks": [
   [
    "Locate the boundary",
    "Follow the process drawing and identify what crosses the barrier.",
    "Solute crosses. Each well-mixed chamber retains its liquid volume."
   ],
   [
    "Close the inventory",
    "Convert the 100 mL charge and 10 mol/m³ into moles.",
    "Initially 0.001 mol is present. Both chambers ultimately contain 0.0005 mol."
   ],
   [
    "Predict equilibrium",
    "Calculate the final concentration in each cell.",
    "Equal volumes give 5 mol/m³ on each side."
   ],
   [
    "Check an early sample",
    "Set the elapsed time to 5 min and step once.",
    "The receiver reaches about 2.967 mol/m³."
   ],
   [
    "Fit diffusivity",
    "Run the reference curve and inspect the log slope.",
    "A decay rate of 0.18 per minute gives 1.50 nm²/ns."
   ],
   [
    "Change thickness",
    "Compare Double thickness with the reference.",
    "Doubling thickness doubles the time scale while preserving equilibrium."
   ],
   [
    "Test area",
    "Compare Half area with Double thickness.",
    "Both change the area-to-thickness ratio by the same factor."
   ],
   [
    "Find an informative time",
    "Compare readings near 5.5 min and 60 min.",
    "Sensitivity to the diffusivity peaks near 1 divided by the decay rate."
   ],
   [
    "Resolve a fast test",
    "Select Rapid diffusion. Record at 0, 0.25, 0.5 and 1 min.",
    "Early manual observations resolve what the 5 min sweep misses."
   ],
   [
    "Investigate the offset",
    "Run Receiver offset and inspect the indicated inventory.",
    "The donor plus receiver concentrations exceed 10 mol/m³ by 0.05."
   ],
   [
    "Assess the tail",
    "Run Noisy tail with three seeds. Compare exclusions and slopes.",
    "Late observations amplify relative error and the cutoff may bias the result."
   ],
   [
    "Defend the estimate",
    "Use Challenge. Propose an independent check for membrane control.",
    "Repeat with a second thickness and assess mixing sensitivity separately."
   ]
  ]
 },
 "18": {
  "tag": "MS-502",
  "name": "Air–water contactor",
  "action": "Run absorption curve",
  "unit": "mg/L",
  "controls": [
   [
    "Elapsed time",
    0,
    300,
    1,
    60,
    "s"
   ],
   [
    "Agitator",
    100,
    600,
    10,
    300,
    "rpm"
   ],
   [
    "Air flow",
    1,
    10,
    0.5,
    4,
    "L/min"
   ],
   [
    "Saturation",
    6,
    10,
    0.1,
    8,
    "mg/L"
   ],
   [
    "Probe lag",
    0,
    120,
    1,
    0,
    "s"
   ],
   [
    "Sensor zero",
    -0.5,
    0.5,
    0.01,
    0,
    "mg/L"
   ],
   [
    "Sensor σ",
    0,
    0.2,
    0.01,
    0,
    "mg/L"
   ]
  ],
  "hidden": [
   4,
   5
  ],
  "cases": [
   "Reference aeration",
   "Double speed",
   "Low air flow",
   "Slow probe",
   "Equal time scales",
   "Noisy saturation"
  ],
  "presets": [
   {},
   {
    "1": 600
   },
   {
    "2": 1
   },
   {
    "4": 30
   },
   {
    "4": 50
   },
   {
    "6": 0.1
   }
  ],
  "note": "Sample dissolved oxygen every 5 s for 300 s. The initial liquid and probe readings are 1 mg/L. The bath is water with no oxygen demand. Saturation is an independent input.",
  "prompt": "Trace air through SP-502 to the vent. Locate FT-502 on the P&ID. Oxygen dissolves into the water. The gas outlet flow and composition are outside the balance.",
  "parts": [
   [
    "V-502",
    "Contact vessel",
    "The well-mixed water charge absorbs oxygen toward a prescribed saturation concentration.",
    "Why does the initial driving force change when saturation changes?"
   ],
   [
    "M-502",
    "Agitator",
    "The synthetic transfer coefficient scales with speed raised to 1.2. The liquid volume stays fixed.",
    "Can a higher speed change equilibrium in this model?"
   ],
   [
    "FT-502",
    "Air flow transmitter",
    "The indicated air rate sets one factor in the transfer correlation. Gas depletion is neglected.",
    "What changes if air flow falls to one quarter?"
   ],
   [
    "SP-502",
    "Ring sparger",
    "Bubbles create a gas–liquid interface. Bubble size and interfacial area are not solved individually.",
    "Can a dissolved oxygen trace separate area from film transfer?"
   ],
   [
    "AI-502",
    "Oxygen probe",
    "The probe may lag the water concentration. Its zero shift and scatter are added after the dynamic response.",
    "How would a separate instrument step test change the inference?"
   ]
  ],
  "tasks": [
   [
    "Trace the air",
    "Follow FT-502 through the sparger to the outlet.",
    "Liquid stays in the vessel. Air flows through the apparatus."
   ],
   [
    "Calculate the deficit",
    "Subtract the initial concentration from the saturation setting.",
    "The reference driving difference is 7 mg/L."
   ],
   [
    "Check the default",
    "Read the concentration at 60 s and compare with the ideal curve.",
    "The dissolved concentration is 5.892 mg/L with no lag."
   ],
   [
    "Fit a coefficient",
    "Run the reference case and inspect the central interval.",
    "The negative log-deficit slope gives 0.0200 per second."
   ],
   [
    "Time 90% recovery",
    "Find when only 10% of the initial deficit remains.",
    "The model gives about 115.13 s. The grid brackets this time."
   ],
   [
    "Double the speed",
    "Compare the time scale and saturation with Double speed.",
    "The rate increases by about 2.30 times. Saturation is unchanged."
   ],
   [
    "Reduce the air",
    "Select Low air flow and repeat the fit.",
    "One quarter of the rate of air delivery halves the model coefficient."
   ],
   [
    "Change saturation",
    "Raise saturation to 10 mg/L without changing mixing.",
    "The asymptote rises and the normalized ideal slope stays fixed."
   ],
   [
    "Diagnose probe lag",
    "Compare Slow probe with the true concentration trace.",
    "The indication trails the process and biases a simple exponential fit."
   ],
   [
    "Match time scales",
    "Select Equal time scales and inspect the first 50 s.",
    "The normalized probe deficit is twice the inverse of e at 50 s."
   ],
   [
    "Question the tail",
    "Run Noisy saturation and list nonpositive deficits.",
    "These readings remain in the logbook but cannot enter a log transform."
   ],
   [
    "Plan a discriminating test",
    "In Challenge propose how to separate probe and transfer dynamics.",
    "Calibrate the probe response independently and vary agitation."
   ]
  ]
 },
 "19": {
  "tag": "MS-503",
  "name": "Binary tray column",
  "action": "Map tray composition",
  "unit": "fraction",
  "controls": [
   [
    "Liquid mole fraction",
    0.05,
    0.95,
    0.01,
    0.4,
    ""
   ],
   [
    "Relative volatility",
    1.2,
    4,
    0.1,
    2.4,
    ""
   ],
   [
    "Tray efficiency",
    0.3,
    1,
    0.05,
    0.7,
    ""
   ],
   [
    "Inlet vapour fraction",
    0.05,
    0.9,
    0.01,
    0.25,
    ""
   ],
   [
    "Reflux ratio",
    0.5,
    6,
    0.5,
    2,
    ""
   ],
   [
    "Sensor zero",
    -0.05,
    0.05,
    0.001,
    0,
    "fraction"
   ],
   [
    "Sensor σ",
    0,
    0.02,
    0.001,
    0,
    "fraction"
   ]
  ],
  "hidden": [
   2,
   5
  ],
  "cases": [
   "Reference tray",
   "Ideal tray",
   "Low volatility",
   "High reflux",
   "Zero driving force",
   "Noisy analyser"
  ],
  "presets": [
   {},
   {
    "2": 1
   },
   {
    "1": 1.2
   },
   {
    "4": 5
   },
   {
    "0": 0.25,
    "1": 3,
    "3": 0.5
   },
   {
    "6": 0.01
   }
  ],
  "note": "Map 19 liquid compositions from 0.05 to 0.95. One tray is measured independently. The separate rectifying construction uses a fixed distillate target of 0.95 and stops at or below a liquid mole fraction of 0.50.",
  "prompt": "Trace rising vapour and descending liquid at TR-503. The operating line represents a separate rectifying section. The flow diagram shows the selected contact, with the rest of the column outside the boundary.",
  "parts": [
   [
    "C-503",
    "Binary column",
    "The adjacent stages show the flow path. Only the selected contact has a local vapour balance in this experiment.",
    "Which data would a full column calculation require?"
   ],
   [
    "TR-503",
    "Selected tray",
    "Efficiency scales the difference between equilibrium vapour and entering vapour. The driving difference may be negative.",
    "When does the efficiency ratio become indeterminate?"
   ],
   [
    "AI-503A",
    "Inlet vapour analyser",
    "The light component mole fraction entering from below is fixed for the tray sweep.",
    "Why does the imposed inlet stay fixed when reflux changes?"
   ],
   [
    "AI-503B",
    "Outlet vapour analyser",
    "The outgoing vapour reading includes zero shift and scatter. Values outside zero to one remain flagged.",
    "How does a small driving force magnify measurement error?"
   ],
   [
    "AI-503C",
    "Liquid analyser",
    "The exiting liquid composition defines the equilibrium target at constant relative volatility.",
    "Does this reading alone determine the actual outlet vapour?"
   ]
  ],
  "tasks": [
   [
    "Set the boundary",
    "Identify both vapour samples and the exiting liquid.",
    "The efficiency calculation refers to one local contact."
   ],
   [
    "Predict equilibrium",
    "Use the reference liquid fraction and relative volatility.",
    "The equilibrium vapour mole fraction is about 0.61538."
   ],
   [
    "Calculate actual change",
    "Compare the outlet and inlet vapour readings.",
    "The outlet is 0.50577. It traverses 70% of the equilibrium gap."
   ],
   [
    "Recover efficiency",
    "Map 19 compositions and inspect the fitted slope.",
    "The ideal reference sweep gives 0.70 and a zero intercept."
   ],
   [
    "Test the ideal limit",
    "Select Ideal tray and compare outlet and equilibrium.",
    "The outgoing vapour matches equilibrium at every composition."
   ],
   [
    "Reverse the drive",
    "At reference settings choose a liquid fraction of 0.05.",
    "The vapour loses light component. Both changes are negative."
   ],
   [
    "Locate a singularity",
    "Select Zero driving force and inspect the local estimate.",
    "With equal inlet and equilibrium vapour no local efficiency is identifiable."
   ],
   [
    "Trace ideal contacts",
    "Follow the staircase from 0.95 to the 0.50 target.",
    "Six complete ideal steps reach or cross the target in the reference case."
   ],
   [
    "Raise reflux",
    "Compare the operating line and local reading for High reflux.",
    "The line moves toward the diagonal while the independent tray reading stays fixed."
   ],
   [
    "Detect a pinch",
    "Select Low volatility and inspect the staircase.",
    "The driving gap vanishes before the target. More steps cannot cross a pinch."
   ],
   [
    "Estimate a bias",
    "Add a 0.02 outlet zero shift and repeat the map.",
    "The intercept moves by 0.02. The fitted slope remains unchanged without noise."
   ],
   [
    "Defend scale-up",
    "Explain why the fitted local efficiency cannot specify a tower height.",
    "A full design needs section flows, feed condition, pressure and stage performance."
   ]
  ]
 },
 "20": {
  "tag": "MS-504",
  "name": "Isothermal batch reactor",
  "action": "Fit and test rate laws",
  "unit": "mol/L",
  "controls": [
   [
    "Elapsed time",
    0,
    90,
    1,
    20,
    "min"
   ],
   [
    "Temperature",
    290,
    330,
    1,
    305,
    "K"
   ],
   [
    "Initial concentration",
    0.2,
    2,
    0.1,
    1,
    "mol/L"
   ],
   [
    "Order",
    1,
    2,
    1,
    1,
    "",
    [
     "First order",
     "Second order"
    ]
   ],
   [
    "Activation energy",
    20,
    70,
    1,
    45,
    "kJ/mol"
   ],
   [
    "Sensor zero",
    -0.05,
    0.05,
    0.001,
    0,
    "mol/L"
   ],
   [
    "Sensor σ",
    0,
    0.02,
    0.001,
    0,
    "mol/L"
   ]
  ],
  "hidden": [
   3,
   4,
   5
  ],
  "cases": [
   "First-order reference",
   "Second order",
   "Dilute start",
   "High temperature",
   "Positive offset",
   "Noisy second order"
  ],
  "presets": [
   {},
   {
    "3": 2
   },
   {
    "2": 0.5
   },
   {
    "1": 330
   },
   {
    "5": 0.025
   },
   {
    "3": 2,
    "6": 0.01
   }
  ],
  "note": "Run four 91-point traces from 0 to 90 min. Fit both orders at three temperatures. Use the first fit to predict a fourth trace at the selected temperature and a different initial concentration. Compare errors in mol/L.",
  "prompt": "Trace the closed thermal circuit between E-504 and the jacket. No reactant enters or leaves the well-mixed batch during the measurement. Jacket flow and heat duty are outside this kinetic model.",
  "parts": [
   [
    "R-504",
    "Batch reactor",
    "A fictional solute disappears at constant liquid volume and temperature. There are no competing reactions.",
    "What does a constant-volume balance omit?"
   ],
   [
    "M-504",
    "Agitator",
    "Mixing is assumed fast enough to make the sampled concentration representative of the entire charge.",
    "How could nonuniform mixing bias an early rate?"
   ],
   [
    "TT-504",
    "Temperature transmitter",
    "The model uses a fixed absolute temperature. The Arrhenius comparison uses kelvin throughout.",
    "Why would a warm-up period bias the fitted coefficient?"
   ],
   [
    "AI-504",
    "Concentration analyser",
    "The probe measures residual solute concentration. Zero shift and random scatter act on concentration before conversion is computed.",
    "What goes wrong with a logarithm near disappearance?"
   ],
   [
    "E-504",
    "Thermostatic bath",
    "A circulating heat-transfer fluid represents the isothermal boundary. No energy balance or heater rating is implied.",
    "What evidence would be needed to confirm an isothermal run?"
   ]
  ],
  "tasks": [
   [
    "Trace the jacket",
    "Separate the heat-transfer fluid path from the batch inventory.",
    "The jacket circuit is closed and does not exchange material with the batch."
   ],
   [
    "Check the initial state",
    "Set the time to zero for each order.",
    "Both return the initial concentration before measurement error."
   ],
   [
    "Evaluate temperature",
    "Compute the first-order coefficient at 305 K using 45 kJ/mol.",
    "The reference coefficient rises from 0.0300 to 0.040325 per minute."
   ],
   [
    "Predict concentration",
    "Compare the two laws after 20 min at 300 K and 1 mol/L.",
    "First order gives 0.5488 mol/L and second order gives 0.6250 mol/L."
   ],
   [
    "Check units",
    "Change the order and inspect the coefficient units.",
    "Second order needs L/(mol min). The first-order constant uses inverse minutes."
   ],
   [
    "Fit three temperatures",
    "Use Fit and test rate laws and inspect the training estimates.",
    "The correct ideal law yields an activation energy of 45 kJ/mol."
   ],
   [
    "Reserve a prediction",
    "Compare the test errors without recalibrating either law.",
    "The withheld trace changes starting concentration at the first temperature."
   ],
   [
    "Test half-life",
    "Compare 0.5 and 1 mol/L starts at the same temperature.",
    "The first-order half-life stays fixed. The second-order half-life doubles at the lower start."
   ],
   [
    "Examine the tail",
    "Select High temperature and add noise. Count negative readings.",
    "Concentration fitting retains signed values. Logarithmic fitting cannot do this."
   ],
   [
    "Diagnose an offset",
    "Compare Positive offset with the clean reference case.",
    "Residuals at low concentration can expose a baseline shift."
   ],
   [
    "Repeat a blind trial",
    "In Challenge compare withheld error at seeds 301 and 303.",
    "Check whether the ranking persists when scatter changes."
   ],
   [
    "Defend the rate law",
    "State what would invalidate the chosen order outside this range.",
    "A warm-up, changing volume or parallel reaction would break these assumptions."
   ]
  ]
 }
};

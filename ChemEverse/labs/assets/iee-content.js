const rigs={
 "21": {
  "tag": "RT-601",
  "name": "Tracer response rig",
  "action": "Integrate tracer pulse",
  "unit": "1/min",
  "controls": [
    [
      "Elapsed time",
      0,
      60,
      0.025,
      0,
      "min"
    ],
    [
      "Main mean",
      3,
      15,
      1,
      8,
      "min"
    ],
    [
      "Tanks in series",
      1,
      6,
      1,
      3,
      ""
    ],
    [
      "Fast fraction",
      0,
      0.3,
      0.01,
      0.1,
      ""
    ],
    [
      "Detector zero",
      -0.01,
      0.01,
      0.0001,
      0,
      "1/min"
    ],
    [
      "Detector σ",
      0,
      0.01,
      0.0001,
      0,
      "1/min"
    ],
    [
      "FIC-602 · Main flow",
      0.5,
      1.2,
      0.01,
      0,
      "L/min"
    ],
    [
      "FIC-603 · Bypass flow",
      0,
      0.3,
      0.01,
      0,
      "L/min"
    ],
    [
      "Inactive bank volume",
      0,
      0.5,
      0.01,
      0,
      "fraction"
    ],
    [
      "Stages lost to backmixing",
      0,
      5,
      1,
      0,
      ""
    ]
  ],
  "hidden": [
    1,
    3,
    4,
    6,
    7,
    8,
    9
  ],
  "cases": [
    "Reference conditions",
    "No bypass",
    "Single tank",
    "Large fast path",
    "Long tail",
    "Noisy baseline",
    "Valve experiment",
    "Dead volume",
    "Poor stage separation"
  ],
  "presets": [
    {},
    {
      "3": 0
    },
    {
      "2": 1,
      "3": 0
    },
    {
      "3": 0.3
    },
    {
      "1": 15,
      "2": 1
    },
    {
      "4": 0.001,
      "5": 0.002
    },
    {
      "6": 0.9,
      "7": 0.1
    },
    {
      "6": 0.9,
      "7": 0.1,
      "8": 0.25
    },
    {
      "6": 0.9,
      "7": 0.1,
      "9": 2
    }
  ],
  "note": "Choose stirred tanks or plug flow. Inject a pulse or start a sustained step feed at 0 min. A full experiment saves 313 readings to 60 min.",
  "prompt": "Trace the carrier from TK-601 through P-601 and FT-601. Find injection before the split, then follow both paths to MX-601, AI-601 and TK-602.",
  "parts": [
    [
      "INJ-601",
      "Tracer injector",
      "P-601 feeds the steady carrier through FT-601. INJ-601 delivers a pulse or a sustained feed before the split. Each new injection starts a separate run.",
      "How could a broad pulse change the outlet peak?"
    ],
    [
      "V-601",
      "Main tank bank",
      "FT-602 measures main flow. FIC-602 positions FCV-602 to feed the descending, agitated bank. The reference has three 2.40 L stages. The outlet feeds the mixer by gravity.",
      "What does adding stages do at fixed mean time?"
    ],
    [
      "V-602",
      "Fast branch",
      "FT-603, FIC-603 and FCV-603 set the parallel flow through V-602. At 0.10 L/min its 50 mL reference volume gives a 0.50 min mean.",
      "Can an early peak also occur in a single tank?"
    ],
    [
      "AI-601",
      "Tracer analyser",
      "MX-601 combines both branches before AI-601. Its normalized detector signal is measured in inverse minutes. TK-602 collects the effluent.",
      "What happens to the second moment if the baseline is high?"
    ],
    [
      "DAQ-601",
      "Pulse recorder",
      "The recorder uses a fine early grid. Integrate against the actual time stamps and average duplicate times.",
      "Why is an unweighted sum misleading?"
    ]
  ],
  "tasks": [
    [
      "Follow the pulse",
      "Press Inject tracer. Follow both branches to the detector. Compare their signals with the first two minutes in Analysis.",
      "Both paths enter the same analyser. A single trace cannot identify every possible internal flow."
    ],
    [
      "Predict the mean",
      "Mix 90% at 8 min with 10% at 0.5 min.",
      "The infinite-record mean is 7.25 min."
    ],
    [
      "Integrate the pulse",
      "Record the reference pulse and inspect the area.",
      "The area is about 0.99991. The finite grid contributes integration error."
    ],
    [
      "Inspect early times",
      "Compare the first two minutes with the rest.",
      "The reference fast density starts at 2 per minute. Its 10% share contributes 0.2 per minute, while the three-stage bank starts at zero."
    ],
    [
      "Remove the bypass",
      "Under Scenario, choose No bypass. Confirm FT-603 reads 0 L/min. Predict the mean, then integrate.",
      "It tends to 8 min. The main bank alone has a variance of 64/3 min²."
    ],
    [
      "Test a rival explanation",
      "Select Single tank. Locate the maximum.",
      "The maximum occurs at zero despite zero bypass. Early response alone is insufficient."
    ],
    [
      "Vary the stage count",
      "Choose Scenario → No bypass. Compare two stages with six.",
      "The ideal variance is the mean squared divided by the number of stages."
    ],
    [
      "Increase fast flow",
      "Select Large fast path and compare the mean.",
      "At 30% fast flow the mean is 5.75 min."
    ],
    [
      "Truncate the record",
      "Run Long tail and compare the two integration windows.",
      "Late tracer has a disproportionate effect on moments. Normalisation alone cannot restore it."
    ],
    [
      "Test a baseline shift",
      "Use Noisy baseline. Change only the detector zero.",
      "A constant offset adds area in proportion to duration. Late times amplify its effect on variance."
    ],
    [
      "Change the valve setpoints",
      "In Valve experiment, reduce bypass flow to zero. Compare the mean with Dead volume and Poor stage separation.",
      "The closed bypass removes the fast contribution. Inactive volume shortens the mean. Fewer independent mixing zones broaden the main response."
    ],
    [
      "Defend the diagnosis",
      "Use Challenge and propose an inlet check.",
      "Measure the input pulse and detector baseline before assigning a fast fraction."
    ]
  ]
},
 "22": {
  "tag": "DY-602",
  "name": "Interacting liquid tanks",
  "action": "Fit and test step response",
  "unit": "cm",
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
    "Inlet step",
    1,
    8,
    0.5,
    4,
    "L/min"
   ],
   [
    "Static gain",
    0.5,
    3,
    0.1,
    2,
    "cm/(L/min)"
   ],
   [
    "Base time",
    5,
    35,
    1,
    15,
    "s"
   ],
   [
    "Known delay",
    0,
    30,
    1,
    10,
    "s"
   ],
   [
    "Level zero",
    -0.5,
    0.5,
    0.01,
    0,
    "cm"
   ],
   [
    "Level σ",
    0,
    0.2,
    0.01,
    0,
    "cm"
   ]
  ],
  "hidden": [
   2,
   3,
   5
  ],
  "cases": [
   "Reference step",
   "No delay",
   "Slow tanks",
   "Small step",
   "Level offset",
   "Noisy level"
  ],
  "presets": [
   {},
   {
    "4": 0
   },
   {
    "3": 35,
    "4": 30
   },
   {
    "1": 1
   },
   {
    "5": 0.3
   },
   {
    "6": 0.12
   }
  ],
  "note": "Record 301 samples per trace at 1 s intervals. A second step of 2 L/min, or 6 L/min for training steps below 4 L/min, tests the fitted model. Levels are changes relative to the initial steady state.",
  "prompt": "Trace the inlet step and the interconnecting resistance. Only the second vessel has an external outlet.",
  "parts": [
   [
    "FT-602",
    "Inlet flow transmitter",
    "The commanded inlet change is imposed after a known transport delay. The model starts at zero deviation.",
    "Where does time zero occur?"
   ],
   [
    "TK-602A",
    "Upstream tank",
    "The upstream level rises first. The difference between the two levels drives the connecting flow.",
    "Can an outlet restriction also raise the first level?"
   ],
   [
    "TK-602B",
    "Downstream tank",
    "The outlet resistance equals the interconnecting resistance. Equal tank areas do not imply identical response times.",
    "Why is the initial downstream slope zero?"
   ],
   [
    "LT-602A",
    "Upstream level transmitter",
    "This ideal channel reports the first level change. At steady state it reaches twice the downstream rise.",
    "Which flow establishes the level difference?"
   ],
   [
    "LT-602B",
    "Downstream level transmitter",
    "This channel has adjustable zero and scatter. Fit a single pole to this indication and reserve a second amplitude for testing.",
    "Does a late match establish the correct order?"
   ]
  ],
  "tasks": [
   [
    "Trace the step",
    "Find both resistances and the two transmitters.",
    "Tank A feeds tank B through a resistance. Only tank B discharges outside the boundary."
   ],
   [
    "Check the delay",
    "Compare 9, 10 and 11 s at the default settings.",
    "Both rises are zero through 10 s. The first tank responds faster immediately afterward."
   ],
   [
    "Estimate steady levels",
    "Run the reference test and compare final rises.",
    "They approach 16 and 8 cm. Final head differences support the same flow deviation."
   ],
   [
    "Find the poles",
    "Use a base time of 15 s and evaluate both characteristic times.",
    "The slow and fast times are 39.27 and 5.73 s. Their sum is 45 s."
   ],
   [
    "Fit a single pole",
    "Read the interpolated 63.2% time and subtract the delay.",
    "The crossing is near 55.41 s. The fitted time is about 45.41 s."
   ],
   [
    "Test a new amplitude",
    "Compare the early test errors against the late errors.",
    "The single pole initially rises too quickly. The true second level starts with zero slope."
   ],
   [
    "Remove the delay",
    "Select No delay and repeat the estimation.",
    "The response begins earlier. The internal poles are unchanged."
   ],
   [
    "Check settling",
    "Run Slow tanks. Compare the final value with the steady limit.",
    "The last sample understates the true gain when the slow mode has not settled."
   ],
   [
    "Reduce the signal",
    "Select Small step and add 0.12 cm scatter.",
    "The same absolute measurement error takes up more of the final change."
   ],
   [
    "Challenge the zero",
    "Use Level offset and inspect the pre-step values.",
    "A nonzero pre-step indication biases an estimator that assumes zero initial change."
   ],
   [
    "Repeat the fit",
    "Use Noisy level at three seeds.",
    "First crossings and single final readings vary. Estimate both using a longer record or filtered data."
   ],
   [
    "Specify validation",
    "In Challenge state what would justify a second pole.",
    "Persistent signed early errors at a withheld step support testing a higher-order model."
   ]
  ]
 },
 "23": {
  "tag": "MB-603",
  "name": "Pilot mass balance",
  "action": "Collect 25 balance checks",
  "unit": "kg/h",
  "controls": [
   [
    "Feed target",
    50,
    200,
    5,
    100,
    "kg/h"
   ],
   [
    "Split to A",
    0.2,
    0.8,
    0.05,
    0.6,
    ""
   ],
   [
    "A zero",
    -8,
    8,
    0.5,
    3,
    "kg/h"
   ],
   [
    "Feed uncertainty",
    0.5,
    4,
    0.5,
    2,
    "kg/h"
   ],
   [
    "Each outlet u",
    0.5,
    3,
    0.5,
    1,
    "kg/h"
   ],
   [
    "Recorder drift",
    -0.5,
    0.5,
    0.05,
    0,
    "kg/h per trial"
   ],
   [
    "Channel scatter",
    0,
    1,
    1,
    0,
    "",
    [
     "Off",
     "At stated u"
    ]
   ]
  ],
  "hidden": [
   2,
   5
  ],
  "cases": [
   "Reference offset",
   "Balanced",
   "Uncertain feed",
   "Outlet fault",
   "Recorder drift",
   "Random scatter"
  ],
  "presets": [
   {},
   {
    "2": 0
   },
   {
    "3": 4
   },
   {
    "2": 7
   },
   {
    "2": 0,
    "5": 0.25
   },
   {
    "2": 0,
    "6": 1
   }
  ],
  "note": "Collect 25 trials one recorder second apart. Channel scatter uses the stated independent standard uncertainties when enabled. Those uncertainties always determine the reconciliation weights. The recorder drift applies only to the separate balance display.",
  "prompt": "Follow the feed to both outlets. Recompute closure from the three raw transmitters before consulting the recorder.",
  "parts": [
   [
    "FT-603F",
    "Feed transmitter",
    "The feed enters the steady splitter. Its correction is proportional to the feed variance and opposite in sign to the residual.",
    "Why is the largest correction not a fault diagnosis?"
   ],
   [
    "SP-603",
    "Flow splitter",
    "A fraction of the feed exits through A. The remainder leaves through B. Accumulation and material loss are zero by assumption.",
    "How would an unsteady inventory change the balance?"
   ],
   [
    "FT-603A",
    "Outlet A transmitter",
    "The selected zero shift affects the A reading. The adjustment uses the observed residual, without assuming a known bad meter.",
    "How could a reference collection test this channel?"
   ],
   [
    "FT-603B",
    "Outlet B transmitter",
    "The two outlet channels have equal stated uncertainties and independent scatter. Their balance corrections are equal.",
    "How would correlated uncertainty change the weights?"
   ],
   [
    "DAQ-603",
    "Balance recorder",
    "The display repeats the component residual plus a possible recorder drift. Its indication is excluded from the weighted correction.",
    "Which comparison reveals recorder drift?"
   ]
  ],
  "tasks": [
   [
    "Draw the boundary",
    "Label one inlet and two outlets with signs.",
    "Feed enters positively. Both outlet terms are subtracted."
   ],
   [
    "Calculate closure",
    "Read the three raw values in the reference case.",
    "100 − 63 − 40 gives −3 kg/h."
   ],
   [
    "Scale the residual",
    "Combine the three variances.",
    "The combined uncertainty is √6 kg/h. The standardized residual is about −1.225."
   ],
   [
    "Reconcile the feed",
    "Find the adjustment and add it to the reading.",
    "The feed changes by +2 kg/h to 102 kg/h."
   ],
   [
    "Check both outlets",
    "Add the outlet corrections and check closure.",
    "62.5 and 39.5 kg/h sum to 102 kg/h."
   ],
   [
    "Test the null",
    "Select Balanced with scatter off.",
    "All corrections vanish. Exact arithmetic closure alone cannot rule out cancelling biases."
   ],
   [
    "Change the weights",
    "Use Uncertain feed and inspect the adjustment shares.",
    "The feed absorbs 16/18 of the imbalance magnitude because its variance dominates."
   ],
   [
    "Screen a large offset",
    "Use Outlet fault. Compare the absolute standardized residual with 2.",
    "The magnitude exceeds 2. A single constraint cannot isolate a faulty transmitter."
   ],
   [
    "Separate drift",
    "Run Recorder drift and compare trial 25 with trial 1.",
    "The separate display gains 6 kg/h. Raw component closure stays at zero."
   ],
   [
    "Repeat with scatter",
    "Run Random scatter. Change the seed.",
    "The individual corrections vary. A screening threshold may occasionally be crossed without a bias."
   ],
   [
    "Question the boundary",
    "Explain a residual during tank filling.",
    "Positive feed minus outlets can represent accumulation. Reconcile only after modelling the inventory."
   ],
   [
    "Recommend a check",
    "In Challenge choose an independent measurement.",
    "Check a component against a timed collection and compare raw closure with the recorder trend."
   ]
  ]
 },
 "24": {
  "tag": "L-701",
  "name": "L-701 thermal loop",
  "action": "Run eight paired tests",
  "unit": "kW",
  "controls": [
   [
    "Pump speed",
    1800,
    3000,
    100,
    2400,
    "rpm"
   ],
   [
    "Hot inlet",
    50,
    80,
    1,
    70,
    "°C"
   ],
   [
    "Cold inlet",
    10,
    25,
    1,
    20,
    "°C"
   ],
   [
    "Path",
    1,
    2,
    1,
    1,
    "",
    [
     "E-701 · Double pipe",
     "E-702 · Plate"
    ]
   ],
   [
    "Resistance index",
    1,
    3,
    0.1,
    1,
    ""
   ],
   [
    "E-701 UA factor",
    0.4,
    1.2,
    0.01,
    1,
    ""
   ],
   [
    "FT-701 bias",
    -15,
    15,
    1,
    0,
    "%"
   ],
   [
    "Duty σ",
    0,
    0.5,
    0.01,
    0,
    "kW"
   ]
  ],
  "hidden": [
   5,
   6,
   7
  ],
  "cases": [
   "Commissioning",
   "Reduced conductance",
   "Flow indication error",
   "High resistance",
   "Borderline duty",
   "Duty scatter"
  ],
  "presets": [
   {},
   {
    "5": 0.66
   },
   {
    "6": 12
   },
   {
    "4": 2
   },
   {
    "5": 0.78
   },
   {
    "7": 0.2
   }
  ],
  "note": "The guided matrix pairs E-701 and E-702 at 2400, 1800, 3000 and 2400 rpm with your current inlet temperatures and resistance. Challenge allows eight individual tests. Every acquired test is recorded. See L701_Capstone in the student ZIP for the project brief and calibration history.",
  "prompt": "Follow the test liquid through the selected exchanger and the common packed return. The matched thermal utility is a separate circuit.",
  "parts": [
   [
    "TK-701",
    "Return tank",
    "The steady liquid inventory closes the loop after C-701 and the V-701 mixing volume. Conditioning holds the chosen inlet values.",
    "What would changing inventory invalidate?"
   ],
   [
    "P-701",
    "Circulation pump",
    "The intersection of the speed-dependent pump curve with the system resistance sets actual mass flow. Head is in metres.",
    "How does resistance change both flow and head?"
   ],
   [
    "FT-701",
    "Mass flow transmitter",
    "Compare the indication with the timed collection. The simulated reference reports actual flow. An indication error alone cannot change heat delivery.",
    "How would a shared bias appear on both paths?"
   ],
   [
    "E-701",
    "Double-pipe exchanger",
    "Commissioning conductance is 0.60 kW/K. The guarantee applies only at 2400 rpm, resistance 1 and 70/20 °C inlet temperatures.",
    "Which tests can support the 15 kW decision?"
   ],
   [
    "E-702",
    "Plate exchanger",
    "The comparison path has conductance 0.85 kW/K. It shares the hydraulic model and flow indication with E-701.",
    "Why compare each exchanger to its own baseline?"
   ]
  ],
  "tasks": [
   [
    "Define the guarantee",
    "Read the project brief and state all contract settings.",
    "E-701 at 2400 rpm, resistance 1 and 70/20 °C inlets must deliver at least 15 kW."
   ],
   [
    "Predict the pump point",
    "Calculate the commissioning flow and head.",
    "Expect 0.200 kg/s at 14 m. Verify both pump and system equations."
   ],
   [
    "Check heat delivery",
    "Use the commissioning capacity rate and conductance.",
    "The capacity rate is 0.836 kW/K. Delivered duty is 17.465 kW."
   ],
   [
    "Compare paths",
    "Run eight paired tests. Compare nominal duties at 2400 rpm.",
    "E-702 delivers about 21.074 kW. Its larger conductance makes the difference expected."
   ],
   [
    "Screen conductance",
    "Run Reduced conductance. Check both paths against history.",
    "E-701 falls to 13.436 kW at contract. E-702 retains its nominal response."
   ],
   [
    "Find indication error",
    "Use Flow indication error. Compare FT-701 with timed flow.",
    "The meter indicates 0.224 kg/s against 0.200 kg/s. Actual duty stays unchanged."
   ],
   [
    "Increase resistance",
    "Select High resistance and run the paired tests.",
    "Both flows fall. A test at resistance 2 cannot establish contractual acceptance."
   ],
   [
    "Apply the guard band",
    "Use Borderline duty with both inlet temperatures fixed.",
    "The interval spans the 15 kW threshold. Request additional evidence."
   ],
   [
    "Test repeatability",
    "Run Duty scatter at two seeds and compare matched points.",
    "Scatter changes each observation. The common uncertainty cannot be removed by averaging."
   ],
   [
    "Reserve a prediction",
    "Use a low speed pair to predict behaviour at high speed.",
    "Hold a pair back until the hypothesis is fixed. Test both duty and meter discrepancy."
   ],
   [
    "Plan eight tests",
    "Reserve at least two contract readings and a comparison path.",
    "Include a repeat, a diagnostic pair and an independent confirmation. Explain each setting."
   ],
   [
    "Defend a decision",
    "Run Challenge. Export the dossier before clearing observations.",
    "Apply the guard band only at the guarantee point. Report conflicting evidence and the next check."
   ]
  ]
 }
};

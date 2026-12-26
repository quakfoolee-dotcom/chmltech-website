"""Benchmark measurements read from Figs. 30 to 37 of NEA/CSNI/R(2011)5: T* = (T - 19)/17 at 1 mm from the wall, by angle from the top and by x/D.
Points hidden under other markers are left out. Reading error about 0.005 (mean) and 0.002 (RMS). Bars in the report: about 0.03 to 0.045 (mean), 0.005 (RMS)."""
MEAN = {0: {2: .594, 4: .527, 6: .543, 8: .473, 20: .422}, 90: {2: .108, 4: .373, 8: .438, 10: .437}, 180: {2: .005, 4: .077, 6: .256, 8: .290, 10: .323, 15: .351, 20: .378}, 270: {2: .090, 4: .324, 6: .387, 10: .407}}
RMS = {0: {2: .145, 4: .098, 6: .072, 8: .056, 20: .023}, 90: {2: .155, 4: .177, 8: .074, 10: .060}, 180: {2: .003, 4: .117, 6: .128, 8: .090, 10: .070, 15: .041, 20: .028}, 270: {2: .145, 4: .191, 6: .131, 10: .069}}

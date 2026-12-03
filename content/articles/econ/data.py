"""Every published figure in the Canada SME outlook series, with the key of the source it comes from (ecommon.SOURCES).
Data as of 3 December 2026. Change a number here, then rebuild with content/articles/econ_articles.py.
"""
AS_OF = "3 December 2026"

# Real GDP, annualized quarterly growth (%), consistent sequence from the 30 November 2026 release (sc_gdp_t3)
GDP_Q = [("Q2 2025", -1.5), ("Q3 2025", 1.3), ("Q4 2025", -0.6), ("Q1 2026", 0.9), ("Q2 2026", 4.1), ("Q3 2026", 2.2)]
GDP_Q3_QOQ = 0.5          # % quarter on quarter (sc_gdp_q3)
GDP_SEP_MOM = -0.3        # % September month on month (sc_gdp_q3)
SAVING_RATE_Q3 = 3.0      # household saving rate, Q3 2026, % (sc_gdp_q3)
GOV_NONRES_INV = 7.9      # government investment in non-residential structures, Q3 % (sc_gdp_q3)
HH_SPEND_Q3 = 0.5         # household spending, Q3 % q/q (sc_gdp_q3)

# Annual-average real GDP forecasts (%), with vintage and source key
FORECASTS = [("Bank of Canada", "Oct 2026", 1.0, 2.0, "boc_proj"),
             ("Budget private-sector survey", "Sep 2026", 1.0, 1.7, "fin_anx1"),
             ("IMF (Budget Table A1.1)", "Oct 2026", 1.1, 1.7, "fin_anx1"),
             ("PBO (Budget Table A1.1)", "Oct 2026", 0.9, 1.5, "fin_anx1"),
             ("OECD interim outlook", "Sep 2026", 0.9, 1.3, "oecd_sep")]
FIN_SCEN_2027 = (1.0, 1.7, 2.0)   # Finance Canada 2027: supply-disruption scenario, baseline, stronger investment (fin_anx1)
BOC_CPI_2027 = (3.1, 2.6)         # Bank of Canada 2027 CPI: annual average, Q4 year over year (boc_proj)
BUDGET_CPI_2027 = 2.2             # Budget survey 2027 CPI, annual average (fin_anx1)

# Prices, October 2026, % year over year (sc_cpi)
CPI = [("All items", 3.1), ("Excluding energy", 2.0), ("Excluding food and energy", 1.8), ("Food from stores", 2.0), ("Gasoline", 30.9)]
CPI_MOM = 0.2
GAS_MOM = -2.5

# Policy rate (boc_rate)
RATE = 2.50
RATE_PREV = 2.25
RATE_NEXT = "9 December 2026"
MPR_NEXT = "27 January 2027"

# Labour market, October 2026 (sc_lfs)
UNEMP = 6.7
EMP_CHG = -4700
EMP_RATE = 60.5
WAGE_YY = 2.2
WAGE_LEVEL = 37.89
SELF_EMP_YY = 52000

# Population, year to 1 July 2026 (sc_pop)
POP = 41798407
POP_GROWTH = 189425
POP_PCT = 0.5
POP_PCT_PREV = 1.1
POP_PCT_PEAK = 2.8
NPR_CHG = -154614
NPR_SHARE = 6.7

# Government budget balances, fiscal 2026-27, $ billions (negative = deficit), with release date and source key
FISCAL = [("Federal government", -62.3, "Budget 2026, 5 Nov", "fin_anx1"),
          ("Ontario", -16.9, "Fall statement, 29 Oct", "on_fes"),
          ("British Columbia", -13.8, "First quarterly report, 14 Sep", "bc_q1"),
          ("Quebec", -8.6, "Budget, 18 Mar (fall update pending)", "qc_rbc"),
          ("Alberta", 8.5, "Second-quarter update, 26 Nov", "ab_q2")]
ON_SPRING = -13.8
AB_SPRING = -9.4
AB_Q1 = 2.0
QC_BEFORE_GF = -6.3
BC_SPRING = -13.3
FED_SPRING_GAP = 3.0       # 2026-27 federal deficit is about $3B lower than projected in the spring (fin_anx1)

# CFIB Business Barometer, November 2026 (cfib_nov)
CFIB_12M = 57.3
CFIB_12M_CHG = 6.4
CFIB_3M = 45.9
CFIB_PRICE_PLANS = 2.9
CFIB_HIRE = 12
CFIB_LAYOFF = 14
CFIB_N = 565

# SMEs (ised_kss)
SME_COUNT = "1.1 million"    # employer enterprises with 1-499 paid employees, December 2024

# ---------- Part 6: 2027 outlook ----------
BOC_INV_2027_28 = 4      # business investment growth, % a year on average 2027-28 (boc_outlook)
BOC_RES_2027_28 = 1      # residential investment, under 1% a year on average (boc_outlook)
REMISSION_TO = "30 June 2028"   # horizontal remission extended (fin_tariff)
CEBA_DUE = "31 December 2026"   # eligible CEBA term loans: principal due, 5% interest since 19 Jan 2024 (ceba)
CEBA_OUTSTANDING = 7.21         # $ billions, gross outstanding at 31 March 2026 (Public Accounts)
FUEL_HALF = "1 February 2027"   # federal fuel excise back at 50% (fuel)
FUEL_FULL = "1 April 2027"
LIFT_ENVELOPE = 500             # $ millions; loans $25,000 to $5 million (bdc_lift)

"""Single source of numbers for the Working Capital series.
Conventions: 365-day year; DSO on revenue; DIO and DPO on cost of goods sold (COGS);
balances are year-end; values chosen so the day counts are round.
"""
DAYS = 365
COST_OF_FUNDS = 0.08      # planning assumption, reader can change in calculators
CARRY_RATE = 0.25         # inventory carrying cost planning assumption (incl. cost of funds)


def company(name, short, kind, revenue, gm, dso, dio, dpo, dso_t, dio_t, dpo_t):
    cogs = revenue * (1 - gm)
    rev_day = revenue / DAYS
    cogs_day = cogs / DAYS
    c = dict(name=name, short=short, kind=kind, revenue=revenue, gm=gm, cogs=cogs,
             gp=revenue - cogs, rev_day=rev_day, cogs_day=cogs_day,
             dso=dso, dio=dio, dpo=dpo, dso_t=dso_t, dio_t=dio_t, dpo_t=dpo_t)
    c['ar'] = rev_day * dso
    c['inv'] = cogs_day * dio
    c['ap'] = cogs_day * dpo
    c['owc'] = c['ar'] + c['inv'] - c['ap']
    c['owc_pct'] = c['owc'] / revenue
    c['ccc'] = dso + dio - dpo
    c['ar_t'] = rev_day * dso_t
    c['inv_t'] = cogs_day * dio_t
    c['ap_t'] = cogs_day * dpo_t
    c['owc_t'] = c['ar_t'] + c['inv_t'] - c['ap_t']
    c['owc_pct_t'] = c['owc_t'] / revenue
    c['ccc_t'] = dso_t + dio_t - dpo_t
    c['rel_dso'] = (dso - dso_t) * rev_day
    c['rel_dio'] = (dio - dio_t) * cogs_day
    c['rel_dpo'] = (dpo_t - dpo) * cogs_day
    c['rel_total'] = c['rel_dso'] + c['rel_dio'] + c['rel_dpo']
    c['turns'] = DAYS / dio
    c['turns_t'] = DAYS / dio_t
    c['gmroi'] = c['gp'] / c['inv']
    c['gmroi_t'] = c['gp'] / c['inv_t']
    c['carry'] = c['inv'] * CARRY_RATE
    c['carry_save'] = c['rel_dio'] * CARRY_RATE
    c['int_dso'] = c['rel_dso'] * COST_OF_FUNDS
    c['int_dpo'] = c['rel_dpo'] * COST_OF_FUNDS
    c['int_total'] = c['rel_total'] * COST_OF_FUNDS
    # growth: 20% revenue growth at constant days
    c['growth_cash'] = c['owc'] * 0.20
    return c


MFR = company('Fraser Precision Fabricators', 'Fraser Precision', 'manufacturer',
              10_000_000, 0.35, 60, 90, 45, 48, 70, 50)
DIST = company('Pacific Harbour Supply', 'Pacific Harbour', 'distributor',
               20_000_000, 0.25, 45, 60, 40, 38, 48, 45)

# Manufacturer inventory split by stage (days of COGS)
MFR_INV_SPLIT = [('Raw material', 40, 30), ('Work in progress', 20, 16), ('Finished goods', 30, 24)]
assert sum(s[1] for s in MFR_INV_SPLIT) == MFR['dio']
assert sum(s[2] for s in MFR_INV_SPLIT) == MFR['dio_t']

# Manufacturer receivables aging (share of AR) on net 30 terms
MFR_AGING = [('Not yet due', 0.50), ('1–30 days past due', 0.28), ('31–60 days past due', 0.14),
             ('61–90 days past due', 0.05), ('Over 90 days', 0.03)]
assert abs(sum(a[1] for a in MFR_AGING) - 1) < 1e-9

# Early payment discount example for the distributor
DISC = dict(d=0.02, disc_days=10, net_days=30, share=0.40)


def ear(d, disc_days, net_days):
    """Simple annualized cost of skipping a discount."""
    return d / (1 - d) * DAYS / (net_days - disc_days)


DISC['ear'] = ear(DISC['d'], DISC['disc_days'], DISC['net_days'])
DISC['purch'] = DIST['cogs'] * DISC['share']
DISC['saving'] = DISC['purch'] * DISC['d']
DISC['extra_cash'] = DISC['purch'] / DAYS * (DISC['net_days'] - DISC['disc_days'])
DISC['funding_cost'] = DISC['extra_cash'] * COST_OF_FUNDS
DISC['net'] = DISC['saving'] - DISC['funding_cost']


def M(x, dp=2):
    return f"${x/1e6:,.{dp}f}M"


def K(x):
    return f"${round(x/1000):,}k"


def D(x):
    return f"${round(x):,}"


if __name__ == '__main__':
    for c in (MFR, DIST):
        print(c['name'])
        for k, v in c.items():
            if isinstance(v, float):
                print(f"  {k:12s} {v:,.3f}")
    print(DISC)
    print('1/10 net 30', ear(0.01, 10, 30), '2/10 net 60', ear(0.02, 10, 60), '2/10 net 45', ear(.02, 10, 45))

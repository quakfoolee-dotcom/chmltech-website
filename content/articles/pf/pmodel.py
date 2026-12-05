"""Single source of numbers for the Profitability series.
Same two companies as the Working capital series (revenue $10M / $20M, gross margin 35% / 25%).
All figures in dollars; 'this year' is the year used in the Working capital series.
"""


def company(name, short, kind, staff, rev, rev_py, gm_py, cogs_lines, opex_lines, var_lines, da, interest,
            norm, capex, owc_pct, bridge_pts, price_growth, cust):
    c = dict(name=name, short=short, kind=kind, staff=staff, rev=rev, rev_py=rev_py, gm_py=gm_py,
             cogs_lines=cogs_lines, opex_lines=opex_lines, var_lines=var_lines, da=da, interest=interest,
             norm=norm, capex=capex, owc_pct=owc_pct, bridge_pts=bridge_pts, price_growth=price_growth, cust=cust)
    c['cogs'] = sum(v for _, v in cogs_lines)
    c['gp'] = rev - c['cogs']
    c['gm'] = c['gp'] / rev
    c['opex'] = sum(v for _, v in opex_lines)
    c['opex_pct'] = c['opex'] / rev
    c['ebitda'] = c['gp'] - c['opex']
    c['ebitda_m'] = c['ebitda'] / rev
    c['ebit'] = c['ebitda'] - da
    c['ebt'] = c['ebit'] - interest
    c['norm_total'] = sum(v for _, v in norm)
    c['adj_ebitda'] = c['ebitda'] + c['norm_total']
    c['adj_m'] = c['adj_ebitda'] / rev
    # variable / fixed
    c['var'] = sum(v for _, v in var_lines)
    c['var_pct'] = c['var'] / rev
    c['cm'] = rev - c['var']
    c['cm_pct'] = c['cm'] / rev
    c['fixed'] = c['cm'] - c['ebitda']
    c['be'] = c['fixed'] / c['cm_pct']
    c['mos'] = (rev - c['be']) / rev
    c['be_pt'] = (c['fixed'] + da + interest) / c['cm_pct']          # pre-tax break-even (covers depreciation and interest)
    c['mos_pt'] = (rev - c['be_pt']) / rev
    c['dol'] = c['cm'] / c['ebitda']
    c['up10'] = c['ebitda'] + 0.10 * c['cm']
    c['dn10'] = c['ebitda'] - 0.10 * c['cm']
    # prior year and growth
    c['gp_py'] = rev_py * gm_py
    c['growth'] = rev / rev_py - 1
    c['real_growth'] = (1 + c['growth']) / (1 + price_growth) - 1
    # gross margin bridge (volume at old margin, rate split into named points)
    c['b_vol'] = (rev / (1 + price_growth) - rev_py) * gm_py        # real volume at last year's margin
    c['b_price'] = rev - rev / (1 + price_growth)                    # price increases drop straight to gross profit
    c['b_rest'] = c['gp'] - c['gp_py'] - c['b_vol'] - c['b_price']   # mix, cost and labour together
    fixed_items = [(lab, v) for lab, v in bridge_pts if v is not None]
    rem_lab = [lab for lab, v in bridge_pts if v is None][0]
    c['b_items'] = fixed_items + [(rem_lab, c['b_rest'] - sum(v for _, v in fixed_items))]
    c['b_rate'] = rev * (c['gm'] - gm_py)
    assert abs(c['b_vol'] + c['b_price'] + sum(v for _, v in c['b_items']) - (c['gp'] - c['gp_py'])) < 1e-6
    # per employee
    c['rev_emp'] = rev / staff
    c['gp_emp'] = c['gp'] / staff
    # cash bridge
    c['d_owc'] = (rev - rev_py) * owc_pct
    c['cash_left'] = c['ebitda'] - capex - c['d_owc'] - interest
    return c


M_ = 1e6
FRASER = company(
    'Fraser Precision Fabricators', 'Fraser Precision', 'manufacturer', 40,
    10.0 * M_, 9.4 * M_, 0.37,
    [('Materials (steel, hardware, coatings)', 3.6 * M_), ('Direct labour', 1.8 * M_),
     ('Manufacturing overhead (excluding depreciation)', 1.1 * M_)],
    [('Selling and marketing (incl. commissions)', 0.8 * M_), ('General and administration (incl. owner pay)', 1.9 * M_)],
    [('Materials', 3.6 * M_), ('Variable overhead (consumables, power, subcontract)', 0.4 * M_), ('Sales commissions', 0.2 * M_)],
    0.30 * M_, 0.15 * M_,
    [('Owner pay above a market salary for the role ($400k paid vs $250k)', 0.15 * M_),
     ('One-off legal settlement with a former customer', 0.10 * M_),
     ("Rent on the owner's building below market ($150k paid vs $200k)", -0.05 * M_)],
    0.35 * M_, 0.2445,
    [('Job mix (more low-margin structural work)', -0.05 * M_), ('Steel cost increases not passed through', None),
     ('Labour: overtime and rework', -0.10 * M_)],
    0.010,
    dict(top1=0.22, top5=0.55, repeat=0.40, customers=60, win=0.28))

PACIFIC = company(
    'Pacific Harbour Supply', 'Pacific Harbour', 'distributor', 25,
    20.0 * M_, 18.5 * M_, 0.255,
    [('Purchased goods (incl. inbound freight)', 15.0 * M_)],
    [('Warehouse and delivery', 1.4 * M_), ('Sales (incl. commissions)', 1.3 * M_), ('General and administration (incl. owner pay)', 1.3 * M_)],
    [('Purchased goods', 15.0 * M_), ('Outbound freight and packaging', 0.6 * M_), ('Sales commissions', 0.4 * M_)],
    0.15 * M_, 0.20 * M_,
    [('Owner pay above a market salary for the role ($300k paid vs $250k)', 0.05 * M_),
     ('One-off ERP implementation consulting', 0.12 * M_),
     ('Family member on payroll who does not work in the business', 0.08 * M_)],
    0.15 * M_, 0.1644,
    [('Customer and product mix (more commodity fasteners to large accounts)', -0.10 * M_),
     ('Supplier cost increases', None)],
    0.025,
    dict(top1=0.06, top10=0.28, repeat=0.70, customers=1400, accounts=0.85))

MULT = 5.0   # illustrative EBITDA multiple for the valuation example (not a benchmark)


def M(x, dp=2):
    return f"${x/1e6:,.{dp}f}M"


def K(x):
    s = '−' if x < 0 else ''
    return f"{s}${int(abs(x)/1000 + 0.5):,}k"


def P(x, dp=1):
    return f"{x*100:.{dp}f}%"


def disc_vol(d, cm):
    """Extra volume needed to keep contribution unchanged after a price cut d, given contribution margin cm."""
    return d / (cm - d)


if __name__ == '__main__':
    for c in (FRASER, PACIFIC):
        print(c['name'])
        for k in ['cogs', 'gp', 'gm', 'opex', 'opex_pct', 'ebitda', 'ebitda_m', 'ebit', 'ebt', 'norm_total', 'adj_ebitda', 'adj_m',
                  'var', 'var_pct', 'cm', 'cm_pct', 'fixed', 'be', 'mos', 'dol', 'up10', 'dn10', 'gp_py', 'growth', 'real_growth',
                  'b_vol', 'b_rate', 'rev_emp', 'gp_emp', 'd_owc', 'cash_left']:
            print(f"  {k:12s} {c[k]:,.4f}")
        print('  vol', c['b_vol'], 'price', c['b_price'], 'rest', c['b_rest'], 'bridge', c['b_items'], 'be_pt', c['be_pt'], c['mos_pt'])
        print('  disc 5%', disc_vol(.05, c['cm_pct']), 'disc 10%', disc_vol(.10, c['cm_pct']))

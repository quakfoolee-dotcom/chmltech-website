"""Liquid control valve check: flow, choked pressure drop and cavitation regime (Python 3, standard library only).
Chmltech Online Journal, Vol. 106, Issue 34 (appendix). IEC 60534-2-1 liquid sizing without fittings, with the
incipient cavitation ratio x_Fz of IEC 60534-8-4. Pressures absolute, kPa; flow m3/h; Kv in m3/h at 1 bar.

Edit the inputs below, or call check() from your own script."""
import math


def FF(pv, pc=22064.0):
    """Liquid critical pressure ratio factor (pressures in kPa); pc defaults to water."""
    return 0.96 - 0.28 * math.sqrt(pv / pc)


def check(Kv, FL, xFz, p1, p2, pv, rho=998.2, pc=22064.0):
    """Returns a dict: flow, the pressure drop that sets it, the choked and incipient pressure drops, and the regime."""
    dp = p1 - p2
    dp_choked = FL ** 2 * (p1 - FF(pv, pc) * pv)        # IEC 60534-2-1: no more flow beyond this pressure drop
    dp_incipient = xFz * (p1 - pv)                      # IEC 60534-8-4: cavitation starts beyond this pressure drop
    dp_sizing = min(dp, dp_choked)
    q = Kv * math.sqrt(dp_sizing / 100.0 / (rho / 999.1))   # m3/h; kPa -> bar
    if dp <= dp_incipient: regime = "no cavitation expected"
    elif dp < dp_choked: regime = "cavitating, flow not choked: check noise, damage and trim material"
    else: regime = "choked: flow will not rise with more pressure drop; flashing if p2 < pv"
    return dict(q_m3h=q, dp_kPa=dp, dp_choked_kPa=dp_choked, dp_incipient_kPa=dp_incipient,
                sigma=(p1 - pv) / dp if dp > 0 else float("inf"), regime=regime)


if __name__ == "__main__":
    # Example: the globe valve trim of the paper at full lift, water at 20 degC, 500 kPa(a) upstream.
    # Kv, FL and xFz: replace with the valve maker's values for your valve. The example is the trim of this paper at full
    # lift, both from the matched-scheme cavitating runs on the coarse mesh (Kv 34.9 m3/h, FL 0.89), so they belong together;
    # xFz = 0.30 is a typical globe-valve value, because steady CFD cannot give it.
    Kv, FL, xFz = 34.9, 0.89, 0.30
    p1, pv = 500.0, 2.339
    for p2 in (400.0, 300.0, 200.0, 100.0, 30.0):
        r = check(Kv, FL, xFz, p1, p2, pv)
        print(f"p2 {p2:5.0f} kPa: Q {r['q_m3h']:6.1f} m3/h, sigma {r['sigma']:5.2f}, choked beyond {r['dp_choked_kPa']:.0f} kPa, "
              f"cavitation beyond {r['dp_incipient_kPa']:.0f} kPa -> {r['regime']}")

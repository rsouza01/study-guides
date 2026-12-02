"""PB-04 / PB-05: thermal history and LCDM background."""
import numpy as np
from pbhsurv import consts as C, cosmo, gstar


def test_gstar_plateaus():
    gr, gs = gstar.g_star(1e4)
    assert np.isclose(gr, 106.75, atol=0.05) and np.isclose(gs, 106.75, atol=0.05)
    gr, gs = gstar.g_star(1e-9)
    assert np.isclose(gr, 3.363, atol=0.02) and np.isclose(gs, 3.909, atol=0.02)
    gr, _ = gstar.g_star(5e-3)
    assert np.isclose(gr, 10.75, atol=0.05)


def test_background_cosmic_times():
    B = cosmo.Background()
    assert np.isclose(B.t0, 4.3534e17, rtol=2e-4)
    assert np.isclose(B.t_of_a(1 / (1 + C.zeq)), 1.6049e12, rtol=2e-3)
    assert np.isclose(B.t_of_a((C.Om / C.OL) ** (1 / 3)), 3.2514e17, rtol=2e-3)


def test_Mc_today_and_scalings():
    B = cosmo.Background()
    assert np.isclose(B.Mc(B.t0), 4.5016e25, rtol=1e-4)
    # radiation era (g* constant): Mc ~ t^(1/2); matter era: t^(2/3)
    assert np.isclose(B.Mc(1e-20) / B.Mc(1e-22), 10.0, rtol=1e-2)
    r = B.Mc(1e9) / B.Mc(1e8)
    assert 10 ** 0.5 < r < 10 ** (2 / 3) + 0.05


def test_table2_Mc_column():
    """Mc(ti) of the draft's Table 2 (eta = 1), within 0.5 % outside the QCD epoch."""
    B = cosmo.Background()
    ref = {1e-32: 2.184, 1e-24: 2.184e4, 1e-12: 2.184e10, 1e6: 9.229e18, 1e9: 2.929e20, 1e12: 1.021e22}
    for ti, m in ref.items():
        assert np.isclose(B.Mc(ti), m, rtol=5e-3), ti


def test_radiation_formula_reproduces_paper_exactly():
    """Constant g* = 106.75: Table 2 (eta=1) to 4 digits; T(1 s, g*=10.75) = 9.9703e9 K."""
    from pbhsurv import bh
    assert np.isclose(cosmo.T_rad(1.0, 10.75), 9.9703e9, rtol=1e-4)
    assert np.isclose(bh.M_crit(cosmo.T_rad(1e-24, 106.75)), 2.184e4, rtol=3e-4)
    assert np.isclose(bh.M_crit(cosmo.T_rad(1e-32, 106.75)), 2.184, rtol=3e-4)

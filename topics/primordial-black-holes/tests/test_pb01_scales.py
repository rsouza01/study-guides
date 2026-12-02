"""PB-01 / PB-02 / PB-03: constants, Hawking law, absorption, critical mass."""
import numpy as np
from pbhsurv import consts as C, bh


def test_coefficients():
    assert np.isclose(C.A0, 3.96284e24, rtol=1e-5)
    assert np.isclose(C.lam0, 1.74892e-80, rtol=1e-5)


def test_hawking_temperature_and_lifetime():
    assert np.isclose(bh.T_bh(1e15), 1.2269e11, rtol=1e-4)
    assert np.isclose(bh.t_evap(1e15), 8.4115e19, rtol=1e-4)


def test_present_evaporation_mass():
    assert np.isclose(bh.M_present_evap(4.3553e17), 1.73001e14, rtol=1e-5)


def test_critical_mass_is_detailed_balance():
    T = 2.7255
    Mc = bh.M_crit(T)
    assert np.isclose(Mc, 4.50156e25, rtol=1e-5)
    assert np.isclose(bh.T_bh(Mc), T, rtol=1e-9)          # T_BH(Mc) = T_bath
    assert np.isclose(bh.mdot(Mc, T), 0.0, atol=1e-9 * C.A0 / Mc**2)


def test_ratio_abs_over_evap_is_fourth_power():
    T, M = 100.0, 0.7 * bh.M_crit(100.0)
    assert np.isclose(bh.mdot_abs(M, T) / abs(bh.mdot_evap(M)), 0.7**4, rtol=1e-12)


def test_hawking_trajectory_closed_form():
    Mi, ti = 2e14, 1e-20
    te = ti + bh.t_evap(Mi)
    assert np.isclose(bh.M_hawking(te, Mi, ti), 0.0, atol=1e-6 * Mi)
    t = 0.5 * te
    # d M / dt = -A/M^2 along the closed form (finite difference)
    h = 1e-6 * te
    d = (bh.M_hawking(t + h, Mi, ti) - bh.M_hawking(t - h, Mi, ti)) / (2 * h)
    assert np.isclose(d, bh.mdot_evap(bh.M_hawking(t, Mi, ti)), rtol=1e-6)

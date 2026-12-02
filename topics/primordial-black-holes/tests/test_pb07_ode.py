"""PB-07 / PB-08: ODE, absorption plateau, survival threshold, delay."""
import numpy as np
import pytest
from pbhsurv import consts as C, cosmo, bh, evolve, survival


@pytest.fixture(scope="module")
def B():
    return cosmo.Background()


def test_pure_hawking_limit(B):
    """With the bath switched off the ODE must reproduce Mi^3 - 3 A0 (t-ti)."""
    Mi, ti = 3e14, 1e-3
    r = evolve.evolve(ti, Mi, lambda t: 0.0 * t, 1e19)
    assert r["status"] == "evaporated"
    assert np.isclose(r["t_evap"], ti + bh.t_evap(Mi), rtol=1e-6)


def test_evaporates_slightly_later_with_bath(B):
    ti = 5.6234e-25
    Mi = bh.M_present_evap(B.t0, ti=ti)
    d, r = survival.delay(ti, Mi, B)
    assert r["status"] == "evaporated"
    assert 0.013 < d < 0.019                      # ~1.6 % of t0, ~222 Myr


def test_threshold_shift_early_and_late(B):
    Mp = bh.M_present_evap(B.t0)
    m = evolve.threshold_mass(5.6234e-25, B.T_K, B.t0, 0.3 * Mp, 3 * Mp)
    assert np.isclose(m / Mp - 1, -5.28e-3, atol=3e-4)
    m = evolve.threshold_mass(1e-12, B.T_K, B.t0, 0.3 * Mp, 3 * Mp)
    assert abs(m / Mp - 1) < 1e-6                 # late formation: pure Hawking threshold


def test_blowup_flag(B):
    r = evolve.evolve(1e-32, 1e14, B.T_K, B.t0)   # M >> M_H(ti): runaway absorption
    assert r["status"] == "blowup"


def test_instability_of_critical_mass(B):
    """M slightly above Mc(ti) at ti grows initially; slightly below it shrinks."""
    ti = 1e-3
    Mc = float(B.Mc(ti))
    for fac, sign in ((1.05, +1), (0.95, -1)):
        M = fac * Mc
        assert np.sign(bh.mdot(M, B.T_K(ti))) == sign

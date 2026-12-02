"""PB-06: horizon mass, critical collapse, Gaussian tail (Table 1, Table 3)."""
import numpy as np
from pbhsurv import initial as I


def test_horizon_mass():
    assert np.isclose(I.M_H(1.0), 4.03698e38, rtol=1e-5)


def test_beta():
    assert np.isclose(I.beta(0.07), 6.4404e-11, rtol=1e-3)
    assert np.isclose(I.beta(0.10), 3.3977e-6, rtol=1e-3)
    assert np.isclose(I.beta(0.14), 6.5385e-4, rtol=1e-3)


def test_quantiles_match_table1():
    t = 1e-24
    assert np.isclose(I.mass_quantile(0.50, 0.07, t), 2.269e14, rtol=1e-3)
    assert np.isclose(I.mass_quantile(0.05, 0.14, t), 1.437e14, rtol=1e-3)
    assert np.isclose(I.mass_quantile(0.95, 0.14, t), 5.997e14, rtol=1e-3)


def test_quantile_is_inverse_conditional_cdf():
    from scipy.stats import norm
    s, q = 0.10, 0.37
    d = I.delta_quantile(q, s)
    cdf = (norm.cdf(d / s) - norm.cdf(0.45 / s)) / norm.sf(0.45 / s)
    assert np.isclose(cdf, q, rtol=1e-9)


def test_conditional_mean():
    # E[Mi]/M_H at sigma = 0.07, 0.10, 0.14
    for s, v in ((0.07, 0.56940), (0.10, 0.72710), (0.14, 0.90822)):
        assert np.isclose(I.mass_mean(s, 1.0) / I.M_H(1.0), v, rtol=1e-4)

# PB-06 — Formation: horizon mass, critical collapse, Gaussian tail

**Why it matters:** this module generates the initial conditions (Tables 1 and 3). It is also where the draft has a loose end
(the constant K).

## Session 1 (model) and Session 2 (statistics, if you want to spend it)

### A. Read
- Draft, Section on initial data: eqs. for `M_H`, `Mi = K M_H (δ−δc)^γ`, the Gaussian assumption, Tables 1 and 3, and the appendix that mentions `ξ_M = K/8`
- Niemeyer & Jedamzik (1998), PRL 80, 5481 (critical collapse of radiation, scaling law and exponent) (locate)
- Evans & Coleman (1994), PRL 72, 1782 (γ ≈ 0.36 in radiation fluid) (locate)
- Carr, Kohri, Sendouda, Yokoyama (2010) for the β formalism and the relation between β and constraints (locate)
- Green & Kavanagh (2021), J. Phys. G 48, 043001, review of formation and constraints (locate)

### B. Do
1. **Horizon mass.** Show `M_H = c³t/G` from `r_H = ct` and `M = c²r/(2G)`, up to factors of 2: which definition does the draft use? Checkpoint: `M_H(1 s) = 4.03698e38 g` (4.03698e38 `t` g).
   Implement `initial.M_H`.
2. **Scaling law.** Implement `Mi = K M_H (δ−δc)^γ` with `K = 3.3, δc = 0.45, γ = 0.36`. Evaluate `Mi/M_H` for `δ − δc = 1e-6, 1e-3, 1e-2, 0.1`. Which δ gives `Mi = M_H`? Why do the *lightest* holes of a given formation time come from `δ → δc` (and why is there no lower bound on the mass at fixed ti in this law)?
3. **Tail probability.** For Gaussian δ of variance σ², `β = P(δ > δc) = ½ erfc(δc/(σ√2))`. Checkpoints: `β(0.07) = 6.4404e-11`, `β(0.10) = 3.3977e-6`, `β(0.14) = 6.5385e-4`. Use `scipy.stats.norm.sf`; show that `1 − norm.cdf` loses all digits for σ = 0.07 and why.
4. **Conditional quantiles.** Derive the quantile `δ_q` of δ conditioned on δ > δc: `P(δ > x | δ > δc) = sf(x/σ)/sf(δc/σ) = 1 − q`, hence `δ_q = σ·isf[(1−q)·sf(δc/σ)]`. Implement `delta_quantile`, `mass_quantile`.
   Checkpoints (ti = 1e-24 s): σ = 0.07, q = 0.5: `Mi = 2.269e14 g`; σ = 0.14, q = 0.05: `1.437e14 g`; q = 0.95: `5.997e14 g`. Reproduce *all nine* columns of Table 1 to ≤ 3e-4.
   Notice `Mi ∝ ti`: the whole table is one column rescaled.
5. **Conditional mean.** Implement `mass_mean` by quadrature in `x = δ/σ` and check `E[Mi]/M_H = 0.56940, 0.72710, 0.90822` for σ = 0.07, 0.10, 0.14. Why does the conditional mean sit between the median and the 95 % quantile?
6. **K inconsistency.** The main text uses `K = 3.3`; the appendix says `K ≃ 3` and `ξ_M = K/8`. Compute how the threshold ti for a given Mi shifts between K = 3 and 3.3 (10 %), and write the sentence you would put in the review.
7. **Which ti make 1.73e14 g?** For each σ and q = 0.5, find ti such that `Mi = 1.73e14 g`. (Medians land at ti ≈ 7.6e-25, 6.0e-25 and 4.8e-25 s for σ = 0.07, 0.10, 0.14.) Explain why these are the epochs where the absorption effect on the threshold is largest: it is > 0.1 % only for `ti ≲ 3e-24 s` (PB-08).

### Done when
- You can derive δ_q without notes and say why the sf form is needed.
- All nine columns of Table 1 reproduced; `pytest tests/test_pb06_initial.py` passes.

## Bibliography
- Draft initial-data section, Tables 1 and 3 ✓ (reproduced)
- Niemeyer & Jedamzik 1998 ✗; Evans & Coleman 1994 ✗; Carr et al. 2010 ✗; Green & Kavanagh 2021 ✗

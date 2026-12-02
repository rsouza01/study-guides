# PB-09 — Robustness scalings and validity parameters

**Why it matters:** the paper's robustness section turns "the model is a baseline" into a testable statement. You should be able to
predict in one line what each knob does.

## Session 1–2

### A. Read
- Draft, the robustness section: the scaling `Mc → (qA/qλ)^{1/4} Mc/qT`, the quasi-Schwarzschild small parameters `ε_H`, `ε_T`, `ε_M`, absorption-onset scenarios (`r_s H < 0.1` and `< 0.01`), greybody and species-resolved A, non-standard expansion histories, and Appendix C
- Locate the exact definitions of ε_H, ε_T, ε_M in the draft and copy them into your notes before coding

### B. Do
1. **Scalings.** Define `A = qA·A0`, `λ = qλ·λ0`, `T → qT·T`. Show `Mc → (qA/qλ)^{1/4} Mc/qT` and give the effect on threshold ratios. Implement `evolve(..., A=, lam=)` (already supported) and a `T_of_t` wrapper.
   Checkpoints at ti = 5.6234e-25 s (`threshold/M_pe − 1`): baseline −5.280e-3; `qT = 1.1`: −7.712e-3 (×1.46 = 1.1⁴); `qλ = 1.1`: −5.805e-3 (×1.10); `qA = 1.1`: −5.450e-3 (×1.032 = 1.1^{1/3}).
   Explain each ratio from the small-gain formula of PB-07 (gain ∝ λ T⁴ Mi ti, and `Mi ∝ A^{1/3}`).
2. **Absorption onset.** Switch the absorption on only when `r_g H < ε*`, with `H = 1/(2t)` and `M ≈ const`: `t_on = r_g/(2 ε* c)`. For `M = 1.73e14 g`: `t_on = 4.285e-24 s (ε* = 0.1)`, `4.285e-23 s (ε* = 0.01)`.
   Predict the threshold shift as `−0.528 % × ti/t_on` and check against the code: `−6.96e-4` and `−6.97e-5`. The effect is cut by 7.6 and 76; the paper should state that the effect at the benchmark ti is entirely a statement about whether absorption is allowed at `r_g H ≈ 1`.
3. **Validity parameters.** For `M = Mi` at ti = 5.6234e-25 s compute `r_g H/c` (≈ 0.76, since `Mi/M_H = 0.76`) and the thermal wavelength over r_g: `λ_th/r_g = ħc/(k_B T)/r_g ≈ 1e-9`. Which of the paper's ε parameters is large and which is small at the benchmark? Explain why the geometric-optics absorption is fine in one sense (r_g ≫ λ_th) but the "hole much smaller than the horizon" assumption is not.
4. **Non-standard expansion.** Replace the radiation-era `T(t)` by `T ∝ t^{-p}` with `p = 1/3, 1/2, 2/3` (matter-like or kination-like eras) and find how the threshold shift at the benchmark changes. Show first, analytically, that the gain integral `∫ T⁴ dt ∝ ∫ t^{−4p} dt` converges at late times only for `p > 1/4`, so that for those p the effect is fixed at formation, as in PB-07; and say what happens for `p < 1/4` (absorption never switches off).
5. **Species and greybody.** Replace `A0` by `A_eff(M) = A0 · f(M)` with a toy step `f = 1` for `M > 1e17`, `f = 24` near `1e14`. Show the baseline `M_pe` moves to ≈ 5e14 g. Then use the small-gain formula `ΔM/Mi ≈ Mi λ0 Ti⁴ ti`, which is ∝ `Mi/ti` at fixed g*, to predict how the shift at fixed `Mi/M_H` changes when `M_pe` is 2.9 times larger, and check with the code.

### Done when
- Each of the four robustness ratios in item 1 is explained from a formula, not a fit.
- You have written, for each ε parameter, its value at the benchmark and which regime it controls.
- `pytest tests` passes completely.

## Bibliography
- Draft robustness section and Appendix C ✓ (scalings reproduced numerically ✓); the exact ε definitions are in the draft: copy them
- MacGibbon & Webber (1990) ✗ for species-resolved A

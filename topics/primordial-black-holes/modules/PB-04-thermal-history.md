# PB-04 — Thermal history: g*(T), T(t), Mc(t)

**Why it matters:** `Mc(ti)` is in Table 2 and in every survival-map axis. Two natural ways of writing T(t) differ by ~0.2 %, and
the paper's tables use one of them. You should know which.

## Session 1 (derivation) and Session 2 (code)

### A. Read
- Kolb & Turner, The Early Universe, Chapter 3 (thermodynamics: ρ, s, g* and the relation between t and T) (locate sections)
- Husdal (2016), Galaxies 4, 78, "On effective degrees of freedom in the early universe", arXiv:1609.04979 (locate)
- Draft, eq. 3.16 and Table 2 (list of Mc(ti)) and the sentence defining g* used in the tables

### B. Do
1. **Derive T(t) in the radiation era.** Use `H² = 8πGρ/(3c²)`, `t = 1/(2H)`, `ρ = (π²/30) g* (k_B T)⁴/(ħc)³`. Show
   `T = [45ħ³c⁵/(16π³ G g* k_B⁴)]^{1/4} t^{-1/2}`. Checkpoint: `T(1 s, g*=10.75) = 9.9703e9 K`. Implement `cosmo.T_rad(t, g)`.
2. **Reproduce Table 2 (η = 1 column) with constant g*.** Use `Mc = (A0/λ0)^{1/4}/T_rad(t, g*)` with g* = 106.75 for `ti ≤ 1e-12 s`:
   `Mc(1e-32 s) = 2.184 g`, `Mc(1e-24 s) = 2.184e4 g`. Then invert Table 2 for the g* the paper implies at each ti
   (`g* = 106.75 (Mc_formula/Mc_paper)⁴`). You should get ≈106.7 for ti ≤ 1e-12 s, ≈91 at 1e-9 s, ≈70 at 1e-6 s, ≈15.6 at 1e-3 s, ≈10.8 at 1 s, ≈3.4 at 1e3 s.
   (Type the 31 rows of Table 2 from the draft into a CSV of your own; columns ti, η = 1e-2 … 1e2 masses.)
3. **Build g*(T).** Implement `gstar.g_star(T_GeV)` returning `(g*_ρ, g*_s)` from the Standard-Model content (photon, W, Z, Higgs, e, μ, τ, c, b, t, light quarks and gluons above a QCD crossover, pions below; neutrinos decouple at ~2 MeV).
   Checkpoints: `g*(1e4 GeV) = 106.75`, `g*(5 MeV) = 10.75`, `g*_ρ(1e-9 GeV) = 3.363`, `g*_s(1e-9 GeV) = 3.909`. Explain why g*_ρ ≠ g*_s late (neutrinos are colder than photons by (4/11)^{1/3}).
4. **Background with entropy conservation.** `a ∝ g*_s^{-1/3}/T`; then `H(a)` with `Ω_r a⁻⁴ × [g*_ρ/g*_ρ0 (g*_s0/g*_s)^{4/3}] + Ω_m a⁻³ + Ω_Λ` and `t(a) = ∫ da/(aH)`. Implement `cosmo.Background` with `T_K(t)`, `Mc(t)`.
   Compare its Mc(ti) with Table 2: agreement to ≈ 0.2 % for `ti ≤ 1e-12 s`, a few % to 7 % around the QCD epoch (1e-9 … 1e-3 s).
5. **Explain the 0.2 %.** Show it comes from the radiation density that ΛCDM carries (`Ω_r = Ω_m/(1+z_eq)`, which is 0.8 % above the blackbody+3ν value) while the paper's first-principles formula uses `ρ ∝ g* T⁴` directly. This is a free choice, but it must be stated in the paper, because it moves Mc(ti) and the threshold at the 0.2 % level.
6. **QCD epoch.** Show that around `t ≈ 1e-5 … 1e-3 s` g* changes by a factor ~4–6 and `Mc(ti)` has a corresponding kink. Which g*(T) curve does the paper use there? (The draft only says; reproduce the implied values of step 2 and ask Marcio for the source: tabulated lattice g*? Make a note for the review.)

### Done when
- You can explain why `Mc ∝ t^{1/2}` during radiation domination and how g* modulates it.
- The 31-row table compare prints with ≤0.2 % mismatch outside 1e-9 … 1e-3 s and you can say where each mismatch comes from.
- `pytest tests/test_pb04_cosmo.py` passes.

## Bibliography
- Kolb & Turner ch. 3 ✗; Husdal 2016 ✗; Draft eq. 3.16, Table 2 ✓ (implied g* values computed here ✓)
- Lattice-QCD equation of state (e.g. Borsanyi et al. 2016, Nature 539, 69) for a more precise g*(T) (locate)

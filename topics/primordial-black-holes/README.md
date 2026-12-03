# Primordial black holes: survival under Hawking evaporation and bath absorption


![PBHs](pbh.jpg)

A pragmatic, computational guide to be *sharp on the draft* "Hawking evaporation, cosmological thermal
absorption and the survival boundary of primordial black holes" (de Avellar, Custódio, Valentim, de Jesus,
Frajuca; JCAP draft 2). It is not a PBH textbook: every module exists because the paper uses the idea, and
each one ends with numbers you must reproduce from the paper (Tables 1–4, the 224 Myr delay, Fig. 7–9 behaviour).
Formal background (GR, thermodynamics, QFT in curved space, cosmology) stays in your other guides.

## Who this is for
- You read papers as a physicist and write code as a senior engineer; you want to review, validate and extend the code.
- 4–5 evenings a week, ~2 h each. The whole guide is ~10 modules, one to two evenings each.

## The model in one screen (what the paper is about)
- Mass balance: `dM/dt = −A0/M² + λ0 M² T(t)⁴ = (A0/M²)[(M/Mc(t))⁴ − 1]` (eqs. 2.4, 2.8, 2.9)
- `A0 = σħ⁴c⁶/(256π³k⁴G²) = 3.9628e24 g³/s`, `λ0 = 16πG²σ/c⁶ = 1.7489e-80 g⁻¹s⁻¹K⁻⁴` (blackbody, horizon area 4πr_g²)
- `Mc(t) = (A0/λ0)^¼ / T(t) = 1.2269e26 g·K / T(t)` — the mass where T_BH = T_bath (eq. 2.10, 3.16)
- Mc is a **moving, unstable boundary**: above it the hole gains, below it it loses; Mc(t) itself grows (∝ t^½ RD, ∝ t^⅔ MD)
- Formation: `M_H = c³t/G`, `Mi = K M_H (δ−δc)^γ` (K=3.3, δc=0.45, γ=0.36), Gaussian δ with σ = 0.07/0.10/0.14
- Output: a survival map in (ti, Mi) classified at t0, plus the delay of evaporation of near-threshold holes

## Layout
| Module | Topic | Paper hook | Evenings |
|---|---|---|---|
| [PB-01](modules/PB-01-scales.md) | Scales, the two coefficients A0 and λ0 | §2, eqs. 2.1–2.8 | 1 |
| [PB-02](modules/PB-02-hawking.md) | Hawking law, lifetimes, why 1.7e14 g is not 5e14 g | eq. 2.6, 5.2 | 1 |
| [PB-03](modules/PB-03-absorption.md) | Absorption, Kirchhoff, critical mass, instability | eqs. 2.8–2.10 | 1–2 |
| [PB-04](modules/PB-04-thermal-history.md) | g*(T), T(t), Mc(t) in the radiation era | eq. 3.16, Table 2 | 2 |
| [PB-05](modules/PB-05-lcdm-clock.md) | ΛCDM clock t(a), Mc,0 | Table 4 | 1 |
| [PB-06](modules/PB-06-formation.md) | Horizon mass, critical collapse, Gaussian tail | Tables 1 and 3 | 1–2 |
| [PB-07](modules/PB-07-ode.md) | The ODE: u = M³, x = ln t, blow-up, delay | eqs. 5.2–5.3, 8.8 | 2 |
| [PB-08](modules/PB-08-survival-map.md) | Survival map, threshold, η grid | Figs. 7–9 | 1–2 |
| [PB-09](modules/PB-09-robustness.md) | Robustness scalings and validity parameters | robustness section, App. C | 1–2 |
| [PB-10](modules/PB-10-audit-kit.md) | Audit kit: what to check in the draft and the code | whole draft | 1 |

Each module has: **A read** (exact pointers), **B do** (full exercise statements), **Done when** (understanding
gates and numerical checkpoints). No timed or no-notes targets anywhere; use a cheat sheet freely.

## Python API the tests expect
Create a package `pbhsurv/` in your repo with these modules. The tests in `tests/` import exactly these names.
| Module | Names |
|---|---|
| `consts` | `c G hbar kB sigma_sb Msun Mpc yr Mpl A0 lam0 MH_coeff Om Or OL zeq T0 t0_paper H0_kms` |
| `bh` | `T_bh r_g mdot_evap mdot_abs mdot M_crit t_evap M_hawking M_present_evap` |
| `gstar` | `g_star(T_GeV) -> (g_rho, g_s)` |
| `cosmo` | `Background` (methods `T_K t_of_a a_of_t Mc`, property `t0`), `T_rad(t, g)` |
| `initial` | `M_H M_critical_collapse beta delta_quantile mass_quantile mass_mean` |
| `evolve` | `evolve(ti, Mi, T_of_t, t_end) -> dict(status, t_evap, M_end, ...)`, `threshold_mass` |
| `survival` | `delay survival_map` |

Run: `pip install numpy scipy numba pytest` then `pytest tests -q` (set `PBH_ROOT` if your package is elsewhere).
Pass the tests of a module before moving on; they encode the paper's numbers.

## Units and conventions
- cgs throughout (g, cm, s, K, erg), CODATA 2018. Time is cosmic time t in seconds; temperatures in K except inside g*(T) (GeV; 1 GeV = 1.16045e13 K).
- Partial derivatives are written ∂_x w, ∂_x² w, (∂_x w)²; time derivatives as `dM/dt` or `Ṁ`.
- ✓ in a bibliography entry means the number or statement was checked by reproducing it numerically or against the draft. ✗ means cited from memory and not checked here: locate the source before relying on a page or equation number. “(locate)” in a reading pointer means the same.

## What was verified while writing this guide
- A0, λ0, T_BH, Mc, present-evaporation mass 1.7300e14 g, Table 3 (β) and Table 1 (mass quantiles, to 3e-4)
- Table 2 Mc(ti) at η=1: reproduced to 4 digits with the first-principles radiation formula and constant g*=106.75 for ti ≤ 1e-12 s
- The 224 Myr delay at ti = 5.6234e-25 s: reproduced (222 Myr with my full thermal background, 224.07 Myr with constant g*=106.75)
- ΛCDM numbers of Table 4 within 0.05% (t0, t_eq, t_Λ)
- Things I could **not** reproduce are listed in PB-10 (read it before quoting numbers from the draft)

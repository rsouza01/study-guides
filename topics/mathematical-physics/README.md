# Mathematical Physics for Compact Stars, QFT and QCD: a Five-Part Study Guide

**Goal:** the undergraduate and graduate mathematical physics you need for research on compact stars, quantum field theory and QCD, at a more mathematical level than your physics guides.  
**Format:** this overview, 59 module files in five part folders, and an appendix. Every module has the skeleton of your analytical-mechanics Module 01: books, time, verification status, why it matters, skip-test, prerequisites, a session-by-session reading map (A: read, B: do, Done when), progress boxes, topic checklist, derivations to see once, pitfalls, gate questions and cheat-sheet contents.  
**What is not here yet:** the exercises. As you asked, this release is the syllabus and reading map only. Each module points to an exercise sheet that will be written when you start it (folder `exercises/`, one sheet per session, as in your analytical-mechanics guide). Book problem numbers are pinned then, from the books you add to the repository.

> **Honesty notes.**
> 1. **Riley, Hobson and Bence (RHB, 3rd edition) is the only book of the course that is in your repository.** Its section numbers and printed pages were read from your copy's table of contents (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory, or from the syllabi and table-of-contents snippets found in a web search, and is marked as such in each module's verification line. Confirm each against your copy when you add it.
> 2. **The design is based on published syllabi, not on one source.** The three USP courses you linked, plus Caltech Ph 129 and Ph 229, Chicago Physics 330, Duke Physics 760 and its mathematical-methods syllabus, Edinburgh Methods of Mathematical Physics, Berkeley Math 224A, Oxford MMathPhys Groups and Representations, Cambridge Part III Symmetries, Fields and Particles, the TUM mathematical-QFT lectures, Folland's QFT book, Dimock's primer, Schuller's lectures, and recent neutron-star EOS-inference papers. I read search snippets and course pages, not full lecture notes. The list is in the appendix.
> 3. **The total is large:** about 160 weeks of two sessions each (a week is two sessions of 2 to 3 hours), about three years if a week of work takes a calendar week. The paths below are how you shorten it. Nothing is mandatory except the order of dependencies.
> 4. **Rigour is graduated.** Part I is physicist-level, Part II states theorems and proves the central ones, Parts III and IV aim at the level of Folland and Cambridge Part III, and Part V is applied. Where the mathematics of QFT is not rigorous, the modules say so.

---

## 1. What the course is for

| Research need | Where it is served |
| --- | --- |
| Solving and understanding the TOV and Poisson equations, EOS tables and stellar pulsations | Modules 02, 05 to 08, 14, 19, 24, 53 to 55 |
| Reading EOS-inference papers (parametric, Gaussian-process, nested sampling) with judgement | Modules 48 to 52, 57, 58 |
| Quantum mechanics and QFT with the right domains, distributions and spectra | Modules 15, 17, 20 to 23, 37, 38 |
| QCD flavour, colour and the vacuum: groups, weights, topology, instantons, anomalies | Modules 25, 26, 28 to 34 |
| Loop calculations, regularisation, renormalisation, lattice QCD | Modules 39 to 44, 56 |
| Dense-matter input from chiral EFT and perturbative QCD | Modules 45, 46, 58 |

## 2. Module list

Time unit: **a "week" means two sessions of 2 to 3 hours**, as in your analytical-mechanics guide. Real weeks will vary.

### Part I: Methods of mathematical physics (32 weeks)

Technique with enough rigour to know when it fails. Reproduces the first half of USP Física Matemática I and the working core of Edinburgh, Duke and Caltech methods courses, then adds asymptotics and perturbation theory.

| # | Module | Weeks |
| --- | --- | --- |
| 01 | [Prerequisites and toolkit: linear algebra, vector calculus, tensors, series](part1-methods/01_prerequisites_and_toolkit.md) | 2 |
| 02 | [Ordinary differential equations: existence, linear systems, Frobenius series](part1-methods/02_ordinary_differential_equations.md) | 3 |
| 03 | [Special functions: gamma, Bessel, Legendre, Hermite, Laguerre, hypergeometric](part1-methods/03_special_functions.md) | 3 |
| 04 | [Fourier series and Fourier transforms](part1-methods/04_fourier_series_and_transforms.md) | 2 |
| 05 | [The PDEs of physics: classification, characteristics, well-posedness](part1-methods/05_pdes_of_physics_and_boundary_value_problems.md) | 2 |
| 06 | [Separation of variables, eigenfunction expansions and spherical harmonics](part1-methods/06_separation_of_variables_and_spherical_harmonics.md) | 2 |
| 07 | [Sturm-Liouville theory, first pass: self-adjoint operators and eigenfunction expansions](part1-methods/07_sturm_liouville_first_pass.md) | 2 |
| 08 | [Green's functions for ODEs and PDEs](part1-methods/08_greens_functions.md) | 3 |
| 09 | [Calculus of variations: Euler-Lagrange, constraints, second variation](part1-methods/09_calculus_of_variations.md) | 2 |
| 10 | [Complex analysis for physics: branch cuts, conformal maps, dispersion relations](part1-methods/10_complex_analysis_and_transform_methods.md) | 3 |
| 11 | [Asymptotic expansions of integrals: Laplace, stationary phase, steepest descent](part1-methods/11_asymptotics_of_integrals.md) | 3 |
| 12 | [Perturbation methods for ODEs and eigenvalue problems; WKB](part1-methods/12_perturbation_theory_and_wkb.md) | 3 |
| 13 | [Part I synthesis and gate](part1-methods/13_part_i_synthesis_and_gate.md) | 2 |

### Part II: Analysis and operator theory (40 weeks)

The rigorous version of what Part I did by hand: metric spaces, Hilbert space, measure, operators, spectral theory, distributions, Sobolev spaces, integral equations; plus the Lie-algebra block your QCD work needs early. Follows USP Física Matemática II and III, Berkeley 224A and Chicago 330.

| # | Module | Weeks |
| --- | --- | --- |
| 14 | [Metric spaces, completeness, compactness and the contraction theorem](part2-analysis-operators/14_metric_spaces_completeness_compactness.md) | 3 |
| 15 | [Banach and Hilbert spaces](part2-analysis-operators/15_banach_and_hilbert_spaces.md) | 3 |
| 16 | [Measure theory and Lebesgue integration](part2-analysis-operators/16_measure_and_lebesgue_integration.md) | 3 |
| 17 | [Bounded and compact operators; the spectral theorem for compact self-adjoint operators](part2-analysis-operators/17_bounded_and_compact_operators.md) | 3 |
| 18 | [Integral equations and Fredholm theory](part2-analysis-operators/18_integral_equations_and_fredholm_theory.md) | 2 |
| 19 | [Rigorous Sturm-Liouville theory and completeness of eigenfunctions](part2-analysis-operators/19_rigorous_sturm_liouville.md) | 2 |
| 20 | [Unbounded operators: domains, self-adjointness, extensions and Stone's theorem](part2-analysis-operators/20_unbounded_operators_and_self_adjointness.md) | 3 |
| 21 | [The spectral theorem for self-adjoint operators; Schrödinger operators](part2-analysis-operators/21_spectral_theorem_and_schrodinger_operators.md) | 3 |
| 22 | [Distributions: test functions, Schwartz space, tempered distributions](part2-analysis-operators/22_distributions_and_schwartz_space.md) | 3 |
| 23 | [Fourier analysis on distributions and fundamental solutions](part2-analysis-operators/23_fourier_analysis_on_distributions_and_fundamental_solutions.md) | 3 |
| 24 | [Sobolev spaces and weak solutions of PDEs](part2-analysis-operators/24_sobolev_spaces_and_weak_solutions.md) | 3 |
| 25 | [Groups and representations I: finite groups, characters, SU(2)](part2-analysis-operators/25_groups_and_representations_i_finite_groups_su2.md) | 3 |
| 26 | [Lie algebras and representations II: roots, weights, SU(3), Casimirs](part2-analysis-operators/26_lie_algebras_and_representations_ii_su3_roots_weights.md) | 4 |
| 27 | [Part II synthesis and gate](part2-analysis-operators/27_part_ii_synthesis_and_gate.md) | 2 |

### Part III: Symmetry, geometry and spinors (22 weeks)

Lorentz and Poincaré groups, spinors, $SU(N)$ tensor methods, harmonic analysis on groups, topology, gauge theory and anomalies. Builds on your relativity guide Part III without repeating it. Compare Cambridge Part III Symmetries, Fields and Particles and Oxford Groups and Representations.

| # | Module | Weeks |
| --- | --- | --- |
| 28 | [The Lorentz and Poincaré groups; Wigner's classification](part3-symmetry-geometry/28_lorentz_and_poincare_groups.md) | 3 |
| 29 | [Clifford algebras and spinors](part3-symmetry-geometry/29_clifford_algebras_and_spinors.md) | 2 |
| 30 | [SU(N) tensor methods and Young tableaux; flavour and colour multiplets](part3-symmetry-geometry/30_su_n_tensor_methods_and_young_tableaux.md) | 2 |
| 31 | [Haar measure and harmonic analysis on compact groups](part3-symmetry-geometry/31_harmonic_analysis_on_groups_haar_peter_weyl.md) | 2 |
| 32 | [Topology for physicists: homotopy groups, winding numbers, characteristic classes](part3-symmetry-geometry/32_topology_for_physicists_homotopy.md) | 3 |
| 33 | [Gauge-theory mathematics: Yang-Mills, instantons and the $\theta$ vacuum](part3-symmetry-geometry/33_gauge_theory_mathematics_yang_mills_instantons.md) | 3 |
| 34 | [The index theorem and anomalies (orientation)](part3-symmetry-geometry/34_index_theorem_and_anomalies.md) | 3 |
| 35 | [Grassmann variables and Berezin integration](part3-symmetry-geometry/35_grassmann_variables_and_berezin_integration.md) | 2 |
| 36 | [Part III synthesis and gate](part3-symmetry-geometry/36_part_iii_synthesis_and_gate.md) | 2 |

### Part IV: The mathematics of QFT and QCD (32 weeks)

Fock space and the Wightman axioms, Euclidean field theory, path integrals, gauge fixing, regularisation, Borel summation, the renormalisation group, lattice gauge theory, dispersion relations, symmetry breaking and effective theories. Aimed at reading the QFT literature with a clear map of what is rigorous and what is heuristic.

| # | Module | Weeks |
| --- | --- | --- |
| 37 | [Mathematical QFT: Fock space, operator-valued distributions, the Wightman axioms](part4-qft-qcd-mathematics/37_mathematical_qft_fock_space_wightman.md) | 4 |
| 38 | [Euclidean field theory: Schwinger functions and Osterwalder-Schrader reconstruction](part4-qft-qcd-mathematics/38_euclidean_qft_osterwalder_schrader.md) | 3 |
| 39 | [Path integrals as mathematics: Wiener measure, Feynman-Kac, Gaussian integrals, Wick's theorem](part4-qft-qcd-mathematics/39_path_integrals_as_mathematics.md) | 3 |
| 40 | [Gauge fixing: Faddeev-Popov and BRST](part4-qft-qcd-mathematics/40_gauge_fixing_faddeev_popov_brst.md) | 3 |
| 41 | [Regularisation mathematics: dimensional, zeta-function and heat-kernel methods](part4-qft-qcd-mathematics/41_regularisation_dimensional_zeta_heat_kernel.md) | 3 |
| 42 | [Asymptotic series, Borel summation and large-order perturbation theory](part4-qft-qcd-mathematics/42_asymptotic_series_borel_summation.md) | 3 |
| 43 | [The renormalisation group: flows, fixed points, universality](part4-qft-qcd-mathematics/43_renormalisation_group.md) | 3 |
| 44 | [Lattice gauge theory: Wilson action, strong coupling, continuum limit](part4-qft-qcd-mathematics/44_lattice_gauge_theory_mathematics.md) | 3 |
| 45 | [Analyticity, unitarity, dispersion relations and sum rules](part4-qft-qcd-mathematics/45_analyticity_unitarity_dispersion_relations_sum_rules.md) | 2 |
| 46 | [Spontaneous symmetry breaking and the coset construction for effective field theories](part4-qft-qcd-mathematics/46_symmetry_breaking_and_effective_field_theories.md) | 3 |
| 47 | [Part IV synthesis and gate](part4-qft-qcd-mathematics/47_part_iv_synthesis_and_gate.md) | 2 |

### Part V: Probability, inference and computation for compact stars (34 weeks)

Probability, Bayesian inference, MCMC, nested sampling, Gaussian processes, approximation theory, numerical ODEs, the mathematics of stellar structure, lattice Monte Carlo statistics, and a line-by-line reading of EOS-inference papers, ending in a capstone pipeline. Independent of Parts III and IV.

| # | Module | Weeks |
| --- | --- | --- |
| 48 | [Probability foundations: Kolmogorov axioms, distributions, characteristic functions, the central limit theorem](part5-inference-computation/48_probability_foundations.md) | 3 |
| 49 | [Bayesian inference: priors, likelihoods, evidence, model comparison, hierarchical models](part5-inference-computation/49_bayesian_inference.md) | 3 |
| 50 | [Markov chains and MCMC: convergence, mixing, Hamiltonian Monte Carlo](part5-inference-computation/50_markov_chains_and_mcmc.md) | 3 |
| 51 | [Nested sampling and evidence computation](part5-inference-computation/51_nested_sampling_and_evidence.md) | 2 |
| 52 | [Gaussian processes and nonparametric priors](part5-inference-computation/52_gaussian_processes_and_nonparametric_priors.md) | 3 |
| 53 | [Approximation theory: orthogonal polynomials, Chebyshev and spectral methods](part5-inference-computation/53_approximation_theory_and_spectral_methods.md) | 3 |
| 54 | [Numerical ODEs for the TOV and stellar-structure equations](part5-inference-computation/54_numerical_odes_for_tov_and_stellar_structure.md) | 3 |
| 55 | [Mathematics of stellar structure: TOV existence, Lane-Emden, pulsation as a Sturm-Liouville problem](part5-inference-computation/55_mathematics_of_stellar_structure.md) | 3 |
| 56 | [Monte Carlo for lattice QCD and statistical error analysis](part5-inference-computation/56_monte_carlo_for_lattice_qcd_and_error_analysis.md) | 3 |
| 57 | [Information theory, Fisher information and model selection](part5-inference-computation/57_information_theory_and_model_selection.md) | 2 |
| 58 | [Reading real EOS-inference papers line by line](part5-inference-computation/58_reading_eos_inference_papers.md) | 3 |
| 59 | [Part V synthesis and course capstone](part5-inference-computation/59_part_v_synthesis_and_course_capstone.md) | 3 |

## 3. Paths through the course

- **Full course:** all 59 modules, 160 weeks.
- **Compact-star inference route:** Modules 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 14, 15, 16, 17, 19, 22, 24, 25, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59. About 79 weeks. Parts III and IV are skipped except the group-theory block.
- **QFT and QCD route:** Modules 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14, 15, 16, 17, 20, 21, 22, 23, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47. About 112 weeks. Part V is skipped.
- **Bare minimum:** Modules 1, 2, 3, 4, 5, 6, 7, 8, 14, 15, 16, 17, 22, 25, 26, 48, 49, 50, 51, 58. About 55 weeks. Enough to read most of the literature with understanding.
- **Order flexibility:** Part V is independent of Parts III and IV and can be done in parallel with either. Modules 25 and 26 (groups and Lie algebras) are placed in Part II so that your QCD work can proceed early.

## 4. Dependencies

```mermaid
flowchart LR
  P1[Part I: Methods] --> P2[Part II: Analysis and operators]
  P2 --> P3[Part III: Symmetry and geometry]
  P3 --> P4[Part IV: QFT and QCD mathematics]
  P2 --> P5[Part V: Inference and computation]
  P1 --> P5
  REL[relativity guide Part III] --> P3
  QM[quantum-mechanics-for-qcd] --> P2
  KL[klauber-qcd-vol1] -.physics companion.-> P4
  TH[thermo-statmech] -.companion.-> P5
  CO[compact-objects and nicer-hands-on] -.application.-> P5
```

## 5. Links to your other guides

| Guide | Relation |
| --- | --- |
| `complex-calculus-refresher` | Prerequisite for Module 10; do not repeat it |
| `analytical-mechanics` | Symplectic structure (Modules 08 to 10), WKB and action-angle (Module 15), field theory (Modules 17 to 19) feed Modules 12, 39 and 50 |
| `electrodynamics` | Green functions, separation of variables and covariant formalism (Modules 02, 05, 11 to 14, 19) are the physics versions of Modules 06, 08 and 28 |
| `quantum-mechanics-for-qcd` | Module 01 mathematical tools is the informal version of Part II; Modules 02, 04 and 06 use Modules 20, 25 and 26 |
| `relativity-guide` | Part III (manifolds, forms, Lie groups, bundles, gauge fields) is the geometric half of Parts III and IV here |
| `klauber-qcd-vol1` | The physics-level counterpart of Part IV |
| `thermo-statmech` | Sommerfeld expansion (Module 11), fluctuations (Module 48), entropy (Module 57) |
| `compact-objects`, `nicer-hands-on`, `tov-solver` repositories | The application targets of Part V |

## 6. Conventions

- Partial derivatives are written in operator notation: $\partial_x u$, $\partial_x^2 u$, $(\partial_x u)^2$.
- Boas is cited by topic only (you own the 2nd edition).
- Gates are about understanding; a cheat sheet is always allowed; there are no timed or no-notes targets.
- Auxiliary tool topics (Lagrange multipliers, Laplace transforms) are kept light.
- Derivations of formulas you may not recognise are included once, not skipped (curvilinear Laplacian, Gaussian integrals, Fourier inversion).

## 7. Repository layout

```
topics/mathematical-physics/
├── README.md
├── 99_appendix_conventions_sources_and_tracking.md
├── part1-methods/   (13 modules)
├── part2-analysis-operators/   (14 modules)
├── part3-symmetry-geometry/   (9 modules)
├── part4-qft-qcd-mathematics/   (11 modules)
├── part5-inference-computation/   (12 modules)
├── exercises/    (to be created when you start a module)
└── notes/        (your reading maps, as in analytical-mechanics/notes)
```

## 8. Next steps

1. Add the books you plan to use to `references/`: priority order is Arfken-Weber-Harris, Reed-Simon vol. I, Kreyszig, Blanchard-Brüning, Georgi or Hall, Folland, Nakahara, Zinn-Justin, Bender-Orszag, Courant-Hilbert, Trefethen.
2. Tell me when you are ready to start a module; I will then write its exercise sheets and pin book problems to your copies.
3. Review the module list, drop or reorder as you see fit. The guide is meant to change during the studies.

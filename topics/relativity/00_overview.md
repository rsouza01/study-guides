# Relativity: a Three-Part Study Guide (Special Relativity, General Relativity, and Physics as Geometry)

**Goal:** go from the invariant interval to Einstein's equations, solve the classic problems (orbits, waves, stars, black holes, cosmology), and then re-learn the same theory in its modern geometric form (manifolds, forms, connections, bundles) so that general relativity and gauge theory read as one subject.

**Format:** the same skeleton as the other guides in this repository: one markdown file per module with a skip-test, prerequisites, an exact reading map (book, section, printed and PDF pages), a topic checklist, **sniper exercise lists** (bare minimum, core, stretch, skip, with exact exercise numbers), derivations to own, check-up exercises with answers, pitfalls, gate questions and a cheat-sheet outline.

| Part | Folder | Main texts | Modules | Status |
| --- | --- | --- | --- | --- |
| **I. Special relativity** | [`part1-special-relativity/`](part1-special-relativity/) | Schutz *A First Course in GR*, ch. 1 to 4 | 01 to 09 | written |
| **II. General relativity, standard approach** | [`part2-general-relativity/`](part2-general-relativity/) | Schutz ch. 5 to 12, Carroll as second voice | 10 to 23 | written |
| **III. General relativity, modern geometric approach** | `part3-geometric-gr/` | Schutz *Geometrical Methods*, Carroll, Wald, with Hobson, MTW and Baez-Muniain | 24 to 38 | outlined below; written next |

---

## 1. How to use the guide

1. **Do Task 0** (30 minutes): open `notes/relativity_reading_map.md` and confirm the page offsets in section 3 against your own copies.
2. **Take each module's skip-test first.** If you pass all of it, skim the module, do the gate questions and move on. Parts of Part I overlap your electrodynamics guide (Modules 13 to 16 there), so Part I should be fast.
3. **Work the exercises in the order given**: the *bare minimum* list first; the *core* list completes the module; *stretch* is optional; *skip* names exercises that are routine algebra or conceptually deferred.
4. **Do the check-up exercises** (mine, with answers) when you want a quick self-test; they are not substitutes for the book problems.
5. **Derive from scratch** with the book closed, once per module; these lists are what the gates test.
6. **Take each part's gate** (blank-page derivations) before starting the next part.

## 2. Module map

### Part I: special relativity (about 13 weeks at 2 to 3 sessions a week; about 6 weeks if your EM guide Modules 13 to 16 are done)

| # | Module | Schutz | Weeks |
| --- | --- | --- | --- |
| 01 | [Prerequisites, conventions, toolkit](part1-special-relativity/01_prerequisites_and_toolkit.md) | §1.1 to 1.3, App. A | 1 |
| 02 | [Spacetime and the interval](part1-special-relativity/02_spacetime_and_the_interval.md) | §1.4 to 1.7 | 1.5 |
| 03 | [Lorentz transformation and consequences](part1-special-relativity/03_lorentz_transformation_and_its_consequences.md) | §1.8 to 1.13 | 1.5 |
| 04 | [Vectors in SR](part1-special-relativity/04_vectors_in_special_relativity.md) | §2.1 to 2.3 | 1 |
| 05 | [Four-momentum and applications](part1-special-relativity/05_four_momentum_and_applications.md) | §2.4 to 2.7 | 1.5 |
| 06 | [One-forms and tensors I](part1-special-relativity/06_one_forms_and_tensors_i.md) | §3.1 to 3.4 | 1.5 |
| 07 | [Tensors II: metric and differentiation](part1-special-relativity/07_tensors_ii_metric_and_differentiation.md) | §3.5 to 3.8 | 1.5 |
| 08 | [Perfect fluids and the stress-energy tensor](part1-special-relativity/08_perfect_fluids_and_the_stress_energy_tensor.md) | ch. 4 | 2 |
| 09 | [Part I gate, EM in SR, projects](part1-special-relativity/09_part_i_gate_and_projects.md) | ex. 4.24, 4.25 | 1.5 |

### Part II: general relativity, standard approach (about 27 weeks)

| # | Module | Schutz | Weeks |
| --- | --- | --- | --- |
| 10 | [Gravity and curvature (preface)](part2-general-relativity/10_gravity_and_curvature_preface.md) | §5.1 to 5.2 | 1.5 |
| 11 | [Tensor calculus; Christoffel symbols](part2-general-relativity/11_tensor_calculus_christoffel_symbols.md) | §5.3 to 5.6 | 2 |
| 12 | [Curved manifolds and the metric](part2-general-relativity/12_curved_manifolds_and_the_metric.md) | §6.1 to 6.2 | 1.5 |
| 13 | [Covariant differentiation; geodesics](part2-general-relativity/13_covariant_differentiation_geodesics.md) | §6.3 to 6.4 | 2 |
| 14 | [Curvature tensor; Bianchi identities](part2-general-relativity/14_curvature_tensor_and_bianchi_identities.md) | §6.5 to 6.7 | 2 |
| 15 | [Physics in curved spacetime](part2-general-relativity/15_physics_in_a_curved_spacetime.md) | ch. 7 | 1.5 |
| 16 | [Einstein equations; weak fields](part2-general-relativity/16_einstein_field_equations_and_weak_fields.md) | ch. 8 | 2 |
| 17 | [Gravitational waves I](part2-general-relativity/17_gravitational_waves_propagation_and_detection.md) | §9.1 to 9.2 | 2 |
| 18 | [Gravitational waves II](part2-general-relativity/18_gravitational_waves_generation_and_energy.md) | §9.3 to 9.5 | 2 |
| 19 | [Spherical stars; TOV](part2-general-relativity/19_spherical_stars_and_the_tov_equation.md) | ch. 10 | 2 |
| 20 | [Schwarzschild orbits; tests of GR](part2-general-relativity/20_schwarzschild_orbits_and_tests_of_gr.md) | §11.1 | 2 |
| 21 | [Black holes](part2-general-relativity/21_black_holes.md) | §11.2 to 11.5 | 2.5 |
| 22 | [Cosmology](part2-general-relativity/22_cosmology.md) | ch. 12 | 2 |
| 23 | [Part II gate, projects, bridge to Part III](part2-general-relativity/23_part_ii_gate_and_projects.md) | n/a | 2 |

### Part III: general relativity as geometry (outlined; about 20 weeks)

The aim of this part is the one you named: *learn what you need to see physics as geometry*. The planned modules, with the books each leans on, are:

| # | Module | Lean on |
| --- | --- | --- |
| 24 | Bridge: from coordinates to manifolds; what to bring from your Tapp-Tu-O'Neill track | Schutz *GM* ch. 1; Carroll §2.2 |
| 25 | Manifolds, charts, differentiable structure | Schutz *GM* ch. 2; Wald ch. 2; Carroll §2.2, App. A to C |
| 26 | Tangent vectors as derivations; one-forms; tensors as multilinear maps | Schutz *GM* ch. 2; Wald ch. 2; Carroll §2.3 to 2.4 |
| 27 | Metrics, index gymnastics and volume forms on manifolds | Wald ch. 2 to 3; Carroll §2.5, 2.8 |
| 28 | Differential forms, exterior derivative, Hodge star; Maxwell in forms | Schutz *GM* ch. 4; Carroll §2.9; Baez-Muniain |
| 29 | Integration on manifolds; Stokes' theorem | Schutz *GM* ch. 4; Carroll §2.10; Wald App. B |
| 30 | Lie derivative, Lie dragging, Killing vectors and symmetries | Schutz *GM* ch. 3; Carroll §3.8, App. B; Wald |
| 31 | Connections, covariant derivative, torsion, curvature, holonomy | Wald ch. 3; Carroll §3.2, 3.6; Schutz *GM* ch. 6 |
| 32 | Cartan structure equations; orthonormal frames; spin connection | MTW ch. 14; Hobson et al.; Carroll |
| 33 | Lie groups and Lie algebras; group actions | Schutz *GM* ch. 3 and 6; Baez-Muniain |
| 34 | Fibre bundles; gauge fields as connections; curvature = field strength | Baez-Muniain; Schutz *GM* ch. 6 to 7 |
| 35 | Variational principles: Einstein-Hilbert action, Palatini, matter couplings | Wald App. E; Carroll §4.3; MTW ch. 21 |
| 36 | Hamiltonian GR: 3+1 (ADM) decomposition and constraints | Wald ch. 10 and App. E; MTW ch. 21 |
| 37 | Causal structure, conformal diagrams, global methods; singularity theorems (orientation) | Wald ch. 8 to 9; Carroll §2.7 |
| 38 | Capstone: Kaluza-Klein, gauge theory and GR in one dictionary | Baez-Muniain; your Kaluza-Klein project |

**Pinning Part III precisely.** Wald is a scanned PDF (no text layer) and Schutz *Geometrical Methods* has a noisy OCR layer; I will OCR their tables of contents and exercise pages and then pin sections, pages and exercises exactly as in Parts I and II. Hobson et al., MTW and Baez-Muniain have not been uploaded; if you add them I will pin those too, otherwise they appear at chapter level only.

## 3. Sources, editions and page offsets

| Book | Edition used | PDF page = printed page + |
| --- | --- | --- |
| Schutz, *A First Course in General Relativity* | 2nd ed. (Cambridge, 2009) | **18** (verified at chapters 3, 4, 6, 7, 9, 10, 12) |
| Carroll, *Spacetime and Geometry* | the uploaded edition | **15** (verified at chapters 1, 2, 3, 4, 5, 7, 8) |
| Wald, *General Relativity* | uploaded scan | to be pinned in Part III |
| Schutz, *Geometrical Methods of Mathematical Physics* | 1980 (Cambridge) | to be pinned in Part III |

**Exercise numbers** for Schutz and Carroll were read from the printed exercise sections of the uploaded files. Schutz numbers exercises 1, 2, ... at the end of each chapter (these are the numbers used here); Carroll's exercise sections are short, and the few cases where the OCR was ambiguous are noted in the modules.

## 4. Three ways through

| Path | What you do | Time |
| --- | --- | --- |
| **Full** | Everything in Parts I and II (then Part III) | about 40 weeks for I and II |
| **Fast** | Skip-tests everywhere; Part I only the bare list of Modules 05, 06, 07, 08; Part II all bare lists, Modules 17 and 18 core only; skip Module 22 until later | about 22 to 28 weeks |
| **Bare minimum to Part III** | Modules 02, 03, 04, 05, 06, 07, 08, 10, 11, 12, 13, 14, 15, 16, 19, 20, 21 with the *bare minimum* exercises only, plus both gates | about 20 to 24 weeks |

The bare minimum path gives you the tensors, the curvature, the field equations, the stars and the black holes, which is what Part III needs. Gravitational waves, cosmology and the EM overlap can be done in the order you like.

## 5. Conventions

- **Signature** $(-,+,+,+)$ and geometrised units $G=c=1$ (Schutz and Carroll agree). Your EM guide may use $(+,-,-,-)$ in Jackson's chapters 11 and 12; convert explicitly when moving between books.
- **Greek** indices run $0,1,2,3$; **Latin** run $1,2,3$; the summation convention applies.
- **Derivatives** are written with operators: $\partial_\mu\phi$, $\partial_\mu\partial_\nu\phi$, $\nabla_\mu V^\nu$, never with commas or semicolons. Schutz writes $V^\alpha{}_{,\beta}$ for $\partial_\beta V^\alpha$ and $V^\alpha{}_{;\beta}$ for $\nabla_\beta V^\alpha$; translate as you read.
- **Riemann tensor** $R^\alpha{}_{\beta\mu\nu}$: Schutz, MTW and Carroll agree on the sign; check any other text.

## 6. How this connects to your other guides

| This guide | Other guide |
| --- | --- |
| Part I, Modules 02 to 05, 09 | EM guide Modules 13 to 16 (the same kinematics in Jackson's notation); mechanics guide Module 13 |
| Module 08 (perfect fluid) and Module 19 (TOV) | Compact-objects guide Modules 05 to 08; nuclear-QHD guide Modules 23 to 27 (EOS tables); NICER hands-on guide Module 09 (`nicerkit/tov.py`) |
| Modules 15, 16 (Killing vectors, field equations) | Mechanics guide Modules 04 and 19 (Noether) |
| Modules 17, 18 (waves) | EM guide Modules 10, 11 (Lorenz gauge, wave equation) |
| Part III (connections, bundles) | Your Tapp-Tu-O'Neill differential-geometry track; Baez-Muniain; the Kaluza-Klein project; the QFT/QCD track |

## 7. What was checked and what was not

- **Verified from your uploaded files:** table of contents, section and page numbers for Schutz and Carroll; the printed PDF-page offsets (spot-checked at seven points in each book); exercise numbers and stems for every chapter of Schutz and for Carroll's chapter exercises.
- **Computed and checked:** every numerical check-up answer (time dilation, thresholds, redshifts, tidal acceleration, Mercury's $42.98''$, GPS offset, GW power, critical density, Hawking temperature, and so on) was computed by running it.
- **My choices, not the book's:** the division of exercises into *bare / core / stretch / skip* is my judgement from reading each exercise's statement; reorder it to taste.
- **From memory (verify):** the Part III book-to-module assignments in the table above.

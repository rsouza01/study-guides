# Relativity: a Three-Part Study Guide (Special Relativity, General Relativity, and Physics as Geometry)


![GR](GR.png)

**Goal:** go from the invariant interval to Einstein's equations, solve the classic problems (orbits, waves, stars, black holes, cosmology), and then re-learn the same theory in its modern geometric form (manifolds, forms, connections, bundles) so that general relativity and gauge theory read as one subject.

**Format:** the same skeleton as the other guides in this repository: one markdown file per module with a skip-test, prerequisites, an exact reading map (book, section, printed and PDF pages), a topic checklist, **sniper exercise lists** (bare minimum, core, stretch, skip, with exact exercise numbers), derivations to own, check-up exercises with answers, pitfalls, gate questions and a cheat-sheet outline.

| Part | Folder | Main texts | Modules | Status |
| --- | --- | --- | --- | --- |
| **I. Special relativity** | [`part1-special-relativity/`](part1-special-relativity/) | Schutz *A First Course in GR*, ch. 1 to 4 | 01 to 09 | written |
| **II. General relativity, standard approach** | [`part2-general-relativity/`](part2-general-relativity/) | Schutz ch. 5 to 12, Carroll as second voice | 10 to 23 | written |
| **III. General relativity, modern geometric approach** | [`part3-geometric-gr/`](part3-geometric-gr/) | Schutz *Geometrical Methods*, Wald, Carroll (text and appendices); Baez-Muniain, MTW, Hobson at chapter level | 24 to 38, plus optional research capstone 39 | written |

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

### Part III: general relativity as geometry (about 25 weeks, plus 4 for the optional Module 39)

The aim of this part is the one you named: *learn what you need to see physics as geometry*. Three hinges: **manifolds, vectors, forms** (24 to 29), **symmetry and connections** (30 to 34), and **action, Hamiltonian and global structure** (35 to 37), closed by a capstone (38) and an optional research capstone (39).

| # | Module | Pinned to | Weeks |
| --- | --- | --- | --- |
| 24 | [Bridge: topology, maps, groups, linear algebra](part3-geometric-gr/24_bridge_topology_maps_linear_algebra.md) | Schutz *GM* §1.1 to 1.6; Wald App. A | 1 |
| 25 | [Manifolds: charts, atlases, smooth maps](part3-geometric-gr/25_manifolds_charts_atlases.md) | Schutz *GM* §2.1 to 2.6; Wald §2.1; Carroll §2.2, App. A | 1.5 |
| 26 | [Tangent vectors, one-forms, tensors](part3-geometric-gr/26_tangent_vectors_one_forms_tensors.md) | Schutz *GM* §2.7 to 2.28; Wald §2.2 to 2.4; Carroll §2.3 to 2.4 | 2 |
| 27 | [Metrics, index gymnastics, local flatness](part3-geometric-gr/27_metrics_index_gymnastics_volume.md) | Schutz *GM* §2.29 to 2.31; Carroll §2.5, 2.8 | 1 |
| 28 | [Differential forms, $d$, Maxwell in forms](part3-geometric-gr/28_differential_forms_exterior_derivative_maxwell.md) | Schutz *GM* §4.1 to 4.6, 4.14 to 4.18, 5.11 to 5.14; Carroll §2.9 | 2 |
| 29 | [Integration, orientation, Stokes](part3-geometric-gr/29_integration_orientation_stokes.md) | Schutz *GM* §4.7 to 4.13, 4.22 to 4.25; Carroll §2.10, App. E | 1.5 |
| 30 | [Lie derivative, Killing vectors, Frobenius](part3-geometric-gr/30_lie_derivative_killing_vectors_frobenius.md) | Schutz *GM* §3.1 to 3.13; Carroll §3.8, App. B, C; Wald App. B.3, C | 2 |
| 31 | [Connections, torsion, curvature, holonomy](part3-geometric-gr/31_connections_torsion_curvature_holonomy.md) | Wald §3.1 to 3.3; Schutz *GM* ch. 6; Carroll §3.2 to 3.7, App. I | 2 |
| 32 | [Cartan structure equations, spin connection](part3-geometric-gr/32_cartan_structure_equations_spin_connection.md) | Carroll App. J; Wald §3.4 | 1.5 |
| 33 | [Lie groups, Lie algebras, group actions](part3-geometric-gr/33_lie_groups_lie_algebras_group_actions.md) | Schutz *GM* §3.14 to 3.18, 5.19 to 5.23; Carroll §3.9 | 2 |
| 34 | [Fibre bundles, gauge fields as connections](part3-geometric-gr/34_fibre_bundles_gauge_fields_connections.md) | Baez-Muniain Part II; Schutz *GM* §2.9 to 2.11, 6.14 | 2 |
| 35 | [Variational principles: Einstein-Hilbert, Palatini](part3-geometric-gr/35_variational_principles_einstein_hilbert_palatini.md) | Carroll §4.3; Wald App. E.1 | 1.5 |
| 36 | [Hamiltonian GR: ADM 3+1](part3-geometric-gr/36_hamiltonian_gr_adm_3plus1.md) | Wald §10.2, App. E.2; Carroll App. D | 2 |
| 37 | [Causal structure, conformal diagrams, singularities (orientation)](part3-geometric-gr/37_causal_structure_conformal_diagrams_singularities.md) | Wald ch. 8 to 9; Carroll §2.7, App. F, H | 2 |
| 38 | [Capstone: gauge/gravity dictionary, Kaluza-Klein, Part III gate](part3-geometric-gr/38_capstone_gauge_geometry_dictionary_part_iii_gate.md) | Baez-Muniain; your Kaluza-Klein project | 2 |
| 39 | [Research capstone (optional): can the dark sector be a five-dimensional Chaplygin gas?](part3-geometric-gr/39_research_capstone_chaplygin_gas_and_five_dimensions.md) | Papers by arXiv number (gr-qc/0103004, gr-qc/0202064, astro-ph/0212114, astro-ph/0306004, gr-qc/9805018, gr-qc/0109076); Schutz ch. 12; Carroll §8.4 to 8.5 | 4 |

**Pinning status.** Schutz *Geometrical Methods*, Wald and Carroll are pinned to sections, pages and exercise numbers (see section 3 and 7). Baez-Muniain, MTW and Hobson et al. were not uploaded and are cited at chapter level only; send them (or just the contents and exercise pages) and I will pin them.

**Paths through Part III.**

| Path | What you do | Time |
| --- | --- | --- |
| **Full** | Modules 24 to 38 as written | about 25 weeks |
| **Geometry core** | 24 (skim), 25, 26, 27, 28, 30, 31, 32, 34, 38 with *bare* exercises only | about 14 weeks |
| **Gauge-theory route** | 26, 28, 30, 31, 33, 34, 38; skip 35 to 37 until needed | about 12 weeks |
| **Research capstone (optional)** | Module 39 on top of any path above, after Module 38 (needs Modules 22 and 38 and the Kaluza-Klein reduction) | about 4 weeks |

## 3. Sources, editions and page offsets

| Book | Edition used | PDF page = printed page + |
| --- | --- | --- |
| Schutz, *A First Course in General Relativity* | 2nd ed. (Cambridge, 2009) | **18** (verified at chapters 3, 4, 6, 7, 9, 10, 12) |
| Carroll, *Spacetime and Geometry* | the uploaded edition | **15** (verified at chapters 1, 2, 3, 4, 5, 7, 8) |
| Wald, *General Relativity* | uploaded scan (1984) | **varies by region** (the scan omits some blank pages): printed 3 to 50: +9; 53 to 158: +8; 161 to 189: +7; 191 to 420: +6; 423 to 470: +4. Within one page of a break (printed 51 to 52, 159 to 160, 190, 421 to 422) check the running head. Verified by reading the printed page numbers at about 460 scan pages. |
| Schutz, *Geometrical Methods of Mathematical Physics* | 1980 (Cambridge; reprint 1982) | **10** for the numbered pages (printed 1 onwards); front matter is roman numerals (PDF = roman + 2). Verified from the running heads and section headings across chapters 2 to 6. |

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
| Module 39 (research capstone) | Module 22 (Friedmann equations); Module 38 and your Kaluza-Klein project (the reduction, now with a radion); galactic-dynamics guide (small-scale clustering requirement) |

## 7. What was checked and what was not

- **Verified from your uploaded files:** table of contents, section and page numbers for Schutz *FCGR*, Schutz *GM*, Carroll and Wald; the printed-to-PDF page offsets (Schutz *FCGR* and Carroll spot-checked at seven points each; Schutz *GM* across chapters 2 to 6; Wald read from the printed page number at about 460 scan pages, which is how the region-by-region offsets above were found); exercise numbers and statements for every chapter of Schutz *FCGR* and Schutz *GM*, for Carroll's exercises used here, and for Wald's chapter problems (ch. 2 to 12; Wald's appendices have none). Wald is a scan, so its text comes from OCR: where a problem statement was partly unreadable the module says "read the printed statement" instead of paraphrasing it.
- **Computed and checked:** every numerical or symbolic check-up answer (time dilation, thresholds, redshifts, tidal acceleration, Mercury's $42.98''$, GPS offset, GW power, critical density, Hawking temperature; in Part III the sphere spin connection and curvature, the octant holonomy angle, brackets, Stokes on the disk, group dimensions, $\mathfrak{su}(2)$ brackets) was computed by running it.
- **My choices, not the book's:** the division of exercises into *bare / core / stretch / skip* is my judgement from reading each exercise's statement; reorder it to taste. The assignment of exercises to modules (for example Schutz *GM* 4.29 to 4.33 to Module 30 and 6.25 to Module 34) is also mine.
- **Not pinned (books not uploaded):** Baez-Muniain, MTW and Hobson et al. appear at chapter level. Chapter titles come from the publishers' tables of contents; for MTW the chapter numbers 3, 4, 8 to 11, 13 to 15, 20 and 21 are from the published table of contents, and other MTW and Hobson numbers are deliberately omitted.
- **Module 39 (research capstone):** the symbolic claims were checked by computer algebra (the reduction of $R_5$ for the circle ansatz in a two-dimensional example; the warped-product Ricci tensor on a flat FRW base; that the Chaplygin density solves the continuity equation; the Born-Infeld scalar equation of state; that the radiation-like five-dimensional solution is Ricci-flat Kasner), and every number in its check-up answers was computed by running it. The arXiv numbers, titles and journal references of the Kamenshchik, Bento, Sandvik, Reis, Overduin-Wesson, Dahia-Romero, Jackiw and DESI papers were checked against their arXiv or publisher listings. The two Bilić-Tupper-Viollier numbers were seen only as citations in other papers. Cited from memory and **not** checked: Ma and Bertschinger, the Cassini measurement of $\gamma$, and Wesson's book. The Sandvik et al. bound on $\alpha$ is deliberately not quoted (only the 99.999% exclusion from their abstract); read the paper. The requirements checklist and the verdict that this is likely to close only with an extra ingredient are my judgement, not a result.
- **Never run live:** nothing in Modules 24 to 38 needs code, but Modules 32, 34 and 38 end in derivations you will want to check by computer algebra; say if you want a small SymPy helper for the Cartan calculation.

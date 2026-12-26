# Appendix: conventions, sources, books and tracking

## 1. Conventions

- **Weeks:** one week is two sessions of 2 to 3 hours.
- **Derivatives:** operator notation, $\partial_x u$, $\partial_x^2 u$, $(\partial_x u)^2$; never subscript notation.
- **Fourier transform:** fix one convention per module and state it; the most common pairs are $\hat f(k)=\int f(x)e^{-ikx}dx$ with $f(x)=\frac1{2\pi}\int\hat f(k)e^{ikx}dk$, and the unitary version with $1/\sqrt{2\pi}$ on both sides. Books differ.
- **Metric signature:** state it when it matters; Parts III and IV use mostly-minus or mostly-plus as the source book does, flagged in each module.
- **Hilbert-space inner product:** linear in the second argument (physics) unless a module says otherwise.
- **Gates:** about understanding, cheat sheet allowed, no timed or no-notes targets.

## 2. How each module is organised

1. Books, time and **verification status** (what is checked, what is from memory).
2. Why this matters.
3. Skip-test and prerequisites.
4. Sniper map by session: **A: read** (exact section), **B: do** (exercise sheet, pending), **Done when** (understanding checks).
5. Progress boxes.
6. Detailed topics (Must, Should, Could).
7. Derivations to see once.
8. Pitfalls, gate questions, cheat-sheet contents, connections.

## 3. Books and their verification status

| Book | Used in | Status |
| --- | --- | --- |
| Riley, Hobson and Bence, *Mathematical Methods for Physics and Engineering*, 3rd ed., Cambridge, 2006 | Parts I, II (Modules 18, 25, 30), V | **Checked** against the table of contents of your copy in `references/` (PDF page = printed page + 30) |
| Arfken, Weber and Harris, *Mathematical Methods for Physicists* | Parts I, II | Chapter topics from memory; on the USP list and in Cambridge and UVic course lists |
| Bender and Orszag, *Advanced Mathematical Methods for Scientists and Engineers* | Part I, Module 42 | Chapter numbers from memory; named in the UVic course page |
| Courant and Hilbert, *Methods of Mathematical Physics* vol. 1 | Parts I, II | Chapter topics from memory; named in the Caltech Ph 129 and Berkeley lists |
| Coddington and Levinson, *Theory of Ordinary Differential Equations* | Parts I, II | On the USP lists; chapters from memory |
| Körner, *Fourier Analysis*; Stein and Shakarchi, *Fourier Analysis* | Module 04 | On the USP list; sections from memory |
| Lima, *Espaços Métricos*; Royden, *Real Analysis*; Rudin, *Real and Complex Analysis* | Part II | On the USP lists; sections from memory |
| Kreyszig, *Introductory Functional Analysis with Applications* | Part II | On the USP list; chapters from memory |
| Reed and Simon, *Methods of Modern Mathematical Physics* vols. I and II | Parts II, IV | On the USP and Berkeley lists; chapters from memory |
| Blanchard and Brüning, *Mathematical Methods in Physics*; Appel, *Mathematics for Physics and Physicists* | Part II | On the USP lists; chapters from memory |
| Georgi, *Lie Algebras in Particle Physics*; Hall, *Lie Groups, Lie Algebras and Representations* | Modules 25, 26, 30, 31 | Georgi named in the Cambridge Part III list; Hall from memory |
| Cambridge Part III notes (Manton, Allanach), *Symmetries, Fields and Particles* | Modules 25, 26, 28, 29 | Free; found in the search results |
| Folland, *Quantum Field Theory: A Tourist Guide for Mathematicians* | Modules 28, 29, 33, 35, 37 to 39, 46 | Part of the table of contents seen in the search results (chapters 5, 8, 9); other chapter numbers not checked |
| Dimock, *Quantum Mechanics and Quantum Field Theory: A Mathematical Primer* | Modules 37, 38 | Front matter seen in the search results; chapter numbers from memory |
| Nakahara, *Geometry, Topology and Physics*; Tong's lecture notes | Modules 29, 32 to 35, 40, 43 | From memory |
| Zinn-Justin; Weinberg vols. 1 and 2; Peskin and Schroeder; Itzykson and Zuber | Part IV | From memory |
| Gattringer and Lang; Creutz | Modules 44, 56 | From memory |
| Rasmussen and Williams; Gelman et al.; MacKay; Sivia and Skilling; Feller | Part V | From memory |
| Trefethen; Szegő; Hairer, Nørsett and Wanner; Hairer, Lubich and Wanner | Modules 53, 54 | Trefethen and Szegő named in the Berkeley list; the others from memory |

## 4. Syllabi and sources consulted for the design

These were read as search snippets or short course pages. They informed the scope, not the details.

- [USP Física Matemática I (4302204)](https://uspdigital.usp.br/jupiterweb/obterDisciplina?sgldis=4302204&codcur=43021&codhab=100)
- [USP Física Matemática II (4302307)](https://uspdigital.usp.br/jupiterweb/obterDisciplina?sgldis=4302307&codcur=43021&codhab=100)
- [USP Física Matemática III (4302322)](https://uspdigital.usp.br/jupiterweb/obterDisciplina?sgldis=4302322&codcur=43021&codhab=100)
- [Caltech Ph 129 abc, Mathematical Methods of Physics](https://catalog.caltech.edu/current/2025-26/ph-129-abc)
- [Caltech Ph 229 abc, Advanced Mathematical Methods](https://catalog.caltech.edu/current/2025-26/ph-229-abc)
- [Chicago Physics 330, Mathematical Methods of Physics](https://physics.uchicago.edu/site/basic_page/964/)
- [Duke, Mathematical Methods syllabus](https://physics.duke.edu/mathematical-methods)
- [Edinburgh, Methods of Mathematical Physics synopsis](https://www2.ph.ed.ac.uk/~mevans/amm/syllabus.pdf)
- [Berkeley Math 224A, Mathematical Methods for the Physical Sciences](https://math.berkeley.edu/~wilken/224A.F14)
- [Oxford MMathPhys, Groups and Representations synopsis](https://courses.maths.ox.ac.uk/course/info.php?id=4159)
- [Cambridge Part III, Symmetries, Fields and Particles (Allanach guide)](https://www.maths.cam.ac.uk/postgrad/part-iii/files/GtC/Particle%20Physics%20and%20Quantum%20Fields/Symmetries_Particles_and_Fields_Allanach.pdf)
- [Cambridge Part III, Symmetries, Fields and Particles (Manton notes)](https://www.damtp.cam.ac.uk/user/examples/3P2.pdf)
- [TUM, lectures on mathematical foundations of QFT](https://www.ph.nat.tum.de/fileadmin/w00bya/t75/pdf/Math-lecture1.pdf)
- [Folland, QFT: a tourist guide for mathematicians (AMS)](https://bookstore.ams.org/SURV/149)
- [Woit, QFT for Mathematicians (Columbia notes)](https://www.math.columbia.edu/~woit/qftnotes1.pdf)
- [Schuller, Geometric Anatomy of Theoretical Physics (course listing)](https://www.edukatico.org/kurs/lectures-on-the-geometric-anatomy-of-theoretical-physics)
- [Kedia et al., hidden priors in EOS inference (arXiv 2405.17326)](https://arxiv.org/html/2405.17326v2)
- [Parametric versus nonparametric EOS extrapolation systematics (arXiv 2509.06145)](https://arxiv.org/html/2509.06145v1)
- [Biswas and Char, NICER pulse-profile systematics in EOS inference (arXiv 2507.12540)](https://www.arxiv.org/pdf/2507.12540)
- [NEoST, nested sampling of the neutron-star EOS (JOSS)](https://joss.theoj.org/papers/10.21105/joss.06003.pdf)

## 5. Tracking

Set the status to `not started`, `reading`, `exercises` or `done`.

| # | Module | Status | Notes |
| --- | --- | --- | --- |
| 01 | Prerequisites and toolkit: linear algebra, vector calculus, tensors, series | not started | |
| 02 | Ordinary differential equations: existence, linear systems, Frobenius series | not started | |
| 03 | Special functions: gamma, Bessel, Legendre, Hermite, Laguerre, hypergeometric | not started | |
| 04 | Fourier series and Fourier transforms | not started | |
| 05 | The PDEs of physics: classification, characteristics, well-posedness | not started | |
| 06 | Separation of variables, eigenfunction expansions and spherical harmonics | not started | |
| 07 | Sturm-Liouville theory, first pass: self-adjoint operators and eigenfunction expansions | not started | |
| 08 | Green's functions for ODEs and PDEs | not started | |
| 09 | Calculus of variations: Euler-Lagrange, constraints, second variation | not started | |
| 10 | Complex analysis for physics: branch cuts, conformal maps, dispersion relations | not started | |
| 11 | Asymptotic expansions of integrals: Laplace, stationary phase, steepest descent | not started | |
| 12 | Perturbation methods for ODEs and eigenvalue problems; WKB | not started | |
| 13 | Part I synthesis and gate | not started | |
| 14 | Metric spaces, completeness, compactness and the contraction theorem | not started | |
| 15 | Banach and Hilbert spaces | not started | |
| 16 | Measure theory and Lebesgue integration | not started | |
| 17 | Bounded and compact operators; the spectral theorem for compact self-adjoint operators | not started | |
| 18 | Integral equations and Fredholm theory | not started | |
| 19 | Rigorous Sturm-Liouville theory and completeness of eigenfunctions | not started | |
| 20 | Unbounded operators: domains, self-adjointness, extensions and Stone's theorem | not started | |
| 21 | The spectral theorem for self-adjoint operators; Schrödinger operators | not started | |
| 22 | Distributions: test functions, Schwartz space, tempered distributions | not started | |
| 23 | Fourier analysis on distributions and fundamental solutions | not started | |
| 24 | Sobolev spaces and weak solutions of PDEs | not started | |
| 25 | Groups and representations I: finite groups, characters, SU(2) | not started | |
| 26 | Lie algebras and representations II: roots, weights, SU(3), Casimirs | not started | |
| 27 | Part II synthesis and gate | not started | |
| 28 | The Lorentz and Poincaré groups; Wigner's classification | not started | |
| 29 | Clifford algebras and spinors | not started | |
| 30 | SU(N) tensor methods and Young tableaux; flavour and colour multiplets | not started | |
| 31 | Haar measure and harmonic analysis on compact groups | not started | |
| 32 | Topology for physicists: homotopy groups, winding numbers, characteristic classes | not started | |
| 33 | Gauge-theory mathematics: Yang-Mills, instantons and the $\theta$ vacuum | not started | |
| 34 | The index theorem and anomalies (orientation) | not started | |
| 35 | Grassmann variables and Berezin integration | not started | |
| 36 | Part III synthesis and gate | not started | |
| 37 | Mathematical QFT: Fock space, operator-valued distributions, the Wightman axioms | not started | |
| 38 | Euclidean field theory: Schwinger functions and Osterwalder-Schrader reconstruction | not started | |
| 39 | Path integrals as mathematics: Wiener measure, Feynman-Kac, Gaussian integrals, Wick's theorem | not started | |
| 40 | Gauge fixing: Faddeev-Popov and BRST | not started | |
| 41 | Regularisation mathematics: dimensional, zeta-function and heat-kernel methods | not started | |
| 42 | Asymptotic series, Borel summation and large-order perturbation theory | not started | |
| 43 | The renormalisation group: flows, fixed points, universality | not started | |
| 44 | Lattice gauge theory: Wilson action, strong coupling, continuum limit | not started | |
| 45 | Analyticity, unitarity, dispersion relations and sum rules | not started | |
| 46 | Spontaneous symmetry breaking and the coset construction for effective field theories | not started | |
| 47 | Part IV synthesis and gate | not started | |
| 48 | Probability foundations: Kolmogorov axioms, distributions, characteristic functions, the central limit theorem | not started | |
| 49 | Bayesian inference: priors, likelihoods, evidence, model comparison, hierarchical models | not started | |
| 50 | Markov chains and MCMC: convergence, mixing, Hamiltonian Monte Carlo | not started | |
| 51 | Nested sampling and evidence computation | not started | |
| 52 | Gaussian processes and nonparametric priors | not started | |
| 53 | Approximation theory: orthogonal polynomials, Chebyshev and spectral methods | not started | |
| 54 | Numerical ODEs for the TOV and stellar-structure equations | not started | |
| 55 | Mathematics of stellar structure: TOV existence, Lane-Emden, pulsation as a Sturm-Liouville problem | not started | |
| 56 | Monte Carlo for lattice QCD and statistical error analysis | not started | |
| 57 | Information theory, Fisher information and model selection | not started | |
| 58 | Reading real EOS-inference papers line by line | not started | |
| 59 | Part V synthesis and course capstone | not started | |

## 6. When a book is missing

- Use the alternates listed in the module's *Books* line.
- The modules cite sections by title, so you can find them in a different edition by table of contents.
- Tell me the edition you have, and I will pin the sections and problems when I write the exercise sheets.

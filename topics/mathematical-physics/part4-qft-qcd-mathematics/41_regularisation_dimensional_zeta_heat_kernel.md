# Module 41: Regularisation mathematics: dimensional, zeta-function and heat-kernel methods

**Books:** Zinn-Justin (dimensional regularisation, from memory); Weinberg vol. 1, chapter 12 (from memory); Hawking's zeta-function paper and Elizalde, Zeta Regularization Techniques (from memory); Bender and Orszag for Mellin methods; Module 03 of this guide (gamma and Beta functions).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Dimensional regularisation is analytic continuation in the number of dimensions, and it works because Gamma and Beta functions continue analytically.
- Zeta-function and heat-kernel regularisation define determinants of operators, including the Dirac and Laplace operators that appear in lattice and finite-temperature field theory.
- The Casimir effect and zero-point energy of fields are standard worked examples.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Compute $\int d^dk\,(k^2+\Delta)^{-n}$ for general $d$ and identify the poles.
2. Define the zeta function of an operator and its regularised determinant.
3. Compute the Casimir energy of a scalar between plates by zeta regularisation.
4. State the heat-kernel expansion coefficients $a_0$, $a_1$, $a_2$.

## Prerequisites

Modules 03, 10, 11, 35.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Dimensional regularisation

**A: read**
- Zinn-Justin or Weinberg: dimensional continuation, Feynman parameters, divergences as poles; Module 03 for the gamma-function identities.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute a one-loop integral in dimensional regularisation and identify the pole
- you can state what the $\mu$ scale represents

### Session 2: Zeta-function and Mellin methods

**A: read**
- Elizalde, Zeta Regularization Techniques (from memory); Bender and Orszag, Mellin transforms (in the asymptotics chapter).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define the regularised determinant of an operator by $\exp(-\zeta'(0))$
- you can compute the Casimir energy by analytic continuation

### Session 3: Heat kernel

**A: read**
- Vassilevich, Heat Kernel Expansion: User's Manual (from memory); Seeley-DeWitt coefficients.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the heat-kernel expansion for a Laplace-type operator
- you can link the $a_2$ coefficient to the conformal anomaly and to the beta function

## Progress

- [ ] Session 1: Dimensional regularisation
- [ ] Session 2: Zeta-function and Mellin methods
- [ ] Session 3: Heat kernel
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Dimensional regularisation; zeta-function regularisation; heat-kernel expansion.

**Should**
- Casimir energy; analytic continuation of series.

**Could**
- Pauli-Villars and cutoff regularisation comparisons.

## Derivations to see once (no shortcuts)

- The Gaussian dimension-$d$ integral and its analytic continuation.
- $\zeta(-1)=-1/12$ as an analytic continuation, not a sum.
- The heat kernel for the flat Laplacian.

## Pitfalls

- Believing $1+2+3+\dots=-1/12$ as a sum.
- Applying dimensional regularisation without tracking $\gamma_5$ and $\epsilon$ tensors.
- Forgetting that regularisation schemes differ by finite terms.

## Gate questions

1. Why does dimensional regularisation preserve gauge invariance?
2. What is the geometric meaning of a regularised determinant?
3. How does the heat-kernel expansion encode divergences?

## One-page cheat sheet contents

Dimensional integral formula; zeta determinant definition; Casimir computation; heat-kernel coefficients.

## Connections

- Backward: Modules 03, 10, 11. Forward: Modules 42, 43.
- Klauber QCD guide chapters 17 to 19 use dimensional regularisation at working level.

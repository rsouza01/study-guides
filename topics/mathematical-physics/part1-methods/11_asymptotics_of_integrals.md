# Module 11: Asymptotic expansions of integrals: Laplace, stationary phase, steepest descent

**Books:** RHB 25.8 (approximations to integrals, p. 905) and 25.6 (Airy integrals, p. 888); Bender and Orszag, chapters 6 (asymptotic expansion of integrals) and 3 (local analysis); Edinburgh Methods of Mathematical Physics syllabus as a check on scope; Sommerfeld-expansion references in thermo-statmech Module 10.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Large parameters are everywhere: $\hbar\to0$, degenerate Fermi gases at low temperature, large-order perturbation theory. Asymptotics is how you evaluate them.
- Laplace's method and stationary phase are the mathematics of the semiclassical limit and of the path integral at large action.
- The Sommerfeld expansion in your thermo-statmech guide is an asymptotic series; here you see why it does not converge.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive Stirling's formula by Laplace's method.
2. Find the leading asymptotics of $\int_{-\infty}^\infty e^{ixt-x^4}dx$ for large $t$ by stationary phase.
3. State what makes a series asymptotic but not convergent.
4. Use steepest descent for the Airy function at large positive argument.

## Prerequisites

Modules 02, 03, 10; Module 04.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Asymptotic series and Laplace's method

**A: read**
- Bender and Orszag, ch. 6 (Laplace's method, first sections); RHB 25.8 (p. 905), level lines and saddle points.
- Thermo-statmech Module 10 for the Sommerfeld expansion as a worked asymptotic series.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define an asymptotic expansion and an asymptotic sequence
- you can apply Laplace's method with an endpoint maximum and an interior maximum

### Session 2: Stationary phase and steepest descent

**A: read**
- RHB 25.8 (pp. 905 to 920): steepest descents and stationary phase.
- RHB 25.6 (p. 888): Stokes equation and Airy integrals, the standard worked case.
- Bender and Orszag, ch. 6 (steepest descents).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can deform a contour through a saddle and read off the leading term
- you can explain the Stokes phenomenon qualitatively

### Session 3: Asymptotics of special functions and the Sommerfeld expansion

**A: read**
- Arfken, Weber and Harris, asymptotic expansions in the gamma-function chapter; Bender and Orszag, ch. 3.
- Thermo-statmech Module 10 (degenerate gases).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive Stirling with the correction term
- you can describe why the Sommerfeld expansion is asymptotic and where its error lies

## Progress

- [ ] Session 1: Asymptotic series and Laplace's method
- [ ] Session 2: Stationary phase and steepest descent
- [ ] Session 3: Asymptotics of special functions and the Sommerfeld expansion
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Laplace's method; stationary phase; steepest descent; asymptotic versus convergent series.

**Should**
- Stokes phenomenon; Airy asymptotics; Stirling with corrections.

**Could**
- Watson's lemma; Borel summation preview (Module 42).

## Derivations to see once (no shortcuts)

- Stirling by Laplace's method.
- Airy function asymptotics by steepest descent.
- Why $\sum n!\,x^n$ is asymptotic but divergent.

## Pitfalls

- Using a divergent asymptotic series beyond its optimal truncation.
- Choosing the wrong saddle without checking steepest-descent contours.
- Forgetting endpoint contributions.

## Gate questions

1. Why does an asymptotic series have an optimal number of terms?
2. What is the geometric meaning of a steepest-descent contour?
3. How does stationary phase generate the classical limit of an oscillatory integral?

## One-page cheat sheet contents

Laplace and stationary-phase formulas; steepest-descent recipe; Stirling with correction; Airy asymptotics; Sommerfeld statement.

## Connections

- Forward link: Module 12 (WKB), Module 39 (Feynman-Kac and the classical limit), Module 42 (Borel and large-order).
- Backward link: thermo-statmech Module 10.

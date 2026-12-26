# Module 53: Approximation theory: orthogonal polynomials, Chebyshev and spectral methods

**Books:** Trefethen, Approximation Theory and Approximation Practice (Berkeley list, from the search results) and Spectral Methods in MATLAB (from memory); Szegő, Orthogonal Polynomials (Berkeley list); RHB 18.1 to 18.4 and 18.7 to 18.9 for the classical families; Boyd, Chebyshev and Fourier Spectral Methods (from memory).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** RHB section numbers and printed pages are checked against your 3rd edition's table of contents (PDF page = printed page + 30). Trefethen and Szegő appear in the Berkeley Math 224A reading list found in the search results; all other books are cited from memory. Exercise numbers are not pinned.

## Why this matters

- Spectral methods give exponential accuracy for smooth problems: they are the right tool for stellar-structure equations and for interpolating EOS tables.
- Orthogonal polynomials and Gaussian quadrature are the same mathematics as Module 03 and Module 07 seen from the numerical side.
- Understanding Chebyshev interpolation tells you why equispaced interpolation fails (Runge) and what good EOS tabulation looks like.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Explain the Runge phenomenon and why Chebyshev points avoid it.
2. Derive Gauss-Legendre quadrature from orthogonal polynomials.
3. State the convergence rate of Chebyshev interpolation for analytic functions.
4. Build a Chebyshev differentiation matrix and use it to solve a boundary-value problem.

## Prerequisites

Modules 03, 07, 24.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Interpolation and Chebyshev

**A: read**
- Trefethen, Approximation Theory and Approximation Practice: Chebyshev points and polynomials, convergence; RHB 18.4 (p. 595).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state why Chebyshev nodes are good and compute a Chebyshev interpolant
- you can state the dependence of the error on analyticity

### Session 2: Orthogonal polynomials and Gaussian quadrature

**A: read**
- Szegő (selected topics); RHB 18.1, 18.7, 18.9; Trefethen on quadrature.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive Gaussian quadrature nodes as roots of orthogonal polynomials
- you can state the degree of exactness

### Session 3: Spectral methods for ODEs and BVPs

**A: read**
- Trefethen, Spectral Methods in MATLAB (differentiation matrices); Boyd (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can solve a two-point boundary-value problem with a spectral collocation method
- you can compare with finite differences in accuracy per degree of freedom

## Progress

- [ ] Session 1: Interpolation and Chebyshev
- [ ] Session 2: Orthogonal polynomials and Gaussian quadrature
- [ ] Session 3: Spectral methods for ODEs and BVPs
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Chebyshev interpolation; Gaussian quadrature; differentiation matrices.

**Should**
- Convergence for analytic and finitely smooth functions; aliasing.

**Could**
- Rational approximation and Padé.

## Derivations to see once (no shortcuts)

- Gauss quadrature from orthogonal polynomials.
- Chebyshev differentiation matrix entries.
- The Runge example.

## Pitfalls

- Using equispaced nodes for high-degree interpolation.
- Applying spectral methods to non-smooth data without care.
- Ignoring aliasing.

## Gate questions

1. Why does clustering of nodes at the ends tame the interpolation error?
2. Why is Gaussian quadrature exact to degree $2n-1$?
3. When do spectral methods fail?

## One-page cheat sheet contents

Chebyshev points; quadrature rule derivation; differentiation matrix recipe; convergence rates.

## Connections

- Backward: Modules 03, 07, 24. Forward: Modules 54, 55.
- EOS tabulation and interpolation in your TOV solver depend on this.

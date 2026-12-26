# Module 06: Separation of variables, eigenfunction expansions and spherical harmonics

**Books:** RHB chapter 21 (21.1 to 21.4); Arfken, Weber and Harris, PDE and angular-momentum chapters; Boas, separation of variables (by topic); Sagan (USP list).  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- This is the working method for every boundary-value problem with symmetry: sphere, cylinder, box.
- Separation produces a Sturm-Liouville problem in each variable; Module 07 explains why the resulting eigenfunction sets are complete.
- The addition theorem for spherical harmonics is the algebraic core of multipole expansions.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Solve Laplace's equation in a rectangle with one non-zero side.
2. Separate the Helmholtz equation in spherical coordinates and identify the three ODEs.
3. Expand $1/|\mathbf x-\mathbf x'|$ in Legendre polynomials and state the region of validity of each series.
4. State the addition theorem for spherical harmonics.

## Prerequisites

Modules 01 to 05.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: The general method

**A: read**
- RHB 21.1 to 21.2 (pp. 713 to 725): separation of variables and superposition of separated solutions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can separate a PDE, solve the separated ODEs, and match boundary conditions by Fourier coefficients
- you can say when separation fails

### Session 2: Polar coordinates and spherical harmonics

**A: read**
- RHB 21.3 (pp. 725 to 747): Laplace in plane and spherical polar coordinates, spherical harmonics, other equations in polar coordinates, solution by expansion, inhomogeneous problems.
- RHB 18.3 (p. 593) for $Y_{\ell m}$ properties.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can solve Laplace's equation inside and outside a sphere with given surface data
- you can derive the $\ell$ and $m$ quantisation from regularity
- you can expand a Green's function in $Y_{\ell m}$

### Session 3: Integral-transform methods and limits

**A: read**
- RHB 21.4 (p. 747): integral-transform methods for PDEs on unbounded domains.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can solve a PDE on a half-line by Fourier sine or cosine transform
- you can say when a transform is better than separation

## Progress

- [ ] Session 1: The general method
- [ ] Session 2: Polar coordinates and spherical harmonics
- [ ] Session 3: Integral-transform methods and limits
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Cartesian, cylindrical and spherical separation; quantisation from boundary and regularity conditions.

**Should**
- Multipole expansion and the addition theorem; transform methods on unbounded domains.

**Could**
- Separability criteria for coordinate systems (which ones allow separation).

## Derivations to see once (no shortcuts)

- The Legendre equation from the polar part of the Laplacian.
- The addition theorem from rotation invariance of the Legendre generating function.
- The multipole expansion of the Coulomb potential.

## Pitfalls

- Dropping a solution because of a boundary condition that should have been applied to the sum.
- Expanding inside and outside with the same series.
- Forgetting orthogonality weights when extracting coefficients.

## Gate questions

1. Why does a solution on the sphere force $\ell$ to be an integer?
2. When can a separated series be differentiated term by term?
3. Where does completeness of $Y_{\ell m}$ come from?

## One-page cheat sheet contents

Separation recipe; Laplace and Helmholtz in three coordinate systems; $Y_{\ell m}$ normalisation; addition theorem; multipole expansion.

## Connections

- Forward link: Module 07 and Module 19 (completeness).
- Your electrodynamics guide Modules 06 to 08 do these problems physically; here the structure behind them.

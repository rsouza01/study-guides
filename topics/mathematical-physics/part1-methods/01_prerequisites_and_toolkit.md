# Module 01: Prerequisites and toolkit: linear algebra, vector calculus, tensors, series

**Books:** RHB chapters 8 (matrices and vector spaces), 10 (vector calculus), 11 (line, surface and volume integrals), 26 (tensors, 26.1 to 26.13); RHB chapters 4 and 5 as refreshers. Alternates: Arfken, Weber and Harris, chapters on determinants and matrices, vector analysis, vector spaces; Boas, chapters on linear algebra and vector analysis.  
**Time:** 2 weeks if nothing is rusty, 3 if the skip-test exposes gaps. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Every later module in this course assumes you can move between a matrix, a linear operator and a quadratic form without effort.
- Curvilinear coordinates are where you meet gradient, divergence and Laplacian in forms you cannot guess. You will see them derived once (RHB 10.9 and 10.10) so that no formula later is a black box.
- Cartesian tensors and the tensor language of RHB 26 are the soft landing for the tensor and form modules of Parts III and IV.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Diagonalize a $3\times3$ real symmetric matrix and explain why its eigenvectors are orthogonal.
2. Derive the divergence of a vector field in spherical coordinates from the integral definition (flux per unit volume).
3. Prove $\epsilon_{ijk}\epsilon_{ilm}=\delta_{jl}\delta_{km}-\delta_{jm}\delta_{kl}$ and use it for $\nabla\times(\nabla\times\mathbf F)$.
4. State the divergence theorem and Stokes' theorem and say what each needs from the region and the field.
5. Write down the Taylor series of $e^x$, $\sin x$, $(1+x)^\alpha$ with the radius of convergence of each.

## Prerequisites

Single and multivariable calculus, basic linear algebra, basic Python.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Linear algebra beyond the basics

**A: read**
- RHB 8.1 to 8.3 (pp. 242 to 250): vector spaces, linear operators, matrices as operators in a basis.
- RHB 8.12 to 8.16 (pp. 268 to 288): special matrices, eigenproblem, similarity, diagonalisation.
- RHB 8.17 (p. 288) and 8.18 (p. 292, through the singular value decomposition): quadratic forms; SVD.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can explain a matrix as an operator written in a basis and a change of basis as a similarity transformation
- you can state the spectral theorem for Hermitian matrices and say where the orthogonality comes from
- you can say what the SVD is and when you would use it instead of an eigendecomposition

### Session 2: Vector calculus and curvilinear coordinates

**A: read**
- RHB 10.7 to 10.8 (pp. 347 to 357): grad, div, curl and operator identities.
- RHB 10.9 and 10.10 (pp. 357 to 369): cylindrical, spherical and general curvilinear coordinates with scale factors.
- RHB 11.7 to 11.9 (pp. 398 to 409): integral forms of grad, div, curl; divergence theorem, Stokes' theorem.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the divergence in spherical coordinates from the flux definition, not only quote it
- you can state the scale-factor formula for the Laplacian in orthogonal curvilinear coordinates
- you can explain what 'connectivity of the region' does to a conservative field (RHB 11.2 and 11.4)

### Session 3: Cartesian tensors and index notation

**A: read**
- RHB 26.1 to 26.13 (pp. 928 to 954): change of basis, Cartesian tensors, tensor algebra, quotient law, $\delta_{ij}$ and $\epsilon_{ijk}$, isotropic tensors, pseudotensors, dual tensors.
- RHB 26.14 to 26.20 (pp. 955 to 975): non-Cartesian coordinates, metric tensor, Christoffel symbols, covariant differentiation. First pass only; Part III returns to this.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can prove an $\epsilon\epsilon$ identity and use it to simplify a vector identity
- you can say what makes an object a tensor (transformation law) and what the quotient law tests
- you can explain why a cross product is a pseudovector

### Session 4: Series, limits and a numerical toolkit

**A: read**
- RHB 4.3 to 4.7 (pp. 124 to 144): convergence, power series, Taylor's theorem, limits.
- RHB 27.1 to 27.6 (pp. 985 to 1028): root finding, linear systems, quadrature, ODE steppers. Skim; Part V treats numerics seriously.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can test a series for convergence with at least three different tests and say which fails when
- you can write a small NumPy program that integrates an ODE and check its convergence order

## Progress

- [ ] Session 1: Linear algebra beyond the basics
- [ ] Session 2: Vector calculus and curvilinear coordinates
- [ ] Session 3: Cartesian tensors and index notation
- [ ] Session 4: Series, limits and a numerical toolkit
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Eigenproblem, spectral theorem, quadratic forms, SVD.
- Gradient, divergence, curl, Laplacian in curvilinear coordinates.
- Index notation with $\delta_{ij}$ and $\epsilon_{ijk}$; Cartesian tensors.
- Divergence theorem and Stokes' theorem and their conditions.

**Should**
- Metric tensor, Christoffel symbols and covariant derivative as a first pass (RHB 26.14 to 26.20).
- Convergence tests and Taylor remainder estimates.

**Could**
- RHB 8.5 functions of matrices; 8.9 to 8.11 determinants, inverse, rank, if rusty.

## Derivations to see once (no shortcuts)

- The divergence in spherical coordinates from the flux definition.
- The Laplacian in orthogonal curvilinear coordinates from the scale factors.
- $\epsilon_{ijk}\epsilon_{ilm}=\delta_{jl}\delta_{km}-\delta_{jm}\delta_{kl}$ from the definition of the determinant.

## Pitfalls

- Memorising the spherical Laplacian instead of deriving the scale-factor formula once.
- Treating a cross product as a vector under reflections.
- Using Stokes' theorem on a surface with a singular point inside.

## Gate questions

1. Why are the eigenvectors of a Hermitian matrix with distinct eigenvalues orthogonal?
2. What is held fixed when you take the flux per unit volume to define the divergence?
3. What makes $\epsilon_{ijk}$ an isotropic tensor and $\delta_{ij}$ also one?
4. When does a curl-free field fail to be a gradient?

## One-page cheat sheet contents

Spectral theorem; SVD; scale-factor formulas for grad, div, curl, Laplacian; $\epsilon\epsilon$ identity; divergence and Stokes theorems with conditions; Taylor series list.

## Connections

- Forward link: Module 05 uses the curvilinear Laplacian; Modules 25 and 31 return to tensors and forms.
- Your analytical-mechanics Module 01 and EM Module 01 cover similar ground at lower depth: do not redo what you have already done there.

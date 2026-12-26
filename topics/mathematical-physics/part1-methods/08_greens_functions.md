# Module 08: Green's functions for ODEs and PDEs

**Books:** RHB 15.2 (Green's functions for ODEs, pp. 503 to 518) and 21.5 (inhomogeneous problems, pp. 751 to 767); Arfken, Weber and Harris, Green's functions chapter; Stakgold and Holst, Green's Functions and Boundary Value Problems (from memory, not in the search results: unverified); Braga, Notas de Física-Matemática (USP list); Appel, the chapter on Green functions.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Every propagator in QFT is a Green function. Here you learn them with ordinary boundary conditions before distributions and the $i\varepsilon$ prescription arrive.
- Method of images, eigenfunction expansion and Fourier inversion are the three constructions to master.
- You will see the Green function as the inverse of a differential operator, which is the picture Part II makes rigorous.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Construct the Green function of $-y''=f$ on $[0,1]$ with $y(0)=y(1)=0$.
2. Derive the free-space Green function of the Laplacian in three dimensions from Gauss' theorem.
3. Use the method of images for a point charge near a grounded plane.
4. Write the retarded Green function of the wave equation in one dimension.

## Prerequisites

Modules 02 to 07.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Green's functions for ordinary differential equations

**A: read**
- RHB 15.2 (pp. 503 to 518) section on Green's functions; RHB 17.5 (p. 569).
- Stakgold and Holst, early chapters (ODE Green functions): unverified chapter numbers.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can build a Green function by matching conditions and jump in the first derivative
- you can explain how boundary conditions enter
- you can solve an inhomogeneous problem by an integral against the Green function

### Session 2: Green's functions for PDEs: Dirichlet and Neumann problems

**A: read**
- RHB 21.5 (pp. 751 to 767): similarities to ODE Green functions, general boundary-value problems, Dirichlet and Neumann problems, images.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the Green identity and represent a solution in terms of boundary data
- you can apply the method of images for plane and sphere

### Session 3: Free-space propagators and eigenfunction/Fourier constructions

**A: read**
- Arfken, Weber and Harris, Green's function chapter: Helmholtz, diffusion and wave equations in free space.
- Your electrodynamics Modules 05 and 11 and Klauber Module 05 for the physics versions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can construct a free-space Green function by Fourier inversion and say how the contour fixes it (retarded, advanced)
- you can expand a Green function in eigenfunctions of the operator

## Progress

- [ ] Session 1: Green's functions for ordinary differential equations
- [ ] Session 2: Green's functions for PDEs: Dirichlet and Neumann problems
- [ ] Session 3: Free-space propagators and eigenfunction/Fourier constructions
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- ODE Green function by matching; Green identity; images; free-space Green functions by Fourier inversion.

**Should**
- Eigenfunction expansion of the Green function; causality and retarded versus advanced.

**Could**
- Green function for a non-self-adjoint operator and the adjoint Green function.

## Derivations to see once (no shortcuts)

- The jump condition for the first derivative from integrating across the source.
- Green's second identity.
- The 3D Coulomb Green function by Fourier inversion.

## Pitfalls

- Applying homogeneous boundary conditions to the Green function while the data are inhomogeneous: use the correct representation formula.
- Dropping the contour prescription.
- Confusing $G(x,x')$ with $G(x',x)$ for a non-symmetric problem.

## Gate questions

1. Why is the Green function symmetric for self-adjoint problems?
2. How do the choices of contour give retarded or Feynman propagators?
3. Why does a Neumann problem on a closed region need a compatibility condition?

## One-page cheat sheet contents

Matching recipe; Green identity; list of free-space Green functions; images for plane and sphere.

## Connections

- Forward link: Module 22 (distributions give the delta function meaning), Module 23 (fundamental solutions), Module 37 (propagators in QFT).
- Your complex-calculus refresher capstone and Klauber M3 give three of these Green functions.

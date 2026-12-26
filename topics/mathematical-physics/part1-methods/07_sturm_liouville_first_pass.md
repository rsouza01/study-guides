# Module 07: Sturm-Liouville theory, first pass: self-adjoint operators and eigenfunction expansions

**Books:** RHB chapter 17 (eigenfunction methods); Arfken, Weber and Harris, Sturm-Liouville chapter; Courant and Hilbert vol. 1, chapters on vibration and eigenvalue problems; Coddington and Levinson (USP list).  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Sturm-Liouville is the finite-dimensional spectral theorem for differential operators. Everything you did with symmetric matrices in Module 01 has an analogue here.
- The first pass is physicist-level: operator, adjoint, boundary conditions, reality and orthogonality, expansion theorem. Module 19 makes it rigorous.
- The same structure governs stellar pulsation modes (Module 55) and the quantum oscillator.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Put $y''+\frac1xy'+\left(\lambda-\frac{n^2}{x^2}\right)y=0$ into Sturm-Liouville form.
2. Prove the eigenvalues of a self-adjoint Sturm-Liouville problem are real and the eigenfunctions orthogonal.
3. State what boundary conditions make the operator self-adjoint.
4. Explain why Legendre's equation is a singular Sturm-Liouville problem.

## Prerequisites

Modules 02, 03, 05 and 06.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Operators and adjoints

**A: read**
- RHB 17.1 to 17.3 (pp. 556 to 564): sets of functions, adjoint, self-adjoint and Hermitian operators, reality of eigenvalues, orthogonality of eigenfunctions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define the adjoint of a differential operator with boundary terms
- you can prove reality and orthogonality from the inner-product identity

### Session 2: Sturm-Liouville equations and Green's functions as eigenfunction sums

**A: read**
- RHB 17.4 (p. 564): valid boundary conditions; Sturm-Liouville form.
- RHB 17.5 to 17.6 (pp. 569 to 572): superposition of eigenfunctions and Green's functions; a useful generalisation.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can convert a given equation into Sturm-Liouville form with a weight function
- you can write the Green's function as an eigenfunction sum

### Session 3: Variational characterisation and estimates

**A: read**
- RHB 22.6 to 22.8 (pp. 790 to 797): eigenvalue problems, Rayleigh-Ritz estimates.
- Courant and Hilbert vol. 1, the minimum principle for eigenvalues (selected pages).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the Rayleigh quotient and use it to estimate the lowest eigenvalue
- you can say why trial functions only give upper bounds on the lowest eigenvalue

## Progress

- [ ] Session 1: Operators and adjoints
- [ ] Session 2: Sturm-Liouville equations and Green's functions as eigenfunction sums
- [ ] Session 3: Variational characterisation and estimates
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Self-adjointness with boundary conditions; reality and orthogonality; completeness (stated).
- Weight functions and Sturm-Liouville form.

**Should**
- Rayleigh-Ritz; Green's function as an eigenfunction sum.

**Could**
- Oscillation theorem (the $n$th eigenfunction has $n$ zeros).

## Derivations to see once (no shortcuts)

- Lagrange's identity from integration by parts.
- Reality and orthogonality from the inner product.
- The Rayleigh quotient as a stationary-value problem.

## Pitfalls

- Forgetting boundary terms when computing the adjoint.
- Using the wrong weight for orthogonality.
- Assuming completeness is automatic for singular problems.

## Gate questions

1. Why is self-adjointness a statement about boundary conditions as well as the formal operator?
2. What distinguishes a regular from a singular Sturm-Liouville problem?
3. Why does Rayleigh-Ritz give an upper bound?

## One-page cheat sheet contents

Sturm-Liouville form; Lagrange identity; self-adjointness condition; reality and orthogonality proofs; Rayleigh quotient.

## Connections

- Forward link: Module 19 (rigorous completeness), Module 20 (self-adjoint extensions), Module 55 (stellar pulsations).
- Analytical-mechanics Module 06 (normal modes) is the finite-dimensional ancestor.

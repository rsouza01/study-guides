# Module 09: Calculus of variations: Euler-Lagrange, constraints, second variation

**Books:** RHB chapter 22 (sections 22.1 to 22.8); Courant and Hilbert vol. 1, chapter on the calculus of variations; Gelfand and Fomin, Calculus of Variations (from memory, unverified); Goldstein chapter 2 in your analytical-mechanics guide.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Every action principle, from mechanics to Einstein-Hilbert to Yang-Mills, is a calculus-of-variations problem with more indices.
- Constraints and Lagrange multipliers return in gauge fixing (Module 40).
- The second variation decides whether a stationary action is a minimum, which is the mathematical heart of stability arguments for stars.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the Euler-Lagrange equation and the Beltrami identity.
2. Find the geodesics of a sphere by variation.
3. Solve the isoperimetric problem with a Lagrange multiplier.
4. State the Jacobi condition and what it detects.

## Prerequisites

Modules 01, 02 and 07; your analytical-mechanics Module 03.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Euler-Lagrange and extensions

**A: read**
- RHB 22.1 to 22.3 (pp. 776 to 785): Euler-Lagrange equation, special cases, several variables, higher derivatives, variable end-points.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the equation and the natural boundary conditions
- you can reduce when the integrand lacks $x$ or $y$

### Session 2: Constraints and physical principles

**A: read**
- RHB 22.4 to 22.5 (pp. 785 to 790): constrained variation, Fermat and Hamilton principles.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can handle integral and holonomic constraints with multipliers
- you can recover a physical law from a variational principle

### Session 3: Eigenvalue problems and second variation

**A: read**
- RHB 22.6 to 22.8 (pp. 790 to 797): general eigenvalue problems, estimation, adjustment of parameters.
- Courant and Hilbert vol. 1, selected pages on the second variation and conjugate points.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can identify an eigenvalue problem as a constrained variational problem
- you can say what a conjugate point is and why it ends minimality

## Progress

- [ ] Session 1: Euler-Lagrange and extensions
- [ ] Session 2: Constraints and physical principles
- [ ] Session 3: Eigenvalue problems and second variation
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Euler-Lagrange; constraints; eigenvalue problems as variational problems.

**Should**
- Natural boundary conditions; second variation and Jacobi.

**Could**
- Direct methods (Rayleigh-Ritz) as the bridge to Sobolev spaces in Module 24.

## Derivations to see once (no shortcuts)

- Euler-Lagrange from $\delta S=0$ with fixed end-points.
- The Beltrami identity.
- Rayleigh quotient stationary at eigenfunctions.

## Pitfalls

- Treating a stationary point as a minimum without checking the second variation.
- Dropping boundary terms that fix the natural boundary conditions.
- Using constraints incorrectly when the constraint is non-integral.

## Gate questions

1. What is the difference between an essential and a natural boundary condition?
2. Why is a Lagrange multiplier a function when the constraint is local?
3. What fails when a conjugate point lies inside the interval?

## One-page cheat sheet contents

Euler-Lagrange; Beltrami; constraint recipe; Rayleigh quotient; Jacobi condition.

## Connections

- Forward link: Module 35 of the relativity guide (Einstein-Hilbert), Module 40 (gauge fixing), Module 24 (Sobolev and direct methods).
- Analytical mechanics Modules 03 and 19 do the same in physics terms.

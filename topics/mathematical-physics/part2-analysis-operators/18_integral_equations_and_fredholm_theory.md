# Module 18: Integral equations and Fredholm theory

**Books:** RHB chapter 23 (integral equations: 23.1 to 23.7, pp. 803 to 819); Courant and Hilbert vol. 1, chapter on linear integral equations; Kreyszig ch. 8 (Fredholm alternative); Arfken, Weber and Harris, integral equations chapter.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: the statements of the central theorems, with proofs of the key ones (contraction, Hilbert projection, spectral theorem for compact operators, Stone's theorem in outline). Peripheral proofs you read once and skip.  
**Verification status:** RHB section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Courant, Hilbert and Kreyszig are cited by chapter, from memory: confirm them. Exercise numbers are not pinned.

## Why this matters

- Many physics problems (scattering, Lippmann-Schwinger, gap equations in dense matter) are integral equations. The Fredholm theory says exactly when they are solvable.
- Integral equations turn the ODE/PDE boundary-value problem into an operator equation to which Module 17 applies.
- Neumann series is the mathematical form of perturbation expansion in scattering theory.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Convert $y''+\lambda y=f$, $y(0)=y(1)=0$ into a Fredholm equation of the second kind.
2. Solve a degenerate-kernel integral equation.
3. State the Fredholm alternative.
4. State the Hilbert-Schmidt expansion theorem.

## Prerequisites

Modules 08, 14 to 17.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Types of equation and closed-form methods

**A: read**
- RHB 23.1 to 23.4 (pp. 803 to 813): obtaining integral equations, types, operator notation and existence, separable kernels, transform methods, differentiation.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can classify an equation (Fredholm or Volterra, first or second kind)
- you can solve a separable-kernel and a convolution equation

### Session 2: Neumann series and Fredholm theory

**A: read**
- RHB 23.5 to 23.6 (pp. 813 to 816): Neumann series and Fredholm theory.
- Kreyszig ch. 8: Fredholm alternative.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the Neumann series and state its radius of convergence
- you can state the Fredholm alternative and say what it means for the homogeneous equation

### Session 3: Schmidt-Hilbert theory and physics

**A: read**
- RHB 23.7 (pp. 816 to 819): Schmidt-Hilbert theory.
- Courant and Hilbert vol. 1, ch. III (linear integral equations).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can expand a solution in the eigenfunctions of a symmetric kernel
- you can connect the Lippmann-Schwinger equation to a Neumann series

## Progress

- [ ] Session 1: Types of equation and closed-form methods
- [ ] Session 2: Neumann series and Fredholm theory
- [ ] Session 3: Schmidt-Hilbert theory and physics
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Fredholm and Volterra types; Neumann series; Fredholm alternative; Hilbert-Schmidt expansion.

**Should**
- Separable kernels; transform methods.

**Could**
- Singular integral equations (principal value).

## Derivations to see once (no shortcuts)

- The Neumann series for $y=f+\lambda Ky$ and its convergence criterion.
- Fredholm alternative in a degenerate-kernel case.
- Equivalence of a boundary-value problem and a Fredholm equation.

## Pitfalls

- Using Neumann series outside its radius of convergence.
- Forgetting to check the eigenvalue condition for solvability.
- Assuming symmetric kernels are always positive.

## Gate questions

1. What does the Fredholm alternative say about solvability?
2. Why do Volterra equations always have a unique solution?
3. How is the Neumann series a perturbation series?

## One-page cheat sheet contents

Types; Neumann series; Fredholm alternative; Hilbert-Schmidt theorem.

## Connections

- Forward: Module 21 (scattering and Kato-Rellich), Module 45 (dispersion relations).
- Backward: Module 08 (Green's functions) and Module 17.

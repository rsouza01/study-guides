# Module 05: The PDEs of physics: classification, characteristics, well-posedness

**Books:** RHB chapter 20 (PDEs: general and particular solutions); Courant and Hilbert vol. 1, chapters on vibration and eigenvalue problems; Figueiredo, Fourier analysis and PDE (USP list); Sagan, boundary value and eigenvalue problems (USP list).  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The four equations of this course are Laplace/Poisson, heat, wave and Schrödinger. You should know what boundary conditions each one needs and why.
- Well-posedness (existence, uniqueness, continuous dependence) separates equations that model physics from equations that merely look similar.
- Uniqueness arguments by energy methods return in Part II as weak-solution theory (Module 24).

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Classify $\partial_x^2u+2\partial_x\partial_yu+\partial_y^2u=0$ and $\partial_x^2u-\partial_y^2u=0$.
2. Prove uniqueness for the Dirichlet problem of Poisson's equation by the energy argument.
3. State d'Alembert's solution of the wave equation and what the characteristics are.
4. Explain why Cauchy data on a closed curve is not a good problem for Laplace's equation.

## Prerequisites

Modules 01 to 04.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: The equations and their physics

**A: read**
- RHB 20.1 (p. 676): wave, diffusion, Laplace, Poisson and Schrödinger equations.
- RHB 20.2 to 20.3 (pp. 680 to 693): general form of solution; general and particular solutions.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write each equation and name the physical situation that gives it
- you can find the general solution of a first-order linear PDE with characteristics

### Session 2: Wave and diffusion equations

**A: read**
- RHB 20.4 to 20.5 (pp. 693 to 699): d'Alembert's solution; diffusion by Fourier methods and the fundamental solution.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can solve the one-dimensional wave equation with initial data
- you can derive the heat kernel and say what it shows about propagation speed

### Session 3: Characteristics, classification, uniqueness

**A: read**
- RHB 20.6 (p. 699): characteristics and existence of solutions; classification into hyperbolic, parabolic, elliptic.
- RHB 20.7 (p. 705): uniqueness of solutions by the energy method.
- Courant and Hilbert vol. 1, selected pages on well-posed problems, for Hadamard's example.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can classify a second-order PDE and say which boundary or initial data it needs
- you can give Hadamard's example of ill-posedness
- you can carry out an energy-method uniqueness proof

## Progress

- [ ] Session 1: The equations and their physics
- [ ] Session 2: Wave and diffusion equations
- [ ] Session 3: Characteristics, classification, uniqueness
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Classification; characteristics; well-posedness; uniqueness by energy methods.

**Should**
- Heat kernel and fundamental solutions; d'Alembert solution; domain of dependence.

**Could**
- Method of characteristics for non-linear first-order PDEs.

## Derivations to see once (no shortcuts)

- The heat kernel from the Fourier transform.
- d'Alembert's solution from the characteristic coordinates.
- Uniqueness for the Poisson Dirichlet problem from $\int|\nabla w|^2=0$.

## Pitfalls

- Applying Dirichlet or Neumann data where Cauchy data is needed.
- Reading finite propagation speed into the heat equation.
- Forgetting that Neumann problems fix the solution only up to a constant.

## Gate questions

1. Why are elliptic problems posed on closed boundaries and hyperbolic ones as initial-value problems?
2. What does the energy argument assume about the boundary term?
3. How does well-posedness fail for the backward heat equation?

## One-page cheat sheet contents

Classification test; list of equations; d'Alembert and heat-kernel formulas; energy-method template.

## Connections

- Forward link: Modules 06 and 08; Module 24 (weak solutions).
- TOV and Poisson equations in Part V are elliptic or ODE reductions of the same structures.

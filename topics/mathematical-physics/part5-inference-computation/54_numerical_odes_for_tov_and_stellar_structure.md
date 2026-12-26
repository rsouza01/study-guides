# Module 54: Numerical ODEs for the TOV and stellar-structure equations

**Books:** Hairer, Nørsett and Wanner, Solving Ordinary Differential Equations I and II (from memory); Hairer, Lubich and Wanner, Geometric Numerical Integration (from memory); RHB 27.6 and 27.7 (differential equations and higher-order equations, pp. 1020 to 1030); Module 12 of this guide.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The TOV equations are a stiff-free but boundary-sensitive ODE system with a surface condition at an unknown radius. Getting the numerics right matters for mass-radius curves that feed into inference.
- Stability, error control and adaptive stepping are the practical skills; symplectic integrators are the right choice for Hamiltonian systems, as in HMC (Module 50).
- Interfaces between phases of an EOS create discontinuities that need careful event handling.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the order of the classical RK4 method.
2. State what A-stability means and give a stiff example.
3. Explain why a symplectic integrator has bounded energy error.
4. Describe how to locate the stellar surface with event handling.

## Prerequisites

Modules 02, 12, 53.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: One-step methods, order and stability

**A: read**
- RHB 27.6 (p. 1020): difference equations, Taylor, prediction-correction, Runge-Kutta; Hairer et al. vol. I (order conditions, stability).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive an order condition for a two-stage method
- you can state the absolute stability region of a method

### Session 2: Adaptive stepping, stiffness and implicit methods

**A: read**
- Hairer et al. vol. II (stiff problems); RHB 27.7 (higher-order equations).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can explain embedded error estimation and step-size control
- you can say when an implicit method is required

### Session 3: TOV integration and surface/phase-transition handling

**A: read**
- Your eos-tov-solver repository for the TOV equations; compact-objects guide on stellar structure; Module 53 for EOS interpolation.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can integrate TOV with an adaptive method and locate the surface by event handling
- you can state how a first-order phase transition in the EOS affects the integration

## Progress

- [ ] Session 1: One-step methods, order and stability
- [ ] Session 2: Adaptive stepping, stiffness and implicit methods
- [ ] Session 3: TOV integration and surface/phase-transition handling
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Order and stability; adaptive stepping; event handling; integration of TOV.

**Should**
- Implicit methods; symplectic integrators.

**Could**
- Boundary-value formulations (shooting versus collocation).

## Derivations to see once (no shortcuts)

- Order conditions of RK2.
- Embedded error estimate.
- Why leapfrog preserves a modified Hamiltonian.

## Pitfalls

- Using a fixed step near the surface where the density gradient is steep.
- Ignoring interpolation errors in the EOS table.
- Treating energy conservation as a test for non-Hamiltonian systems.

## Gate questions

1. Why can a high-order method be worse than a lower-order symplectic one for long integrations?
2. How does the surface condition turn TOV into a boundary-value-like problem?
3. How do EOS discontinuities show up in the numerical solution?

## One-page cheat sheet contents

RK order conditions; stability regions; adaptive step recipe; TOV event-handling checklist.

## Connections

- Backward: Modules 02, 12, 53. Forward: Module 55.
- Direct link: tov-solver and eos-tov-solver repositories.

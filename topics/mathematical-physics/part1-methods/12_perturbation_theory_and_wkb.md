# Module 12: Perturbation methods for ODEs and eigenvalue problems; WKB

**Books:** RHB 25.7 (WKB methods, p. 895); Bender and Orszag chapters 7 (perturbation series), 9 (boundary-layer theory), 10 (WKB), 11 (multiple-scale analysis); your analytical-mechanics Modules 15 and 20.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Every other book is cited by chapter or topic from memory: confirm it against your copy. Boas is cited by topic only. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Regular perturbation theory is time-independent QM; singular perturbation is what you need when the small parameter multiplies the highest derivative. WKB is the semiclassical bridge.
- Perturbation series are generally asymptotic (Module 42); you see here how they are built.
- Boundary layers and multiple scales return in stellar-surface and envelope calculations.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Compute the first-order shift of an eigenvalue of $-y''+\epsilon x^4y=\lambda y$ using Rayleigh-Schrödinger perturbation theory.
2. Find the outer and inner solutions of $\epsilon y''+y'+y=0$ and match them.
3. State the WKB approximation and the connection formula at a turning point.
4. Explain secular terms and how multiple scales removes them.

## Prerequisites

Modules 02, 07, 11.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Regular perturbation of ODEs and eigenvalues

**A: read**
- Bender and Orszag, ch. 7 (perturbation series), early sections.
- RHB 22.6 to 22.8 (variational estimates) as the complementary tool.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can build a regular perturbation expansion and identify when it breaks down
- you can compute first and second-order eigenvalue shifts

### Session 2: Singular perturbation, boundary layers, multiple scales

**A: read**
- Bender and Orszag, ch. 9 (boundary-layer theory) and ch. 11 (multiple-scale analysis).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can identify a boundary layer, find its width, and match inner to outer
- you can remove secular terms by multiple scales in a weakly non-linear oscillator

### Session 3: WKB and connection formulas

**A: read**
- RHB 25.7 (pp. 895 to 905): WKB methods; Bender and Orszag ch. 10.
- Analytical mechanics Module 15 (Bohr-Sommerfeld) for the physics.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the WKB solution and its validity condition
- you can derive Bohr-Sommerfeld quantisation from the connection formulas at two turning points

## Progress

- [ ] Session 1: Regular perturbation of ODEs and eigenvalues
- [ ] Session 2: Singular perturbation, boundary layers, multiple scales
- [ ] Session 3: WKB and connection formulas
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Regular and singular perturbation; boundary layers; WKB with turning points.

**Should**
- Multiple scales; matched asymptotic expansions.

**Could**
- Adiabatic invariants (analytical mechanics Module 20) as the classical counterpart.

## Derivations to see once (no shortcuts)

- WKB from the Riccati equation.
- Bohr-Sommerfeld from connection formulas.
- Rayleigh-Schrödinger first and second order.

## Pitfalls

- Using WKB across a turning point without a connection formula.
- Failing to match intermediate limits.
- Expanding in a parameter that is not small everywhere.

## Gate questions

1. Why does the small parameter of a boundary-layer problem multiply the highest derivative?
2. What is the validity condition of WKB in terms of the de Broglie wavelength?
3. Why do secular terms signal a failure of naive perturbation theory?

## One-page cheat sheet contents

Perturbation recipes; matching template; WKB formula and connection; Bohr-Sommerfeld.

## Connections

- Forward link: Module 21 (Kato-Rellich and analytic perturbation), Module 42 (large-order), Module 54 (stiffness and boundary layers in numerics).
- Backward link: analytical mechanics Modules 15 and 20.

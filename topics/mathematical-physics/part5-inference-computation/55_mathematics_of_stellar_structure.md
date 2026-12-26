# Module 55: Mathematics of stellar structure: TOV existence, Lane-Emden, pulsation as a Sturm-Liouville problem

**Books:** Chandrasekhar, Introduction to the Study of Stellar Structure (from memory) for Lane-Emden; Rendall and Schmidt (1991) on spherically symmetric static fluid bodies with a given EOS (from memory, unverified); Shapiro and Teukolsky and the compact-objects guide for the physics; Module 19 of this guide for the Sturm-Liouville side.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- This module closes the loop between the abstract analysis of Part II and the TOV equations at the centre of your research: when do solutions exist, are they unique, and what stability do they have.
- Radial pulsation of a star is a Sturm-Liouville problem; the sign of the lowest eigenvalue decides stability, which is the mathematical content of the $\partial M/\partial\rho_c$ stability criterion.
- Lane-Emden solutions give analytic checks for numerical codes.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the Lane-Emden equation from hydrostatic equilibrium and a polytropic EOS.
2. State the conditions for existence and uniqueness of TOV solutions with a given central density.
3. Write the radial-pulsation eigenproblem in Sturm-Liouville form.
4. State the connection between the turning points of $M(\rho_c)$ and stability.

## Prerequisites

Modules 02, 07, 19, 24, 54.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Lane-Emden and polytropes

**A: read**
- Chandrasekhar, the Lane-Emden chapters; Module 02 for the singular point at the origin.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the equation and the exact solutions for $n=0,1,5$
- you can find the surface radius and mass of a polytrope

### Session 2: TOV existence and uniqueness

**A: read**
- Rendall and Schmidt (from memory); Module 14 (Picard) and Module 24 (weak solutions) for the tools.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the conditions on the EOS for a unique solution
- you can describe the singularity at $r=0$ and the regularity condition

### Session 3: Stability and pulsations as Sturm-Liouville

**A: read**
- Shapiro and Teukolsky or the compact-objects guide: radial pulsation equation; Module 19.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write the radial-pulsation equation in Sturm-Liouville form and say what the lowest eigenvalue means
- you can relate the stability criterion to the mass-radius curve

## Progress

- [ ] Session 1: Lane-Emden and polytropes
- [ ] Session 2: TOV existence and uniqueness
- [ ] Session 3: Stability and pulsations as Sturm-Liouville
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Lane-Emden; TOV regularity at the centre; radial stability as an eigenvalue problem.

**Should**
- Existence and uniqueness theorem; Chandrasekhar limit from Lane-Emden $n=3$.

**Could**
- Non-radial modes.

## Derivations to see once (no shortcuts)

- The Lane-Emden equation.
- Regularity at the centre from the series solution.
- The pulsation equation in S-L form.

## Pitfalls

- Assuming a solution exists for any EOS.
- Misreading the stability criterion beyond the maximum mass.
- Forgetting the boundary condition at the surface for the pulsation problem.

## Gate questions

1. Why does the TOV equation have a regular singular point at $r=0$ and what selects the regular solution?
2. How does the sign of the lowest pulsation eigenvalue decide stability?
3. What does the Lane-Emden solution at $n=3$ give?

## One-page cheat sheet contents

Lane-Emden; TOV regularity; pulsation S-L form; stability criterion.

## Connections

- Backward: Modules 02, 07, 19, 24, 54. Forward: Module 58.
- Direct link: compact-objects guide and tov-solver.

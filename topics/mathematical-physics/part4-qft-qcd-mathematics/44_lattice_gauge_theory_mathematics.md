# Module 44: Lattice gauge theory: Wilson action, strong coupling, continuum limit

**Books:** Gattringer and Lang, Quantum Chromodynamics on the Lattice (from memory); Creutz, Quarks, Gluons and Lattices (from memory); Montvay and Münster (from memory); Module 31 (Haar integration) of this guide.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Lattice QCD is a mathematically well-defined regularisation: finite-dimensional integrals over a compact group with Haar measure.
- The strong-coupling expansion and confinement criteria (area law of the Wilson loop) are provable in the lattice setting.
- The finite-density sign problem is the barrier to simulating dense matter, i.e. neutron-star physics, from first principles.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define the Wilson plaquette action and show it has the correct classical continuum limit.
2. Compute the strong-coupling expansion of the plaquette expectation value to leading order.
3. Explain the area law as a confinement criterion.
4. Explain why the finite-density fermion determinant is complex.

## Prerequisites

Modules 31, 35, 38, 39.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: The lattice setup

**A: read**
- Gattringer and Lang, early chapters: gauge links, Wilson action, Haar-measure integrals; Module 31 for the integrals.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can show $S_W\to\int F^2$ as $a\to0$
- you can set up the Euclidean expectation value as a finite-dimensional integral

### Session 2: Strong coupling and confinement

**A: read**
- Gattringer and Lang or Creutz: strong-coupling expansion, area law, string tension.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the area law at strong coupling
- you can say why this does not prove confinement in the continuum limit

### Session 3: Fermions on the lattice and the sign problem

**A: read**
- Gattringer and Lang: Wilson and staggered fermions, Nielsen-Ninomiya theorem, the sign problem at finite density.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the Nielsen-Ninomiya theorem and what it forces
- you can explain the sign problem as a statement about the determinant

## Progress

- [ ] Session 1: The lattice setup
- [ ] Session 2: Strong coupling and confinement
- [ ] Session 3: Fermions on the lattice and the sign problem
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Wilson action; Haar integrals; strong coupling; Nielsen-Ninomiya; sign problem.

**Should**
- Continuum limit and scaling; reflection positivity on the lattice.

**Could**
- Chiral fermions on the lattice (domain wall, overlap).

## Derivations to see once (no shortcuts)

- The classical continuum limit of the plaquette action.
- The leading strong-coupling term of the plaquette.
- Why the fermion determinant is real only at zero chemical potential.

## Pitfalls

- Confusing the strong-coupling expansion with the continuum behaviour.
- Forgetting finite-volume and lattice-spacing effects.
- Treating the sign problem as a purely numerical nuisance.

## Gate questions

1. Why is the lattice a legitimate regularisation of QCD?
2. What does the area law imply?
3. Why is the sign problem fundamental to dense-matter calculations?

## One-page cheat sheet contents

Wilson action; strong-coupling plaquette; Nielsen-Ninomiya; sign-problem statement.

## Connections

- Backward: Modules 31, 35, 38, 39. Forward: Module 56 (Monte Carlo).
- Compact-star link: the sign problem is why dense QCD is constrained by effective theories and by observation.

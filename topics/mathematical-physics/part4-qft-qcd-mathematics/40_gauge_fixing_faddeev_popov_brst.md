# Module 40: Gauge fixing: Faddeev-Popov and BRST

**Books:** Weinberg, The Quantum Theory of Fields vol. 2, chapters 15 and 16 (from memory); Zinn-Justin (from memory); Folland ch. 9 (gauge fields); Tong QFT and gauge-theory notes; Nakahara on BRST (from memory).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The gauge orbit volume makes the naive path integral diverge. Faddeev-Popov divides it out and produces ghosts.
- BRST symmetry is the reason ghosts do not spoil unitarity and the reason renormalisation of gauge theories works.
- Gribov copies show that gauge fixing is not globally well defined, which is a reminder of the non-perturbative subtleties.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the Faddeev-Popov determinant for a gauge-fixing function.
2. Show the ghost action arises from exponentiating a determinant with Grassmann variables.
3. State the BRST transformation and show nilpotency on the fields.
4. Explain the Gribov problem in one paragraph.

## Prerequisites

Modules 33, 35, 39.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: The gauge orbit and the Faddeev-Popov trick

**A: read**
- Weinberg vol. 2 ch. 15; Tong's gauge-theory or QFT notes: gauge fixing.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can insert the identity $1=\Delta_{FP}\int dg\,\delta(f^g)$ and derive the ghost determinant
- you can write the covariant-gauge Lagrangian with ghosts

### Session 2: BRST symmetry

**A: read**
- Weinberg vol. 2 ch. 15 and 16; Nakahara (BRST cohomology).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can verify $s^2=0$ on gauge field and ghost
- you can state how BRST gives the physical Hilbert space as a cohomology

### Session 3: Gribov copies and limits of the method

**A: read**
- Zinn-Justin or Tong: Gribov ambiguity; lattice gauge fixing.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state what Gribov copies are
- you can say what it means for lattice QCD that no gauge fixing is needed

## Progress

- [ ] Session 1: The gauge orbit and the Faddeev-Popov trick
- [ ] Session 2: BRST symmetry
- [ ] Session 3: Gribov copies and limits of the method
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Faddeev-Popov determinant; ghosts; BRST transformation and nilpotency.

**Should**
- BRST cohomology; Slavnov-Taylor identities (statement).

**Could**
- Batalin-Vilkovisky formalism.

## Derivations to see once (no shortcuts)

- Faddeev-Popov from the orbit integral.
- $s^2=0$ on the ghost.
- Ghost determinant from a Grassmann Gaussian.

## Pitfalls

- Treating ghosts as physical particles.
- Forgetting that gauge-fixing breaks gauge invariance of the action but not of the physics.
- Neglecting Gribov copies in non-perturbative arguments.

## Gate questions

1. Why does the naive path integral diverge for a gauge theory?
2. How does BRST symmetry replace gauge invariance after gauge fixing?
3. Why is lattice QCD gauge-fixing-free?

## One-page cheat sheet contents

FP derivation steps; ghost Lagrangian; BRST rules; Gribov statement.

## Connections

- Backward: Modules 33, 35, 39. Forward: Modules 41, 43, 44.
- Klauber QCD guide chapters on QED rules and the QCD extension show the Feynman-rule consequences.

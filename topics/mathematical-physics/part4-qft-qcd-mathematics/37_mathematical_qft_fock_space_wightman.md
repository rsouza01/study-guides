# Module 37: Mathematical QFT: Fock space, operator-valued distributions, the Wightman axioms

**Books:** Folland, Quantum Field Theory: A Tourist Guide for Mathematicians, the section on multiparticle state spaces and chapter 5 (free quantum fields, 5.2 rigorous construction, 5.5 Wightman axioms); Dimock, Quantum Mechanics and Quantum Field Theory: A Mathematical Primer; TUM mathematical-QFT lecture notes, section on Wightman QFT; Reed and Simon vol. II.  
**Time:** 4 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- A quantum field is not a function but an operator-valued distribution. Modules 20 to 23 are what make that sentence precise.
- The Wightman axioms say what a relativistic QFT would be if it existed; knowing them lets you tell which statements in the physics literature are theorems and which are working assumptions.
- The free scalar field gives a complete rigorous example: Fock space, creation and annihilation operators, the Wightman functions.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Construct the bosonic Fock space over a one-particle Hilbert space.
2. Define the free scalar field as an operator-valued tempered distribution.
3. List the Wightman axioms.
4. Explain why $\phi(x)^2$ is not defined without regularisation.

## Prerequisites

Modules 20, 22, 23 and 28.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Fock space and second quantisation

**A: read**
- Folland, the section on multiparticle state spaces (it precedes chapter 5): symmetric and antisymmetric Fock space, creation and annihilation operators.
- Dimock, the chapters on bosons and fermions (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define the Fock space and the CCR/CAR on it
- you can express a one-body operator through $a^\dagger a$

### Session 2: The free scalar field

**A: read**
- Folland ch. 5.1 to 5.3 (scalar fields, the rigorous construction, Lagrangians and Hamiltonians).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can define $\phi(f)$ for a test function $f$ and show it is a self-adjoint operator on a dense domain
- you can compute the two-point function as a distribution

### Session 3: Wightman axioms and their consequences

**A: read**
- Folland 5.5 (the Wightman axioms); TUM Math-lecture1 (Wightman QFT).
- Streater and Wightman, PCT, Spin and Statistics and All That (from memory, unverified).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state each axiom and what it encodes physically
- you can state the reconstruction of the field from Wightman functions

## Progress

- [ ] Session 1: Fock space and second quantisation
- [ ] Session 2: The free scalar field
- [ ] Session 3: Wightman axioms and their consequences
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Fock space; free scalar field as a distribution; Wightman axioms; two-point function.

**Should**
- CAR and fermion Fock space; spin-statistics (statement).

**Could**
- Haag-Kastler algebraic formulation (overview).

## Derivations to see once (no shortcuts)

- Fock space from the symmetric tensor algebra.
- The two-point function as a distribution with the $i\varepsilon$ prescription.
- Why the field at a point is not an operator.

## Pitfalls

- Treating $\phi(x)$ as an operator at a point.
- Assuming Wightman axioms hold for interacting theories in $d=4$ (they are not known to).
- Forgetting the vacuum and spectrum conditions.

## Gate questions

1. Why must fields be smeared with test functions?
2. What does the spectrum condition say, and how does it relate to causality and analyticity?
3. Which axioms fail naively for gauge theories?

## One-page cheat sheet contents

Fock space definitions; $\phi(f)$; the two-point function; list of axioms.

## Connections

- Backward: Modules 20 to 23, 28. Forward: Modules 38, 39.
- Klauber QCD guide chapters 3a to 3d do the same material at the physics level.

# Module 35: Grassmann variables and Berezin integration

**Books:** Folland, QFT: Tourist Guide, chapter on path integrals (chapter 8) and the sections on fermions; Zinn-Justin, Quantum Field Theory and Critical Phenomena, the chapter on fermionic path integrals (from memory); Tong QFT notes on fermion path integrals.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you state the theorems and see why they hold; proofs are done where they build your picture of the structure.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Exercise numbers are not pinned, because exercises are written later. Cross-references to your relativity guide are to modules that exist in your repository.

## Why this matters

- Fermions in a path integral are Grassmann-valued fields. The rules of Berezin integration look strange until you see that they are the only ones that preserve the structure.
- Gaussian Grassmann integrals produce determinants, and determinants of the Dirac operator are the heart of lattice QCD.
- The fermionic Wick theorem is the Grassmann analogue of the bosonic one you need in Module 39.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define a Grassmann algebra and its integration rules.
2. Compute $\int d\bar\theta\,d\theta\,e^{-\bar\theta a\theta}$.
3. State the Gaussian Grassmann integral with sources.
4. Explain why Grassmann integration behaves like differentiation.

## Prerequisites

Modules 25, 29.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Grassmann algebra and Berezin integration

**A: read**
- Zinn-Justin (fermionic integrals chapter); Folland, chapter 8 and the Berezin section.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state the integration rules and the change-of-variables rule with the inverse Jacobian
- you can compute simple Grassmann integrals

### Session 2: Gaussian Grassmann integrals and determinants

**A: read**
- Zinn-Justin; Tong QFT notes.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the determinant from the Grassmann Gaussian
- you can derive the fermionic Wick theorem

### Session 3: Fermion path integrals and the Dirac determinant

**A: read**
- Tong QFT notes; Folland ch. 8 on the fermion path integral.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write the generating functional of free fermions and obtain the propagator
- you can say why $\det(\slashed D+m)$ is the object lattice QCD must compute

## Progress

- [ ] Session 1: Grassmann algebra and Berezin integration
- [ ] Session 2: Gaussian Grassmann integrals and determinants
- [ ] Session 3: Fermion path integrals and the Dirac determinant
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Grassmann algebra; Berezin rules; Gaussian integral; Wick theorem for fermions.

**Should**
- Dirac determinant; Pfaffian for Majorana.

**Could**
- Supermanifolds.

## Derivations to see once (no shortcuts)

- The Gaussian Grassmann integral gives $\det A$.
- The inverse Jacobian rule.
- Fermionic Wick theorem from the generating functional.

## Pitfalls

- Using bosonic change-of-variables formulas.
- Forgetting the sign when reordering Grassmann factors.
- Confusing Berezin integration with Lebesgue integration.

## Gate questions

1. Why is the Jacobian of a Grassmann change of variables inverted?
2. Why does fermion integration produce a determinant and bosonic integration its inverse?
3. What is the role of the Pfaffian?

## One-page cheat sheet contents

Berezin rules; Gaussian formulas; Wick theorem; Dirac determinant.

## Connections

- Forward: Modules 39, 40, 44, 56. Backward: Module 29.

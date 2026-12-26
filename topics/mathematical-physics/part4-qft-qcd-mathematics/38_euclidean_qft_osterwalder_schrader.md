# Module 38: Euclidean field theory: Schwinger functions and Osterwalder-Schrader reconstruction

**Books:** TUM mathematical-QFT lecture notes (later lectures, if they cover Euclidean theory: not checked); Glimm and Jaffe, Quantum Physics: A Functional Integral Point of View (from memory); Dimock, the Euclidean chapters; Folland, ch. 8 (path integrals), discussion of Wick rotation; Simon, The $P(\varphi)_2$ Euclidean Quantum Field Theory (from memory).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Wick rotation is the standard device that turns oscillatory path integrals into positive measures. The Osterwalder-Schrader theorem says when Euclidean data define a Minkowski theory.
- Lattice gauge theory (Module 44) lives in Euclidean space; this is why it can be simulated at all.
- Reflection positivity is the Euclidean shadow of unitarity.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define Schwinger functions as analytic continuations of Wightman functions.
2. State the Osterwalder-Schrader axioms.
3. Explain reflection positivity.
4. Explain why the Euclidean free scalar field is a Gaussian measure.

## Prerequisites

Modules 16, 37.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: From Minkowski to Euclid

**A: read**
- Dimock and Glimm-Jaffe (from memory): analytic continuation of Wightman functions; Schwinger functions. TUM notes if they cover it.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can continue the two-point function to imaginary time and identify the Euclidean propagator
- you can state when analytic continuation exists

### Session 2: Osterwalder-Schrader axioms

**A: read**
- Glimm and Jaffe (reflection positivity, reconstruction); Dimock.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state reflection positivity and what it gives
- you can state the reconstruction theorem

### Session 3: Gaussian measures and the free field

**A: read**
- Dimock and Simon: the free Euclidean field as a Gaussian measure on distributions; link to Module 39.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can construct the Gaussian measure with covariance $(-\Delta+m^2)^{-1}$
- you can say why it lives on distributions, not functions

## Progress

- [ ] Session 1: From Minkowski to Euclid
- [ ] Session 2: Osterwalder-Schrader axioms
- [ ] Session 3: Gaussian measures and the free field
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Schwinger functions; OS axioms; reflection positivity; Gaussian free field.

**Should**
- Wick rotation conditions; link to thermal field theory.

**Could**
- $P(\varphi)_2$ construction (overview).

## Derivations to see once (no shortcuts)

- The Euclidean propagator from the Minkowski one.
- Reflection positivity for the free field.
- Covariance of the Gaussian free field.

## Pitfalls

- Assuming Wick rotation is always legitimate.
- Forgetting that reflection positivity is what gives a positive-norm Hilbert space.
- Treating the Euclidean field as a function.

## Gate questions

1. Why does the Euclidean theory have a positive measure when the Minkowski path integral does not?
2. What does reflection positivity encode?
3. Why is the Gaussian free field supported on distributions?

## One-page cheat sheet contents

OS axioms; reflection positivity; Gaussian measure statement; Wick rotation conditions.

## Connections

- Backward: Module 37. Forward: Modules 39, 44.
- Compact-star link: finite-temperature and finite-density field theory rely on the Euclidean formalism.

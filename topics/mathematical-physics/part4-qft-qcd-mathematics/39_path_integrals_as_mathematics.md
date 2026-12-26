# Module 39: Path integrals as mathematics: Wiener measure, Feynman-Kac, Gaussian integrals, Wick's theorem

**Books:** Folland ch. 8 (path integrals, seen in the search results as a sketch of the sum-over-histories approach); Simon, Functional Integration and Quantum Physics (from memory); Zinn-Justin, Quantum Field Theory and Critical Phenomena, path-integral chapters (from memory); your analytical-mechanics Module 16 (action to wavefunction); Module 11 of this guide.  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- The Feynman path integral is not a Lebesgue integral over paths. The Wiener measure and the Feynman-Kac formula are its rigorous Euclidean cousins.
- Gaussian integrals and Wick's theorem are the algebraic engine of perturbation theory.
- Stationary phase of Module 11 is the classical limit of the oscillatory integral.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define Wiener measure and state the Feynman-Kac formula.
2. Compute a Gaussian integral with sources and derive Wick's theorem.
3. Explain why Lebesgue measure on path space does not exist.
4. State what the stationary-phase approximation gives for the path integral.

## Prerequisites

Modules 11, 16, 38.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Gaussian integrals and Wick's theorem

**A: read**
- Zinn-Justin, Gaussian integrals and perturbation theory chapters; Folland ch. 8.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive Wick's theorem from the generating function
- you can compute $\langle x^{2n}\rangle$ for a Gaussian

### Session 2: Wiener measure and Feynman-Kac

**A: read**
- Simon, Functional Integration: Wiener measure, Feynman-Kac formula.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Feynman-Kac for $e^{-tH}$ with $H=-\frac12\Delta+V$
- you can explain how the heat kernel is a Wiener integral

### Session 3: Oscillatory integrals and the classical limit

**A: read**
- Analytical mechanics Module 16; Module 11 of this guide (stationary phase); Folland ch. 8 on the Feynman integral.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive the leading semiclassical approximation from stationary phase
- you can state why the real-time integral is only defined as a limit or in a regularised sense

## Progress

- [ ] Session 1: Gaussian integrals and Wick's theorem
- [ ] Session 2: Wiener measure and Feynman-Kac
- [ ] Session 3: Oscillatory integrals and the classical limit
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Gaussian integrals; Wick's theorem; Wiener measure; Feynman-Kac.

**Should**
- Semiclassical limit; Trotter product formula.

**Could**
- Cameron-Martin theorem.

## Derivations to see once (no shortcuts)

- Wick's theorem from the generating function.
- Feynman-Kac via Trotter.
- Stationary-phase leading term for the propagator.

## Pitfalls

- Assuming path-integral measure exists in real time.
- Dropping the Van Vleck determinant.
- Mixing time-ordering conventions.

## Gate questions

1. Why is Wiener measure supported on continuous but nowhere-differentiable paths?
2. Why can Euclidean path integrals be rigorous when real-time ones are not?
3. What makes the Gaussian case exactly solvable?

## One-page cheat sheet contents

Gaussian formulas; Wick theorem; Feynman-Kac; Trotter statement.

## Connections

- Backward: Modules 11, 16, 38. Forward: Modules 40, 44.
- Klauber QCD guide chapter 18 (path integrals) is the physics-level counterpart.

# Module 42: Asymptotic series, Borel summation and large-order perturbation theory

**Books:** Bender and Orszag, chapter 8 (summation of series, from memory); Zinn-Justin, large-order behaviour (from memory); Le Guillou and Zinn-Justin, Large-Order Behaviour of Perturbation Theory (from memory); Mariño, Instantons and Large N (from memory).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Level:** Rigour level for this part: you learn what is proved, what is conjectured and what is only heuristic. Woit's Columbia notes make the same point: many interesting quantum field theories still resist a rigorous formulation, so the aim is a clear map, not a full axiomatisation.  
**Verification status:** All book references here are by chapter or topic, from memory, except where marked as seen in the search results (Folland's table of contents, the TUM lectures, Dimock's front matter): confirm each against your copy. None of these books is in your repository yet. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Perturbation series in QED and QCD diverge. Borel summation explains in what sense they still define the answer, and renormalons explain what limits their accuracy.
- Large-order behaviour is governed by instantons (Module 33), which ties this module to topology.
- The same divergence appears in the Sommerfeld expansion of your thermo-statmech guide, so you already have the simple model.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Show that the series $\sum(-1)^nn!\,x^n$ diverges and compute its Borel transform.
2. Define Borel summability and give a case where Borel summation fails.
3. Explain the large-order behaviour of the quartic anharmonic oscillator.
4. State what a renormalon is.

## Prerequisites

Modules 10, 11, 12, 33.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Divergent series and Borel summation

**A: read**
- Bender and Orszag ch. 8: Padé, Borel, Euler summation; Module 11 of this guide.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute the Borel transform and sum a simple series
- you can state Watson's theorem on Borel summability

### Session 2: Large-order behaviour and instantons

**A: read**
- Le Guillou and Zinn-Justin or Zinn-Justin: Lipatov argument; large-order of the anharmonic oscillator.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can describe how the instanton action sets the growth rate $n!\,A^{-n}$
- you can state the Bender-Wu result in qualitative terms

### Session 3: Renormalons and resurgence (orientation)

**A: read**
- Mariño, Instantons and Large N (from memory); Dunne and Ünsal reviews on resurgence (unverified).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state what renormalon ambiguity means for perturbative QCD
- you can describe the resurgence idea in one paragraph

## Progress

- [ ] Session 1: Divergent series and Borel summation
- [ ] Session 2: Large-order behaviour and instantons
- [ ] Session 3: Renormalons and resurgence (orientation)
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Borel transform and summability; large-order and instantons.

**Should**
- Padé approximants; renormalons.

**Could**
- Resurgence and trans-series.

## Derivations to see once (no shortcuts)

- Borel transform of $\sum n!\,x^n$.
- Lipatov's large-order estimate in outline.
- Optimal truncation of an asymptotic series.

## Pitfalls

- Treating the divergence as a failure of the theory rather than of the series.
- Resumming without checking Borel summability conditions.
- Ignoring the role of instanton-anti-instanton pairs.

## Gate questions

1. Why do the perturbation series of QCD diverge factorially?
2. What does non-Borel summability imply about non-perturbative ambiguities?
3. How does the instanton action fix the growth rate?

## One-page cheat sheet contents

Borel transform and Watson theorem; large-order formula; renormalon statement.

## Connections

- Backward: Modules 10 to 12, 33. Forward: Module 43.
- Compact-star link: perturbative QCD input at high density has a limited accuracy governed by these effects.

# Module 51: Nested sampling and evidence computation

**Books:** Skilling's nested-sampling papers (from memory); MacKay's chapters on Monte Carlo and model comparison (from memory); the NEoST package paper and the EOS-inference papers listed in the search results as worked applications of nested sampling to the neutron-star EOS; Buchner's PyMultiNest (from memory).  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** All book references here are by chapter or topic, from memory (none of these books is in your repository yet): confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Nested sampling computes the Bayesian evidence and posterior samples together. It is the method used by several EOS-inference codes, including the NEoST package and analyses using PyMultiNest or dynesty/bilby.
- It handles multi-modal and degenerate posteriors better than a basic MCMC, which is relevant to EOS parameter spaces.
- The mathematics is a change of variables from the parameter space to the cumulative prior volume.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Derive the nested-sampling estimate of the evidence from the volume transformation.
2. Explain how the prior volume shrinks at each iteration.
3. State the standard error estimate of the evidence.
4. Describe how constrained sampling inside the likelihood contour is done in practice.

## Prerequisites

Modules 16, 49, 50.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: The method

**A: read**
- Skilling (nested sampling): the 1D integral over prior volume; shrinkage of live points.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive $Z=\int L\,dX$ and the shrinkage $\ln X_i\approx-i/N$
- you can write the algorithm in pseudocode

### Session 2: Practical implementations and limits

**A: read**
- PyMultiNest and dynesty documentation topics; MacKay, evidence computation chapter (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can describe ellipsoidal decomposition and slice sampling at a high level
- you can say what dimensionality limits apply

### Session 3: Applications in neutron-star EOS inference

**A: read**
- NEoST JOSS paper; the Bayesian EOS papers listed in the search results.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state what is sampled (EOS parameters, mass distribution) and what the likelihood includes (NICER, GW, radio pulsars)
- you can say how the evidence supports model comparison between EOS parameterisations

## Progress

- [ ] Session 1: The method
- [ ] Session 2: Practical implementations and limits
- [ ] Session 3: Applications in neutron-star EOS inference
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Evidence integral as 1D prior-volume integral; shrinkage; error estimate.

**Should**
- Constrained sampling methods; model comparison use.

**Could**
- Dynamic nested sampling.

## Derivations to see once (no shortcuts)

- Evidence as an integral over prior volume.
- Expected shrinkage per iteration.
- Error estimate via information $H$.

## Pitfalls

- Setting too few live points for multi-modal problems.
- Misreading the evidence when the prior range is arbitrary.
- Ignoring the termination criterion's effect on the evidence.

## Gate questions

1. Why does nested sampling turn a multidimensional integral into a one-dimensional one?
2. How does the number of live points control the error?
3. What does the evidence depend on that the posterior does not?

## One-page cheat sheet contents

Algorithm; shrinkage; evidence formula; error estimate.

## Connections

- Backward: Modules 49, 50. Forward: Module 58.
- Link: tov-solver and EOS-inference code in your repository.

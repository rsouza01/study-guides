# Module 50: Markov chains and MCMC: convergence, mixing, Hamiltonian Monte Carlo

**Books:** RHB 27.4 (Monte Carlo methods, p. 1000); Brooks et al., Handbook of Markov Chain Monte Carlo (from memory); Neal, MCMC using Hamiltonian dynamics (from memory); Betancourt, A Conceptual Introduction to Hamiltonian Monte Carlo (from memory); analytical mechanics Modules 08 to 10 (symplectic structure).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- MCMC is the workhorse of posterior sampling. You need to know when a chain is correct, when it has converged, and how to tell.
- Hamiltonian Monte Carlo is symplectic mechanics applied to sampling: the leapfrog integrator you coded in analytical mechanics Module 01 is the engine.
- Detailed balance, ergodicity and mixing time are the properties that decide whether a sampler can be trusted.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State detailed balance and show it implies a stationary distribution.
2. State the Metropolis-Hastings acceptance rule.
3. Explain why leapfrog integration preserves the volume in phase space and why that matters for HMC.
4. Define the effective sample size.

## Prerequisites

Modules 16, 48, 49; analytical-mechanics Modules 07 to 09.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Markov chains and stationary distributions

**A: read**
- Feller vol. I (Markov chains, from memory); Brooks et al., opening chapters.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state existence and uniqueness of a stationary distribution for an irreducible aperiodic finite chain
- you can prove that detailed balance implies stationarity

### Session 2: Metropolis-Hastings and Gibbs

**A: read**
- Brooks et al., the chapters on Metropolis-Hastings and Gibbs; RHB 27.4 for the Monte Carlo idea.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can implement Metropolis-Hastings for a two-dimensional Gaussian and tune the step size
- you can say why the acceptance rate must not be too high or too low

### Session 3: Hamiltonian Monte Carlo and diagnostics

**A: read**
- Neal; Betancourt: HMC, leapfrog, reversibility and volume preservation.
- Brooks et al., diagnostics: $\hat R$, autocorrelation, effective sample size.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can explain why HMC accepts with high probability and explore efficiently
- you can compute an autocorrelation time and an effective sample size

## Progress

- [ ] Session 1: Markov chains and stationary distributions
- [ ] Session 2: Metropolis-Hastings and Gibbs
- [ ] Session 3: Hamiltonian Monte Carlo and diagnostics
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Detailed balance; Metropolis-Hastings; autocorrelation and effective sample size; HMC.

**Should**
- Gibbs sampling; convergence diagnostics; mixing-time bounds.

**Could**
- No-U-turn sampler; parallel tempering.

## Derivations to see once (no shortcuts)

- Stationarity from detailed balance.
- Why leapfrog preserves volume (Jacobian determinant equals one).
- Integrated autocorrelation time.

## Pitfalls

- Reporting results from a chain without checking convergence.
- Tuning step sizes from a short pilot and not validating.
- Trusting a single chain on a multi-modal posterior.

## Gate questions

1. What does detailed balance guarantee and what does it not?
2. Why does the Jacobian determinant of the leapfrog map matter for HMC?
3. Why do multi-modal posteriors defeat naive MCMC?

## One-page cheat sheet contents

Detailed balance; MH rule; HMC algorithm; diagnostics list.

## Connections

- Backward: Modules 16, 48, 49; analytical-mechanics Modules 07 to 09. Forward: Modules 51, 56.
- Your TOV and EOS code in the eos-tov-solver repository is the natural testbed.

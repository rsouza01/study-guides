# Module 49: Bayesian inference: priors, likelihoods, evidence, model comparison, hierarchical models

**Books:** RHB chapter 31 (statistics, 31.1 to 31.7, pp. 1221 to 1298, especially 31.5 on the maximum-likelihood method and its Bayesian interpretation); Sivia and Skilling, Data Analysis: A Bayesian Tutorial (from memory); Gelman et al., Bayesian Data Analysis (from memory); MacKay, Information Theory, Inference, and Learning Algorithms (from memory).  
**Time:** 3 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Neutron-star equation-of-state work is Bayesian inference: a parametric or Gaussian-process EOS prior, a likelihood from NICER, gravitational-wave and radio data, and a posterior sampled numerically. The recent EOS papers in the search results describe exactly this chain.
- Priors matter. One paper in the search results was explicitly about hidden priors in EOS inference, which is a reminder to treat the prior as part of the model.
- Hierarchical models are how mass distributions and EOS parameters are inferred jointly.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. State Bayes' theorem for parameters and data and name each term.
2. Compute the posterior for a Gaussian mean with a Gaussian prior.
3. Define the Bayesian evidence and the Bayes factor.
4. Explain what a hierarchical model adds.

## Prerequisites

Module 48.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Likelihood, priors and posteriors

**A: read**
- RHB 31.5 (pp. 1255 to 1271): maximum-likelihood method and its Bayesian interpretation.
- Sivia and Skilling, opening chapters (from memory).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can write posterior $\propto$ likelihood $\times$ prior and compute it in a conjugate case
- you can compare maximum-likelihood and Bayesian estimates

### Session 2: Evidence, model comparison, Occam factors

**A: read**
- MacKay, the chapters on model comparison (from memory); Gelman et al. on Bayes factors.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute a Bayes factor in a simple case and explain the Occam factor
- you can say why the evidence needs a proper prior

### Session 3: Hierarchical models and priors in practice

**A: read**
- Gelman et al., hierarchical-model chapters (from memory).
- EOS-inference papers from the search results (Biswas et al., Kedia et al.): read the abstracts and the methods sections.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can describe a hierarchical model for a population of neutron-star masses
- you can state how a prior can bias an EOS inference

## Progress

- [ ] Session 1: Likelihood, priors and posteriors
- [ ] Session 2: Evidence, model comparison, Occam factors
- [ ] Session 3: Hierarchical models and priors in practice
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Bayes' theorem; conjugate priors; evidence; Bayes factors.

**Should**
- Hierarchical models; prior sensitivity.

**Could**
- Empirical Bayes; Jeffreys priors.

## Derivations to see once (no shortcuts)

- The Gaussian-Gaussian posterior.
- The Occam factor from a Laplace approximation of the evidence.
- Jeffreys prior from the Fisher information.

## Pitfalls

- Reporting a posterior without stating the prior.
- Comparing models by maximum likelihood alone.
- Using improper priors in evidence calculations.

## Gate questions

1. Why does the evidence penalise complex models?
2. What does the prior contribute when the data are weak?
3. How does hierarchical modelling change the inference on a single object?

## One-page cheat sheet contents

Bayes formula; conjugate Gaussian result; evidence; Bayes factor; hierarchical model template.

## Connections

- Backward: Module 48. Forward: Modules 50 to 52, 58.
- Link: compact-objects Module on mass-radius inference.

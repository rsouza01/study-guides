# Module 57: Information theory, Fisher information and model selection

**Books:** MacKay, Information Theory, Inference, and Learning Algorithms (from memory); RHB 31.3 (Fisher's inequality, p. 1229) and 31.5 (maximum likelihood); Cover and Thomas, Elements of Information Theory (from memory); Module 49 of this guide.  
**Time:** 2 weeks. A week is two sessions of 2 to 3 hours.  
**Verification status:** Riley, Hobson and Bence (RHB) section numbers and printed pages are checked against the table of contents of your 3rd edition (PDF page = printed page + 30). Other books are cited by chapter or topic, from memory: confirm each against your copy. Papers named from the search results are cited by topic. Exercise numbers are not pinned, because exercises are written later.

## Why this matters

- Fisher information quantifies how much data constrains parameters and underlies the Cramér-Rao bound and Jeffreys priors.
- KL divergence and entropy appear in thermodynamics, in model comparison and in variational inference.
- Information criteria (AIC, BIC) are quick alternatives to the evidence for model selection.

## Skip-test (40 minutes, cheat sheet allowed)

Run this first. Log every item you miss: those items, and only those, set how much time the rest of the module needs. If you can do all of them with understanding, skim the module and go to the gate questions.

1. Define the Fisher information matrix and state the Cramér-Rao bound.
2. Define KL divergence and show it is non-negative.
3. State AIC and BIC and what each approximates.
4. Explain what Jeffreys' prior is.

## Prerequisites

Modules 48, 49.

## Sniper map: what to read, session by session

Exercises live in separate sheets that are written when you start the module (folder `exercises/`). Until then, each session lists only the reading and the understanding checks; the *Do* and *Book problems* columns of your other guides return with the sheets.

### Session 1: Fisher information and Cramér-Rao

**A: read**
- RHB 31.3 (p. 1229): consistency, bias, efficiency, Fisher's inequality.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can compute the Fisher information for a Gaussian model
- you can state the Cramér-Rao bound and when it is attained

### Session 2: Entropy and KL divergence

**A: read**
- MacKay, entropy and divergences chapters; Cover and Thomas.

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can state Gibbs' inequality
- you can connect KL divergence to the evidence and to variational inference

### Session 3: Model selection criteria

**A: read**
- MacKay, model comparison; any statistics text on AIC and BIC (topic-level).

**B: do**
- Exercise sheet for this session: pending (written when you start the module).

**Done when**
- you can derive BIC as a large-sample approximation of the evidence
- you can say when information criteria are not appropriate compared with the full evidence

## Progress

- [ ] Session 1: Fisher information and Cramér-Rao
- [ ] Session 2: Entropy and KL divergence
- [ ] Session 3: Model selection criteria
- [ ] Gate questions answered with understanding (cheat sheet allowed)

## Detailed topics (checklist)

**Must**
- Fisher information; Cramér-Rao; KL divergence; Jeffreys prior.

**Should**
- AIC and BIC; variational inference idea.

**Could**
- Information geometry.

## Derivations to see once (no shortcuts)

- Cramér-Rao from the Cauchy-Schwarz inequality.
- Gibbs' inequality.
- BIC from the Laplace approximation.

## Pitfalls

- Using AIC or BIC where priors matter.
- Interpreting KL divergence as a metric.
- Applying Cramér-Rao to biased estimators without care.

## Gate questions

1. Why does the Fisher information set a lower bound on variance?
2. Why is KL divergence not symmetric?
3. What does BIC approximate?

## One-page cheat sheet contents

Fisher formula; Cramér-Rao; KL and Gibbs; AIC and BIC statements.

## Connections

- Backward: Modules 48, 49, 56. Forward: Module 58.
- Thermo-statmech Module 06 (entropy) is the physical counterpart.

# Module 02, Session 4: index notation, exercises

Self-check for Session 4. Books, notes and your cheat sheet are all fair game, and there is no clock.

**Read first:** Riley §26.1, §26.3, §26.8 (pp. 928 to 944). The ODE kit (Riley §15.1 and §17.4) is read-only and has no exercises here. The study file is `02_math_patch_deltas_contours_fourier.md`.

**Notation:** repeated indices are summed; $`(\nabla\times\mathbf A)_i=\epsilon_{ijk}\partial_jA_k`$.

## Book problems

Riley exercises: odd numbers have worked solutions in the Student Solution Manual. The Chapter 26 exercises are on pp. 977 to 980.

| Tier | Problem | What it asks |
| --- | --- | --- |
| Must | Riley 26.1 | Cartesian-tensor definition: basic properties |
| Must | Riley 26.6 | vector identities by tensor methods (even number: no worked solution) |
| Should | Riley 26.5 | the quotient law |
| Could | Riley 26.9 | determinant identity with $`\epsilon_{ijk}`$ |

## Module exercises

### Exercise 10: index notation

**Where to read:** Riley §26.1, §26.3, §26.8.

**Statement.** Using $`\epsilon_{ijk}`$ and $`\delta_{ij}`$, prove:

- (a) $`\nabla\cdot(\mathbf A\times\mathbf B)=\mathbf B\cdot(\nabla\times\mathbf A)-\mathbf A\cdot(\nabla\times\mathbf B)`$
- (b) $`\nabla\times(\nabla\times\mathbf A)=\nabla(\nabla\cdot\mathbf A)-\nabla^2\mathbf A`$

**Hint.**

- (a) Write $`\partial_i(\epsilon_{ijk}A_jB_k)`$ and use the product rule. The two terms are $`B_k\epsilon_{kij}\partial_iA_j`$ and $`-A_j\epsilon_{jik}\partial_iB_k`$ after cyclic relabelling; recognise each as a curl.
- (b) Write the $`i`$-th component as $`\epsilon_{ijk}\partial_j\epsilon_{klm}\partial_lA_m`$, move to $`\epsilon_{kij}\epsilon_{klm}`$ and use $`\epsilon_{kij}\epsilon_{klm}=\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl}`$.

**Expected results.** The two identities as stated. In (b) the surviving terms are $`\partial_i\partial_jA_j`$ and $`\partial_j\partial_jA_i`$.

## Done when

- both index-notation identities are proved with $`\epsilon_{ijk}`$
- you can say why the order of the two derivatives matters in the second identity

## Progress

- [ ] Riley 26.1
- [ ] Riley 26.6
- [ ] Exercise 10
- [ ] Riley 26.5 (Should)
- [ ] Riley 26.9 (Could)

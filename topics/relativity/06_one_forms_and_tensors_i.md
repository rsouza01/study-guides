# Module 06: One-forms and the idea of a tensor (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §3.1 to 3.4  
**Second voice:** Carroll §1.5 to 1.6 (pp. 18 to 25)  
**Time:** 1 to 2 weeks (3 to 5 sessions). The conceptual hinge of Part I.

## Why this matters

A **tensor is a machine**: a linear map that eats vectors and one-forms and returns a number, independent of any coordinates. Schutz introduces it exactly this way (§3.2), then builds the **one-form** (the dual of a vector, a "stack of surfaces", §3.3) and the $\binom{0}{2}$ tensor (§3.4). The change of viewpoint from "arrays of components with transformation laws" to "linear maps" is the step that makes curved space tractable in Part II, and it is the entry point to Part III, where the same definitions are applied on manifolds. Do not rush it.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Define a one-form as a linear map on vectors, and compute $\tilde p(\mathbf A)$ for $\tilde p=(1,2,0,-1)$ and $\mathbf A=(3,1,0,2)$.
2. Show that the components of a one-form transform with the *inverse* of the vector matrix, using $\tilde p(\mathbf A)$ invariance.
3. Compute the gradient one-form $\tilde{\mathrm d}f$ of $f=x^2t$ and explain why it is a one-form, not a vector.
4. State what a $\binom{0}{2}$ tensor is and give the metric as the example.

## Prerequisites

Module 04 (vectors, transformation matrices) and Module 05.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §3.1 to 3.2 (the metric tensor; definition of tensors) | 56 to 58 | 74 to 76 |
| Schutz, *A First Course in GR* (2nd ed.) | §3.3 (the $inom01$ tensors: one-forms) | 58 to 66 | 76 to 84 |
| Schutz, *A First Course in GR* (2nd ed.) | §3.4 (the $inom02$ tensors) | 66 to 68 | 84 to 86 |
| Carroll, *Spacetime and Geometry* | §1.5 (dual vectors, one-forms) and §1.6 (tensors) | 18 to 25 | 33 to 40 |

## Topic checklist

- The definition of a tensor of type $\binom MN$ as a linear function of $M$ one-forms and $N$ vectors; components $T^{\alpha\ldots}{}_{\beta\ldots}=T(\tilde\omega^\alpha,\ldots,\mathbf e_\beta,\ldots)$.
- One-forms: the vector space of one-forms; the basis $\tilde\omega^\alpha$ with $\tilde\omega^\alpha(\mathbf e_\beta)=\delta^\alpha{}_\beta$; geometric picture as surfaces.
- The gradient $\tilde{\mathrm d}\phi$ with components $\partial_\alpha\phi$; transformation of one-form components; the directional derivative $\partial_{\mathbf A}\phi=\tilde{\mathrm d}\phi(\mathbf A)$.
- $\binom02$ tensors: components $f_{\alpha\beta}$, symmetric and antisymmetric parts, the outer product $\tilde p\otimes\tilde q$.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 3 (printed p. 77): **1, 3, 4, 6, 9, 10, 13, 14.**
- **Core (complete the module):** Schutz Ch. 3: **2, 5, 7, 8, 11, 12, 15, 16, 17.**
- **Stretch:** Schutz Ch. 3: **22** (what if one-forms had been defined first?). Carroll Ch. 1: **6, 7.**
- **Skip on the first pass:** Schutz Ch. 3 exercises 18 to 34 belong to Module 07.

Exercise 11 asks you to rewrite the notation with $\partial\phi/\partial x^\alpha=\phi_{,\alpha}$. In this guide write it as $\partial_\alpha\phi$ throughout.

## Derive from scratch (book closed)

1. The transformation law for one-form components from the invariance of $\tilde p(\mathbf A)$ (§3.3, Ex. 10).
2. That $\tilde{\mathrm d}f$ is normal to the surfaces $f=\mathrm{const}$ (Ex. 12 and 13).
3. The component formula $f_{\bar\alpha\bar\beta}=\Lambda^\mu{}_{\bar\alpha}\Lambda^\nu{}_{\bar\beta}f_{\mu\nu}$ for a $\binom02$ tensor (Ex. 32 preview).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. $\tilde p=(1,2,0,-1)$, $\mathbf A=(3,1,0,2)$: $\tilde p(\mathbf A)$.  
   *Answer:* $3+2+0-2=3$.
2. Boost ($v=0.6$ along $x$) the one-form $\tilde p=(1,2,0,0)$ and the vector $\mathbf A=(3,1,0,0)$; verify $\tilde p(\mathbf A)$.  
   *Answer:* $\mathbf A\to(3.0,-1.0,0,0)$; $\tilde p\to(2.75,3.25,0,0)$ (one-form components transform with $v\to-v$); $\tilde p(\mathbf A)=2.75\cdot3.0+3.25\cdot(-1)=5=1\cdot3+2\cdot1$.
3. Gradient of $f=x^2t$.  
   *Answer:* $\tilde{\mathrm d}f=(\partial_tf,\partial_xf,\partial_yf,\partial_zf)=(x^2,\,2xt,\,0,\,0)$.
4. Is $\tilde p\otimes\tilde q$ symmetric in general?  
   *Answer:* No: $(\tilde p\otimes\tilde q)_{\alpha\beta}=p_\alpha q_\beta\neq q_\alpha p_\beta$ unless $\tilde p\propto\tilde q$.

## Pitfalls

- Confusing a vector and its one-form in Minkowski space: the components differ by a sign in the time slot until you use the metric (Module 07).
- Treating $\partial_\alpha\phi$ as a vector: its components transform like a one-form.
- Thinking tensors are arrays: the array is the *components* in a chosen basis; the tensor is the map.

## Gate questions

1. Define a tensor as a multilinear map and recover the transformation law.
2. Explain geometrically why $\tilde{\mathrm d}f$ is a one-form.
3. Construct a basis of $\binom02$ tensors from the basis one-forms.

## One-page cheat sheet contents

Definition of a tensor; one-form basis and duality; transformation laws; the gradient one-form; $\binom02$ components and symmetry.

## Connections to your other guides

EM guide Module 15 ($F_{\mu\nu}$ and covariant Maxwell); Part III (the module on manifolds, vectors and one-forms) revisits one-forms on manifolds (Schutz GM ch. 2, Carroll §2.3).

# Module 07: The metric as a map, index raising and lowering, tensor differentiation (Part I)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §3.5 to 3.8  
**Second voice:** Carroll §1.7 (pp. 25 to 29)  
**Time:** 1 to 2 weeks (3 to 5 sessions).

## Why this matters

The metric $\eta_{\alpha\beta}$ is a $\binom02$ tensor that turns vectors into one-forms (§3.5) and lets you raise and lower indices (§3.7). Differentiating tensors in an inertial frame (§3.8) is simply $\partial_\mu$ of the components: **that is the sentence curved space will invalidate**, and Part II's covariant derivative is the repair. The exercises in this module (symmetry, contraction, the projection tensor $P_{\mu\nu}=\eta_{\mu\nu}+U_\mu U_\nu$, the group property of Lorentz transformations) are the algebra you will use daily.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Lower the indices of $V^\alpha=(2,1,0,0)$ and compute $V^\alpha V_\alpha$.
2. Show that $A^{\alpha\beta}B_{\alpha\beta}$ is a scalar and that an antisymmetric tensor contracted with a symmetric one vanishes.
3. Show that $P_{\mu\nu}=\eta_{\mu\nu}+U_\mu U_\nu$ is a projection onto the space orthogonal to $\mathbf U$ and compute its trace.
4. Show that tensor differentiation obeys the Leibniz rule.

## Prerequisites

Module 06.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §3.5 (the metric as a mapping of vectors into one-forms) | 68 to 72 | 86 to 90 |
| Schutz, *A First Course in GR* (2nd ed.) | §3.6 (finally: $inom MN$ tensors) | 72 to 74 | 90 to 92 |
| Schutz, *A First Course in GR* (2nd ed.) | §3.7 (index raising and lowering) | 74 to 76 | 92 to 94 |
| Schutz, *A First Course in GR* (2nd ed.) | §3.8 (differentiation of tensors) | 76 to 77 | 94 to 95 |
| Carroll, *Spacetime and Geometry* | §1.7 (manipulating tensors) | 25 to 29 | 40 to 44 |

## Topic checklist

- The metric $g(\mathbf A,\mathbf B)=\mathbf A\cdot\mathbf B$ and the map $\mathbf A\mapsto\tilde A=g(\mathbf A,\ \ )$; the inverse metric $\eta^{\alpha\beta}$ with $\eta^{\alpha\mu}\eta_{\mu\beta}=\delta^\alpha{}_\beta$.
- General $\binom MN$ tensors: contraction, outer product, symmetrisation $A_{(\alpha\beta)}$ and antisymmetrisation $A_{[\alpha\beta]}$, the transformation law.
- Raising and lowering: $A_\alpha=\eta_{\alpha\beta}A^\beta$ and consequences for the transformation of components.
- Differentiation in an inertial frame: $\partial_\beta A^\alpha$ is a $\binom11$ tensor; Leibniz rule; the divergence $\partial_\alpha A^\alpha$.
- Lorentz transformations form a group (Ex. 33).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 3: **18, 19, 21, 24, 25, 26, 30, 31.**
- **Core (complete the module):** Schutz Ch. 3: **20, 23, 27, 28, 29, 32, 33, 34.**
- **Stretch:** Schutz Ch. 3: **16** and **17** if not done in Module 06 (symmetric tensors).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. $\eta^{\alpha\mu}\eta_{\mu\beta}=\delta^\alpha{}_\beta$ (Ex. 19) and that lowering then raising returns the vector.
2. The general transformation law for a $\binom MN$ tensor (Ex. 32).
3. That the projection $P_{\mu\nu}$ kills $\mathbf U$ and is idempotent (Ex. 31).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Lower the indices of $V^\alpha=(2,1,0,0)$ and compute $V\cdot V$.  
   *Answer:* $V_\alpha=(-2,1,0,0)$; $V^\alpha V_\alpha=-4+1=-3$.
2. Trace of $P^\mu{}_\nu=\delta^\mu{}_\nu+U^\mu U_\nu$.  
   *Answer:* $4+U^\mu U_\mu=4-1=3$ (the number of spatial dimensions).
3. $A^{\alpha\beta}$ antisymmetric, $S_{\alpha\beta}$ symmetric: value of $A^{\alpha\beta}S_{\alpha\beta}$.  
   *Answer:* Zero.
4. Number of independent components of an antisymmetric $\binom02$ tensor in 4D.  
   *Answer:* $6$ (this is $F_{\mu\nu}$ of electromagnetism).
5. $\partial_\alpha(U^\alpha\phi)$ for a constant vector $U$.  
   *Answer:* $U^\alpha\partial_\alpha\phi$ (the directional derivative).

## Pitfalls

- Raising or lowering with the wrong index slot: keep an explicit list of free indices at each step.
- Assuming $\partial_\mu$ of a tensor is a tensor outside inertial frames (Part II fixes this).
- Confusing symmetrisation with a factor of $\tfrac12$ dropped.

## Gate questions

1. Explain how the metric maps vectors to one-forms and use it to raise and lower indices correctly.
2. Prove that $A^{\alpha\beta}B_{\alpha\beta}$ is a scalar and that antisymmetric times symmetric vanishes.
3. State exactly where $\partial_\mu A^\nu$ fails to be a tensor in curvilinear coordinates (anticipating Module 11).

## One-page cheat sheet contents

Metric and inverse metric; raising/lowering; (anti)symmetrisation; tensor transformation law; projection tensor.

## Connections to your other guides

EM guide Module 15 (covariant Maxwell; $F^{\mu\nu}$ and $\tilde F^{\mu\nu}$ built from $\epsilon^{\mu\nu\rho\sigma}$).

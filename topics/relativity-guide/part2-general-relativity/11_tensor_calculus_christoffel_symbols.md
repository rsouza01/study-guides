# Module 11: Tensor calculus in curvilinear coordinates and the Christoffel symbols (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §5.3 to 5.6  
**Second voice:** Carroll §3.2 (covariant derivatives, pp. 94 to 102), first half  
**Time:** 2 weeks (4 to 6 sessions). One of the two technical hinges of Part II.

## Why this matters

In curvilinear coordinates the basis vectors change from point to point, so differentiating the *components* $V^\alpha$ of a vector field is not the same as differentiating the vector. The correction is the **Christoffel symbol**: $\nabla_\beta V^\alpha=\partial_\beta V^\alpha+\Gamma^\alpha{}_{\mu\beta}V^\mu$. Schutz does all of this in the Euclidean plane (where you can check every answer against Cartesian components), obtains $\Gamma$ from the metric, and ends with non-coordinate bases. Master this in the plane and the curved-space version (Module 12 and 13) is just a change of context.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Compute all non-zero Christoffel symbols of the plane in polar coordinates.
2. Compute $\nabla_\mu V^\mu$ for $\mathbf V=\partial_r$ in polar coordinates and check against the Cartesian divergence.
3. Show that $\partial_\beta V^\alpha$ and $\Gamma^\alpha{}_{\mu\beta}V^\mu$ separately fail to be tensors but their sum is.
4. Compute the commutator of the orthonormal polar basis $\hat{\mathbf e}_r=\partial_r$, $\hat{\mathbf e}_\theta=r^{-1}\partial_\theta$.

## Prerequisites

Module 10 (polar coordinates and the metric); Module 07 (tensor algebra).

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §5.3 (tensor calculus in polar coordinates) | 125 to 131 | 143 to 149 |
| Schutz, *A First Course in GR* (2nd ed.) | §5.4 (Christoffel symbols and the metric) | 131 to 135 | 149 to 153 |
| Schutz, *A First Course in GR* (2nd ed.) | §5.5 (noncoordinate bases) | 135 to 138 | 153 to 156 |
| Schutz, *A First Course in GR* (2nd ed.) | §5.6 (looking ahead) | 138 to 139 | 156 to 157 |
| Carroll, *Spacetime and Geometry* | §3.2 (covariant derivatives) | 94 to 102 | 109 to 117 |

## Topic checklist

- The covariant derivative of vectors, one-forms and general tensors; $\nabla_\beta V^\alpha=\partial_\beta V^\alpha+\Gamma^\alpha{}_{\mu\beta}V^\mu$ (Schutz's index convention for $\Gamma$ is $\Gamma^\alpha{}_{\mu\beta}$ with the derivative index last; most others, including Carroll, write $\Gamma^\alpha_{\beta\mu}$: symmetric in the last two for a coordinate basis, so no harm).
- The Christoffel symbols in terms of the metric: $\Gamma^\mu{}_{\alpha\beta}=\tfrac12g^{\mu\nu}\left(\partial_\alpha g_{\nu\beta}+\partial_\beta g_{\nu\alpha}-\partial_\nu g_{\alpha\beta}\right)$; metric compatibility $\nabla g=0$.
- Non-transformation of $\Gamma$ as a tensor and why the covariant derivative transforms as one.
- Non-coordinate (orthonormal) bases: $\nabla_{\mathbf e_\mu}\mathbf e_\nu-\nabla_{\mathbf e_\nu}\mathbf e_\mu=c^\alpha{}_{\mu\nu}\mathbf e_\alpha$ (commutation coefficients) and the connection coefficients in such a basis.

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 5: **10, 11, 12, 14, 15, 17, 21, 22.**
- **Core (complete the module):** Schutz Ch. 5: **13, 16, 18, 19, 20.**
- **Stretch:** Carroll Ch. 3 (printed p. 146): **3** (Christoffel symbols for a diagonal metric), **4** (paraboloidal coordinates).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. $\Gamma$ from $\nabla g=0$ and symmetry (the standard derivation; Schutz §5.4 and Ex. 18).
2. The covariant derivative of a one-form from the Leibniz rule and $\nabla(\tilde p(\mathbf V))=\partial(\tilde p(\mathbf V))$ (Ex. 12).
3. That a uniformly accelerated observer's coordinates (Ex. 21) have a non-zero $\Gamma$ even though the space is flat.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Non-zero Christoffel symbols of the plane in polar coordinates.  
   *Answer:* $\Gamma^r{}_{\theta\theta}=-r$ and $\Gamma^\theta{}_{r\theta}=\Gamma^\theta{}_{\theta r}=1/r$; all others vanish.
2. Divergence of $\mathbf V=\partial_r$ (components $V^r=1$, $V^\theta=0$).  
   *Answer:* $\nabla_\mu V^\mu=\partial_rV^r+\Gamma^\theta{}_{\theta r}V^r=1/r$, matching $\nabla\cdot\hat{\mathbf r}=1/r$ in 2D.
3. $[\hat{\mathbf e}_r,\hat{\mathbf e}_\theta]$ for $\hat{\mathbf e}_r=\partial_r$, $\hat{\mathbf e}_\theta=r^{-1}\partial_\theta$.  
   *Answer:* $\partial_r(r^{-1})\partial_\theta=-r^{-2}\partial_\theta=-\hat{\mathbf e}_\theta/r$.
4. Verify metric compatibility $\nabla_rg_{\theta\theta}=0$ in polar coordinates.  
   *Answer:* $\nabla_rg_{\theta\theta}=\partial_r(r^2)-2\Gamma^\theta{}_{\theta r}g_{\theta\theta}=2r-2\cdot\frac1r\cdot r^2=0$.

## Pitfalls

- Forgetting the $\Gamma$ term for each *index*: one for each upper index (plus) and each lower index (minus).
- Believing $\Gamma$ is a tensor; it vanishes in some coordinate systems and not in others at the same point.
- Writing the derivative index in the wrong slot: with a symmetric $\Gamma$ in a coordinate basis it does not matter, but in a non-coordinate basis it does.

## Gate questions

1. Derive $\Gamma$ from the metric and compute it for the plane in polar coordinates.
2. Compute the covariant derivative of a vector, a one-form and a $\binom02$ tensor.
3. Explain why the connection coefficients in an orthonormal basis are not symmetric.

## One-page cheat sheet contents

Covariant derivative of vectors, one-forms, tensors; $\Gamma$ from the metric; polar-coordinate Christoffels; commutation coefficients.

## Connections to your other guides

Part III (connections module) re-derives the same objects abstractly (Wald ch. 3, Carroll §3.2, Schutz GM ch. 6).

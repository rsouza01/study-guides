# Module 14: The curvature tensor, the Bianchi identities and the Einstein tensor (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §6.5 to 6.7  
**Second voice:** Carroll §3.6 to 3.7 (pp. 121 to 133)  
**Time:** 2 weeks (4 to 6 sessions). The second technical hinge of Part II.

## Why this matters

The Riemann tensor $R^\alpha{}_{\beta\mu\nu}$ measures the failure of second covariant derivatives to commute and is the *only* tensor that can be built from the metric and its first two derivatives that is linear in the second derivatives. Its contractions give the Ricci tensor $R_{\mu\nu}$ and scalar $R$, and the **Bianchi identity** guarantees that the Einstein tensor $G_{\mu\nu}=R_{\mu\nu}-\tfrac12Rg_{\mu\nu}$ is divergence-free: exactly what is needed for a source $T^{\mu\nu}$ that is conserved (Module 16). The algebra is heavy; the **check on the 2-sphere** (Ex. 29) and the cylinder (Ex. 30) are the sanity tests of your computation habits.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. Compute the Riemann tensor of the unit 2-sphere and its Ricci scalar.
2. Count the independent components of $R_{\alpha\beta\mu\nu}$ in 2, 3 and 4 dimensions from its symmetries.
3. State the (second) Bianchi identity and derive $\nabla_\mu G^{\mu\nu}=0$.
4. Show that the Riemann tensor of the plane in polar coordinates vanishes.

## Prerequisites

Modules 11 to 13.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §6.5 (the curvature tensor) | 157 to 163 | 175 to 181 |
| Schutz, *A First Course in GR* (2nd ed.) | §6.6 (Bianchi identities: Ricci and Einstein tensors) | 163 to 165 | 181 to 183 |
| Schutz, *A First Course in GR* (2nd ed.) | §6.7 (curvature in perspective) | 165 to 166 | 183 to 184 |
| Carroll, *Spacetime and Geometry* | §3.6 (the Riemann curvature tensor) | 121 to 126 | 136 to 141 |
| Carroll, *Spacetime and Geometry* | §3.7 (properties of the Riemann tensor) | 126 to 133 | 141 to 148 |

## Topic checklist

- The Riemann tensor in local inertial coordinates: $R_{\alpha\beta\mu\nu}=\tfrac12(\partial_\beta\partial_\mu g_{\alpha\nu}-\partial_\alpha\partial_\mu g_{\beta\nu}-\partial_\beta\partial_\nu g_{\alpha\mu}+\partial_\alpha\partial_\nu g_{\beta\mu})$ and the general form with Christoffel products.
- Symmetries: antisymmetric in each pair, symmetric under pair exchange, cyclic identity; $20$ independent components in 4D.
- Contractions: Ricci $R_{\beta\nu}=R^\alpha{}_{\beta\alpha\nu}$ (unique up to sign), $R=g^{\beta\nu}R_{\beta\nu}$; the Einstein tensor and $\nabla_\mu G^{\mu\nu}=0$.
- Curvature as the commutator of covariant derivatives: $(\nabla_\mu\nabla_\nu-\nabla_\nu\nabla_\mu)V^\alpha=R^\alpha{}_{\beta\mu\nu}V^\beta$; geodesic deviation $\frac{D^2\xi^\alpha}{d\tau^2}\propto R^\alpha{}_{\beta\mu\nu}U^\beta\xi^\mu U^\nu$ (Schutz eq. 6.87).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 6: **19, 29, 30, 32, 33, 35.**
- **Core (complete the module):** Schutz Ch. 6: **20, 22, 25, 26, 27, 34, 36, 39.**
- **Stretch:** Schutz Ch. 6: **21, 23, 24** (the algebra behind eqs. 6.73 to 6.89). Carroll Ch. 3: **8** (curvature of the three-sphere), **9** and **10** (the Weyl tensor).
- **Skip on the first pass:** None; but do not grind exercises 21, 23, 24 until you have done 19, 29, 30 correctly by hand.

## Derive from scratch (book closed)

1. The Riemann tensor from the commutator of covariant derivatives (the cleanest definition).
2. The symmetries of $R_{\alpha\beta\mu\nu}$ in a local inertial frame, and the count of independent components.
3. The contracted Bianchi identity $\nabla_\mu G^{\mu\nu}=0$ (§6.6).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Riemann, Ricci and scalar curvature of the unit 2-sphere.  
   *Answer:* $R_{\theta\phi\theta\phi}=\sin^2\theta$; $R_{\theta\theta}=1$, $R_{\phi\phi}=\sin^2\theta$ (so $R_{\mu\nu}=g_{\mu\nu}$); $R=2$.
2. Independent components of the Riemann tensor in $n=2,3,4$.  
   *Answer:* $n^2(n^2-1)/12=1,6,20$.
3. Why is the Ricci tensor symmetric?  
   *Answer:* From pair-exchange symmetry of $R_{\alpha\beta\mu\nu}$.
4. What does $G_{\mu\nu}=0$ in 2D look like, and why?  
   *Answer:* In two dimensions $G_{\mu\nu}\equiv0$ identically (the Einstein tensor is a pure Gauss curvature term), which is why Einstein gravity needs $n\geq3$.

## Pitfalls

- Sign conventions for Riemann and Ricci vary between books (Schutz, MTW and Carroll agree for $R^\alpha{}_{\beta\mu\nu}$; check any other text).
- Using the local-inertial-frame formula for $R$ in non-inertial coordinates (it is only valid at the origin of local inertial coordinates).
- Dropping the symmetries and doing $4^4=256$ component computations by hand: compute only the independent ones.

## Gate questions

1. Compute Riemann, Ricci and $R$ for a given 2D or diagonal metric.
2. Prove the symmetries of Riemann and count its components.
3. Derive $\nabla_\mu G^{\mu\nu}=0$ and say why it matters for gravity.

## One-page cheat sheet contents

Riemann, Ricci, scalar; symmetries and component counts; Bianchi and Einstein tensor; geodesic-deviation equation.

## Connections to your other guides

Part III curvature module (Wald ch. 3, Carroll §3.6, Schutz GM ch. 6) and the Cartan structure equations module.

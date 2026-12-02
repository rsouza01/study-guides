# Module 12: Curved manifolds, Riemannian geometry and local flatness (Part II)

**Primary text:** Schutz, *A First Course in General Relativity*, 2nd ed. (Cambridge, 2009), §6.1 to 6.2  
**Second voice:** Carroll §2.2 (what is a manifold?), §2.5 (the metric), pp. 54 to 63 and 71 to 76  
**Time:** 1 to 2 weeks (3 to 4 sessions).

## Why this matters

Chapter 6 generalises everything from the flat plane to a **manifold**: a space that looks flat locally. §6.1 gives the working definition (Schutz is deliberately informal; Part III is where you tighten it). §6.2 introduces the Riemannian metric and the **local flatness theorem**: at any point there are coordinates in which $g_{\alpha\beta}=\eta_{\alpha\beta}$ and $\partial_\mu g_{\alpha\beta}=0$, so the equivalence principle is built into the geometry, and the *second* derivatives of the metric (20 numbers in four dimensions) cannot be removed: that is curvature.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. State what a manifold is in two sentences and decide whether the cone, the cylinder, a figure eight and the surface of a sphere are manifolds.
2. Compute the metric of the unit 2-sphere from spherical polars, and the length of a circle of constant $\theta$.
3. Count the independent second derivatives of the metric at a point in $n$ dimensions and explain what is left after removing the coordinate freedom.
4. State the local flatness theorem and its consequence for the Christoffel symbols.

## Prerequisites

Modules 10 and 11.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Schutz, *A First Course in GR* (2nd ed.) | §6.1 (differentiable manifolds and tensors) | 142 to 144 | 160 to 162 |
| Schutz, *A First Course in GR* (2nd ed.) | §6.2 (Riemannian manifolds) | 144 to 150 | 162 to 168 |
| Carroll, *Spacetime and Geometry* | §2.2 (what is a manifold?) | 54 to 63 | 69 to 78 |
| Carroll, *Spacetime and Geometry* | §2.5 (the metric) | 71 to 76 | 86 to 91 |

## Topic checklist

- Differentiable manifolds: charts, overlapping coordinate patches, smooth transition functions; tangent vectors as tangent to curves; tensors defined point by point.
- The metric: positive-definite (Riemannian) versus Lorentzian signature; proper length of a curve, proper volume.
- Local flatness: the counting argument, with $n(n+1)/2$ components of $g_{\alpha\beta}$, $n^2(n+1)/2$ first derivatives, and the leftover $n^2(n^2-1)/12$ second-derivative combinations ($=20$ for $n=4$).
- The metric of the sphere and the circle length; the three-sphere (Ex. 33).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Schutz Ch. 6 (printed p. 166): **1, 2, 3, 28, 37, 38.**
- **Core (complete the module):** Schutz Ch. 6: **4, 33.**
- **Stretch:** Carroll Ch. 2 (printed p. 90): **3** (show the torus $T^2$ is a manifold with an explicit atlas), **6** (spherical coordinates and the flat metric).
- **Skip on the first pass:** Schutz Ch. 6 exercises 5 to 27 belong to Modules 13 and 14.

## Derive from scratch (book closed)

1. The metric of the unit 2-sphere and the three-sphere from the embedding in Euclidean space (Ex. 28, 33).
2. The counting of independent second derivatives of the metric: $20$ in four dimensions (Ex. 4).
3. Proper volume and area for the sphere (Ex. 37).

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Circumference of the circle $\theta=\theta_0$ on a sphere of radius $R$; area of the sphere.  
   *Answer:* $2\pi R\sin\theta_0$; $4\pi R^2$.
2. Independent second derivatives of the metric in 4D after using up the coordinate freedom.  
   *Answer:* $n^2(n^2-1)/12=20$ (the number of independent components of the Riemann tensor).
3. Is a cone a manifold?  
   *Answer:* Not at the apex (no neighbourhood looks like a plane); elsewhere yes.
4. On a manifold with metric $\mathrm{diag}(1,r^2)$, what is $g^{\theta\theta}$ and the proper length of $\theta\in[0,2\pi]$ at fixed $r$?  
   *Answer:* $g^{\theta\theta}=r^{-2}$; length $2\pi r$.

## Pitfalls

- Thinking local flatness means zero curvature: only first derivatives of the metric vanish at the point.
- Confusing the signature of the metric with positivity of the interval: a Lorentzian metric has timelike, spacelike and null vectors.
- Mistaking a coordinate singularity for a manifold singularity (the poles on a sphere are a coordinate artefact).

## Gate questions

1. Define a manifold and a Riemannian manifold informally but correctly.
2. Prove the local flatness theorem by counting, and state its physical meaning.
3. Compute a metric from an embedding and use it to measure a length.

## One-page cheat sheet contents

Manifold definition; metric of the sphere; local flatness statement and counting; length and volume formulas.

## Connections to your other guides

Part III first modules (manifolds and tangent spaces) formalise charts and atlases; your Tapp-Tu-O'Neill track is the rigorous background.

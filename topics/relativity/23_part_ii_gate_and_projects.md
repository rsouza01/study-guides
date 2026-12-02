# Module 23: Part II gate, projects and the bridge to Part III

**Primary text:** Your notes from Modules 10 to 22  
**Second voice:** Schutz Ch. 5 to 12 summaries; Carroll Chapters 3 to 8 introductions  
**Time:** 2 weeks.

## Why this matters

Part II consolidates into: (i) the **blank-page gate** (the derivations that define the standard approach), (ii) **four coding projects** that exercise the whole chain (geodesic integrator, perihelion precession, GW chirp, TOV), and (iii) a list of the questions the standard approach leaves unanswered, which is the agenda of Part III.

## Skip-test (30 to 40 minutes, no notes)

If you pass all of these cleanly, skim the module and go to the gate questions.

1. State the Einstein equations and the Newtonian limit.
2. Write the Schwarzschild metric and find the ISCO.
3. Write the quadrupole formula.

## Prerequisites

Modules 10 to 22.

## Reading map (exact locations)

| Book | Section | Printed pages | PDF pages |
| --- | --- | --- | --- |
| Your notes | cheat sheets of Modules 10 to 22 | | |

## Topic checklist

- The standard approach in one paragraph: a metric on a manifold; the Levi-Civita connection; the curvature; the field equations motivated by limits; solutions by symmetry.
- What it does not explain (the agenda for Part III): why the Einstein equations (the action); why the Levi-Civita connection (torsion-free, metric-compatible); what is a horizon *globally*; what is energy in GR; how gravity relates to the gauge theories of particle physics (connections on bundles).

## Exercises from the books (sniper list)

- **Bare minimum (do these first, in this order):** Redo, without notes: Schutz Ch. 6 **29** (2-sphere curvature), Ch. 8 **15** (Newtonian limit), Ch. 10 **10** (constant-density star), Ch. 11 **14** (perihelion advance), Ch. 9 **38** (circular binary), Ch. 12 **17** (Friedmann).
- **Core (complete the module):** Pick one problem from each of Chapters 5 to 12 that you found hardest the first time.
- **Stretch:** Carroll Ch. 3 (p. 146): **11** (the Poincare half-plane is maximally symmetric), **15** (Raychaudhuri's equation: focusing of geodesics).
- **Skip on the first pass:** None.

## Derive from scratch (book closed)

1. The six derivations in the bare list, each on a blank page.

## Check-up exercises (with answers)

Quick self-tests of mine, separate from the book problems; work them first, then compare.

1. Which Part II result would break first if gravity had torsion?  
   *Answer:* The identification of $\Gamma$ with the Levi-Civita connection: with torsion $\Gamma^\alpha{}_{[\mu\nu]}\ne0$ and the geodesic equation, parallel transport and the Bianchi identities all change (Part III returns to this).

## Part II blank-page gate (about 3 hours, closed book)

1. Gravitational redshift from the equivalence principle; tidal tensor.
2. Christoffel symbols from the metric; covariant derivatives of vectors and one-forms.
3. The geodesic equation from extremal proper time; parallel transport on the sphere.
4. Riemann, Ricci, scalar curvature of the 2-sphere; symmetries and component count.
5. The contracted Bianchi identity and $\nabla_\mu G^{\mu\nu}=0$.
6. The Newtonian limit of geodesic motion and of the field equations.
7. The linearised field equations and the Lorenz-gauge wave equation.
8. TT-gauge plane waves and their action on test particles.
9. The quadrupole formula and the luminosity of a circular binary.
10. The TOV equation and the constant-density star.
11. Effective potential, ISCO, perihelion advance, light deflection.
12. The Friedmann equations and the evolution for each $w$.

**Pass criterion:** items 3, 4, 6, 10, 11 cleanly; the others after at most one look at the notes.

## Coding projects (recommended)

1. **Geodesic integrator.** Integrate Schwarzschild timelike and null geodesics (Schutz Ex. 11.9) with a symplectic or high-order integrator; verify conservation of $E$ and $L$ to $10^{-10}$.
2. **Perihelion precession.** Integrate a Mercury-like orbit ($e=0.2$, scaled up so the precession is visible) and measure $\Delta\phi$ per orbit against $6\pi M/[a(1-e^2)]$.
3. **GW chirp from a binary.** Evolve a circular binary under the quadrupole-formula energy loss and plot $h(t)$ and $f(t)$; compare with the leading-order chirp $f(\tau)\propto\tau^{-3/8}$.
4. **TOV and mass-radius curve.** Reproduce Schutz Ex. 10.17 with your own integrator and compare with `nicerkit` (SLy: $M_{\max}=2.05\,M_\odot$, $R_{1.4}=11.71$ km).


## Pitfalls

- Doing the gate with notes open: the benefit is in the reconstruction.
- Skipping the coding projects: they are the cheapest way to find an index or sign error.

## Gate questions

1. Which of the twelve gate items did you fail first time, and what is your plan for them?
2. State two questions that the standard approach cannot answer and which Part III addresses.

## One-page cheat sheet contents

The gate list; the four code-project outputs; the Part III agenda.

## Connections to your other guides

Part III begins with the manifold and tangent-space modules; coordinate your Tapp-Tu-O'Neill reading as indicated there.

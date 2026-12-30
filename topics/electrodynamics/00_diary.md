# Study diary

## Earlier session: exercises 1 and 2

**Done**
- Exercise 1 (delta of a function): both roots handled, including δ(cos x) at π/2 and 3π/2.
- Exercise 2 (spherical delta): the constant 1/(r'² sin θ') fixed by requiring the integral to equal 1.

**Doubts cleared**
- Using cos θ as a variable is only a change of coordinate: d(cos θ) absorbs the sin θ, so the measure is flat in (r, cos θ, φ).
- The stray commas in `d³x = r² dr, d cos θ, dφ` come from the LaTeX thin spaces `\,` rendering on GitHub, not from the formula. Possible fix: `\thinspace` (not confirmed on GitHub).

**Note**
- This one took a lot of effort. It helps to let a hard exercise sit for a couple of days.

## Earlier session: study guide

**Done**
- Refactored the electrodynamics guide. Modules 02 to 22 are pinned to Griffiths 5th ed., Jackson 3rd ed., Purcell and Morin 3rd ed. and Riley 3rd ed., each with sections, pages and a problem set.
- Module 02 redone with an itemized layout, which I like.

**Decisions**
- Apply the itemized layout to the other modules.
- Make the modules more complete (full exercise statements), but not verbose.
- No timed or no-notes blank-page targets: gates test understanding, and a cheat sheet is fine.

**To do**
- Refactor the remaining modules.
- Set up the Markdown-to-PDF script (pandoc + XeLaTeX) in the gist.


## 2026-11-19 (Thu): EM Module 02, exercise 3 done

**Done**
- Finished exercise 3: ∇²(1/r) = −4π δ³(r).
  - Set F = ∇(1/r) = −r̂/r², so ∇·F = ∇²(1/r).
  - Flux through a sphere is −4π, and the radius cancels (r² from the surface element against 1/r² in the field).
  - ∇·F = 0 away from the origin, so the whole −4π must sit at the origin.
  - The integral of −4π δ³ over any region containing the origin is also −4π. The integrals agree for every region, so the integrands are equal.

**Insight**
- The delta is the conclusion about the integrands, not an equation between integrals. Comparing ∫ ∇·F dV with ∫ (−4π δ³) dV for every V is what makes the step work.

**To tidy on the page**
- Write δ³(r), not δ(x).
- Add the arbitrary-radius line and the case where V does not contain the origin (both integrals are 0).

**Next**
- Exercise 4 (point and moving charges, continuity equation), then 5, 9 and 10.
- Alternate with analytical mechanics.


## 2026-11-22 (Sun): EM Module 02, Session 2 reading and Jackson 1.3(a)

**Done**
- Session 2, part A: Jackson §1.2 (p. 24) read and re-derived.
- Jackson Problem 1.3(a): spherical shell of radius R and total charge Q, ρ(r) = Q δ(r − R) / (4π R²). The check is that integrating over all space gives Q.

**Decisions**
- The EM guide is now in the new layout: the study file says what to read and where, and the exercises live in `exercises/`. Module 02 is the test module.
- Considering merging the book problems and the module exercises into one list per session. I'll try it and decide.

**Still open (Session 2, part B)**
- Exercise 3: the two additions to my page (δ³(r) notation, and the arbitrary-radius line plus the case where V does not contain the origin).
- Exercise 4: point and moving charges, continuity equation.
- Jackson 1.3 (b) to (d). Should: Griffiths 1.48 and 1.64. Could: Griffiths 1.49 and Jackson 1.2.

**Note**
- The reading and the exercises left me energized. Stopping at midnight with energy left is a good way to end.

**Next**
- Finish Session 2 part B, then Session 3 (Fourier and index notation).
- Once the Module 02 layout is confirmed, refactor Modules 03 to 22.


## 2026-11-23 (Mon): EM Module 02, Session 2, Jackson 1.3 (b) and (c)

**Done**
- Jackson 1.3(b): charge λ per unit length on a cylindrical surface of radius b. ρ = λ/(2πb) · δ(r − b).
- Jackson 1.3(c): flat disc of radius R, total charge Q. ρ = Q/(πR²) · δ(z) · Θ(R − r).

**Method that worked**
- Fix the shape of ρ first (a delta where the charge sits, a step where it fills a range), leave one unknown constant C, then integrate over the whole charge distribution (with the r from the volume element) and set the result to the known total. Solve for C.
- The cross-check is that C equals the surface or linear density, and the units come out as charge per volume.

**Doubts cleared**
- λ is charge per unit length, not per area. σ is per area, ρ per volume. A surface density becomes a volume density by multiplying by a delta, which supplies the missing 1/length.
- δ(r − b) has units of 1/length, so it is a unit check on any answer.
- A step function Θ is not like a delta. It does not pick a value, it only changes the limits of the integral, so I still have to do the integral. Θ′ = δ.

**Mistakes caught on my page**
- The 4πR² (a sphere) used for the disc's area. It should be πR².
- ∫₀ᴿ r dr = R²/2, not R.
- The step pointed outward: Θ(x − R) instead of Θ(R − r). Also x in place of r.
- Having both C and σ in ρ, instead of letting C be the only unknown.

**Still open (Session 2, part B)**
- Jackson 1.3(d): the same disc in spherical coordinates. Which angle the disc sits at, and the 1/r² and delta in cos θ.
- Exercise 3: the two additions (δ³(r) notation, arbitrary radius and V without the origin).
- Exercise 4: point and moving charges, continuity equation.
- Should: Griffiths 1.48 and 1.64. Could: Griffiths 1.49 and Jackson 1.2.

**Note**
- This was a long day (up for 18 hours, work and gym), and I stopped at half past midnight, after finishing (c). Leave (d) for a fresh head.

**Next**
- Finish Session 2 part B, then Session 3 (Fourier and index notation).
- Decide whether to merge the book problems and module exercises into one list per session.
- Once the Module 02 layout is confirmed, refactor Modules 03 to 22.


## 2026-11-24 (Tue): EM Module 02, Session 2, Jackson 1.3(d) and exercise 3

**Done**
- Jackson 1.3(d): the flat disc of radius R in spherical coordinates. ρ = Q/(πR²) · δ(θ − π/2)/r · Θ(R − r).
  - Same density as in (c): z = r cos θ, so δ(z) becomes δ(θ − π/2)/r.
  - Jackson 1.3 is now complete, (a) to (d).
- Exercise 3 (∇²(1/r) = −4π δ³(r)): steps 1 and 2 redone for the cleaned-up version of my page (the arbitrary-radius flux). Step 3 onward still to finish.

**Insights**
- The volume element depends on the coordinate system: r dr dφ dz in cylindrical, r² sin θ dr dθ dφ in spherical. I started (d) with the cylindrical one by mistake.
- A delta in an angle is not a delta in a length. A step dθ at radius r covers a distance r dθ, so the slab thickness grows with r. The delta needs a 1/r (the scale factor of θ) to give a uniform surface density. Machado vol. 1 shows the same thing with scale factors: 1/r for θ and 1/(r sin θ) for φ.
- Checking units and total charge catches most errors.

**Doubts**
- (d) is not fully clear yet. I understand the slab picture and the 1/r, but it still feels like I missed a lecture. Revisit later.
- Drill for next time: write the same disc density in cylindrical and in spherical coordinates and check by hand that they agree.

**Still open (Session 2, part B)**
- Exercise 3: steps 3 to 6 (the case where V does not contain the origin, δ³(r) notation, conclusion).
- Exercise 4: point and moving charges, continuity equation.
- Should: Griffiths 1.48 and 1.64. Could: Griffiths 1.49 and Jackson 1.2.

**Next**
- Back to analytical mechanics tomorrow.
- Next EM session: finish exercise 3, then exercise 4, then Session 3.
- Decide whether to merge the book problems and the module exercises into one list per session.
- Once the Module 02 layout is confirmed, refactor Modules 03 to 22.

## 2026-11-25 (Wed): EM Module 02, Session 2, exercise 3, steps 3 to 5

**Done**
- Exercise 3, step 3: ∇·F = 0 for r ≠ 0, with F = −r̂/r².
- Exercise 3, step 4: the flux of F through any closed surface is −4π if it encloses the origin, and 0 if it does not.
  - Origin inside: a small sphere S₁ around the origin; the region between S₁ and the outer surface S₂ has ∇·F = 0, so Φ(S₂) − Φ(S₁) = 0 and Φ(S₂) = −4π. It works for any closed S₂, not only a sphere.
  - Origin outside: F is smooth in V, so the divergence theorem applies directly and the flux is 0.
- Exercise 3, step 5: ∫_V (−4π δ³) dV = 0 (origin outside V) and −4π (origin inside), by the sifting property.

**Insights**
- My first result was ∇·F = 2/r³. That was only the radial derivative: r̂ is not a constant vector, so ∇·(f r̂) = f′ + f ∇·r̂, with ∇·r̂ = 2/r. The two terms cancel for f = −1/r².
- The route I chose: write F = −r⃗/r³ in Cartesian components (r² = r⃗·r⃗ = x² + y² + z², ∂_x r = x/r) and take the divergence there. No coordinate-dependent unit vectors.
- Choosing coordinates: use the symmetry for integrating (spherical for the flux), and Cartesian for differentiating vectors. Scalars switch freely; vectors carry their basis vectors.
- Derivation of the radial divergence from a thin shell of flux: ∇·F = (1/r²) d(r²F)/dr. I wanted to see it once. The full spherical ∇ gets derived in Modules 06 and 07.
- The −4π δ³ is deduced, not put in by hand: step 4 gives measured integrals, and δ is the object with exactly that property. Historically, Dirac introduced it as a notation (1920s), and Schwartz's distributions (1940s) made it rigorous.

**Fixes for my write-up**
- Write n̂ (the outward normal), not r̂, in the flux through a general surface S₂.
- Write δ³(r) and the arbitrary-radius line.

**Still open (Session 2, part B)**
- Exercise 3, step 6: conclude that ∇·(∇(1/r)) = −4π δ³(r), using that the integrals agree for every V.
- Exercise 4: point and moving charges, continuity equation.
- Should: Griffiths 1.48 and 1.64. Could: Griffiths 1.49 and Jackson 1.2.
- Revisit Jackson 1.3(d) (the disc in spherical coordinates) later.

**Next**
- Back to analytical mechanics tomorrow.
- Next EM session (or next week, after AM): finish step 6, then exercise 4.


## 2026-12-03 (Thu): EM Module 02, Session 2, exercises 3 (closed) and 4

**Done**
- Exercise 3, step 6: ∇²(1/r) = −4π δ³(r). Steps 4 and 5 give the same integral for every V, so the integrands are equal as distributions. Exercise 3 is closed.
- Exercise 4 (point and moving charge):
  - (a) ρ = q δ³(x − r(t)) and J = ρ v = q v δ³(x − r(t)).
  - (b) ∂_t ρ = −q v·∇δ³ (product rule over the three delta factors, chain rule inside each), and ∇·J = +q v·∇δ³, so ∂_t ρ + ∇·J = 0 with ṙ = v.
- Session 2, part B: all Must items are done. Jackson 1.3 and exercises 3 and 4 are closed.

**Insights**
- The time derivative of δ(x − r_x(t)) is −ṙ_x times the derivative of δ with respect to its argument. If ∂_t stays on the delta as well as −ṙ_x, the chain rule has been counted twice (units: ṙ² in ∂_t ρ).
- For me a prime means a space derivative. The leftover factor is the same as ∂_x δ(x − r_x(t)), because ∂u/∂x = 1 for u = x − r_x(t). That identification is what lets me compare with ∇·J.
- ∇ is a vector, (∂_x, ∂_y, ∂_z), not the sum of the three derivatives. ∇·J pairs each derivative with its own component of J. In ∂_x of δ³, the y and z deltas behave as constants.
- J = ρ v: charge density times velocity, in A/m². The continuity equation says charge can't vanish at x and appear at y. In QM the probability density and the probability current play the same role.
- The continuity equation returns in Modules 10 (Maxwell, gauge), 12 (conservation laws), 15 (covariant form, ∂_μ J^μ = 0) and 17 (gauge invariance and Noether).

**Fixes for my write-up**
- Write the bracket after v⃗· with commas, as a vector, not with plus signs.
- Keep the primes on all three delta terms.

**Decisions**
- Boas: I own the 2nd edition and the guides cite Boas by topic only, with no section numbers.
- Idea shelved for later: small warm-up exercises on the continuity equation (rigid motion in 1D, a travelling wave, steady current, integral form).

**Still open**
- Should: Griffiths 1.48 and 1.64, to do during the day. Could: Griffiths 1.49 and Jackson 1.2.
- Revisit Jackson 1.3(d) (the disc in spherical coordinates).

**Next**
- Session 3: Fourier transforms and index notation (Riley §13.1 and §26, then exercises 5, 9 and 10).
- Decide about merging the book problems and module exercises into one list per session.
- Once the Module 02 layout is confirmed, refactor Modules 03 to 22.


## 2026-12-06 (Sunday): EM Module 02, Session 3 starts (Fourier series, then transforms)

### Done
- Read Riley §12.1 to §12.3 and §12.7 (Fourier series) and did some derivations. The series is well assimilated.
- Started the Fourier transform reading (§13.1). The subject is still fresh.

### Insights
- Any function on a symmetric domain is a sum of an even and an odd part: f(x) = ½[f(x) + f(−x)] + ½[f(x) − f(−x)]. The only hidden condition is that f(−x) exists.
- Same structure as parity and as particle exchange in QM: an operator P with P² = 1 and projectors (1 ± P)/2. For two particles that gives the symmetric (bosons) and antisymmetric (fermions) parts. For three or more particles there are also mixed symmetries.
- The transform is a change of basis, not a new problem: e^{iωt} are the eigenfunctions of d/dt, so d/dt becomes multiplication by iω and a linear constant-coefficient differential equation becomes an algebraic one. Same idea as diagonalizing a matrix.
- Fourier is global and eigenbasis-like, not a Taylor analogue (Taylor is local, in powers at one point).
- Simplest example: f' + a f = δ(t) gives f̃ = 1/(a + iω), so f = Θ(t) e^{−at}. Checked by transforming forward instead of using a contour.
- Poisson in Fourier space: φ̃ = ρ̃/(ε₀ k²), so the 1/k² is the Coulomb potential. This is where Exercise 9 is heading.
- Three kinds of questions: f is the unknown (solve the equation), f is given and the question is about its frequency content, or f is given and the quantity is easier in ω (Parseval, convolution).

### Doubts
- None open. The uncertainty principle is left for tomorrow.

### Still open
- Rest of the Riley §13.1 reading.
- Session 3 part B: Riley 13.1 and 13.5, Module exercises 5 (Gaussian) and 9 (Yukawa and Coulomb) as Must; Riley 13.3, 13.7, 12.5 as Should; Riley 12.1 as Could.
- Griffiths 1.48 and 1.64 (Should) and 1.49 and Jackson 1.2 (Could) in spare time, not study time.

### Next
- Finish the transform reading, then the uncertainty principle with the Gaussian in mind.
- Then the Must exercises of Session 3.


## 2026-12-07 (Monday): EM Module 02, Session 3 continues (Fourier transforms)

### Done
- Studied the uncertainty principle (afternoon).
- Read Fraunhofer diffraction without much effort. Decided to leave it for later, when it is really needed.
- Studied the relation between the Dirac delta and Fourier transforms.
- Read Riley §13.1 up to the section on odd and even functions.

### Insights
- Reading depth for Riley pp. 433 to 453: re-derive the transform definition, delta relation, odd and even functions, convolution, Parseval and the higher-dimensional transform (they feed Riley 13.1 and 13.5 and Exercises 5 and 9). Fraunhofer is an application: the aperture is the function and the far-field pattern is its transform. Nothing in Session 3 depends on it.

### Doubts
- None open.

### Still open
- Riley §13.1: convolution and deconvolution, then the remaining sections (including Parseval and the higher-dimensional transform) to finish the chapter.
- Session 3 part B: Riley 13.1 and 13.5, Module exercises 5 (Gaussian) and 9 (Yukawa and Coulomb) as Must; Riley 13.3, 13.7, 12.5 as Should; Riley 12.1 as Could.
- Fraunhofer diffraction: revisit if needed later.
- Guide update (on Claude's side): add the uncertainty principle and Fraunhofer diffraction to the §13.1 topic list, with the reading depth above.

### Next
- Convolution and deconvolution, finish the chapter, then go back to the exercises.

## 2026-12-08 (Tuesday): EM Module 02, Session 3 continues (convolution)

### Done
- Read Riley §13.1 on convolution and deconvolution. The book's examples did not help, so I built the intuition with a pill example in chat instead.
- Worked the discrete case: pills taken [1, 2], one-pill effect [3, 2, 1], total effect [3, 8, 5, 2]. Check: 3 + 8 + 5 + 2 = 18 = (1 + 2) × (3 + 2 + 1).
- Derived the continuous version: h(z) = ∫ f(x) g(z − x) dx.
- Mapped it to Riley's setup: f is the true signal, g is the apparatus response, h is what the instrument reports.

### Insights
- Convolution: every input event leaves its own copy of the same response pattern, shifted to when the event happened and scaled by its size, and the copies are added.
- The flip in g(z − x) is not mysterious: z − x is the age of the contribution (or the distance from the source), so g is read backwards along x.
- The result is a function of z, and x is the dummy variable that is integrated away.
- δ is the identity for convolution, δ * g = g. A point source gives back the bare apparatus response, which is how an apparatus function is measured.
- ∫ (f * g) = (∫ f)(∫ g). The convolution is symmetric: f * g = g * f.
- Linked to the transform: h̃ = f̃ g̃, so deconvolution (recovering f from a blurred h) becomes a division. Same trick as turning a differential equation into an algebraic one.
- Writing g(z − x) assumes the apparatus blurs the same way everywhere. That is the condition for a convolution.

### Doubts
- I could not see the convolution in the transform domain yet (why the transform of f * g is f̃ g̃). That is the next step.
- Layout confusion: Exercise 9 is in `exercises/02_session_3_fourier_exercises.md` (numbers 6 to 8 moved to the complex analysis guide), but the module file also has a "Problem set (pinned)" table with exercises, which made me think they were in two places. Decision: the module file should hold only what to read and why, with no exercises at all (including the table). To fix tomorrow.

### Still open
- Rest of Riley §13.1: finish the convolution theorem, then Parseval and the higher-dimensional transform.
- Session 3 part B: Riley 13.1 and 13.5, Module exercises 5 (Gaussian) and 9 (Yukawa and Coulomb) as Must; Riley 13.3, 13.7, 12.5 as Should; Riley 12.1 as Could.
- Fraunhofer diffraction: read lightly, revisit if needed.

### Next
- Move the problem-set table out of the module file and into the session exercise files (one block per session), then apply the same rule when refactoring Modules 03 to 22.
- Finish the chapter, then go back to the exercises.

## 2026-12-10 (Thursday): EM Module 02, Session 3 continues (convolution, seen working)

### Done
- Spent the study day on the convolution mechanism. Reading was not enough, so I needed to see it working.
- Built a small program, `fourier-convolution-poc` (GitHub, rsouza01): a brute-force numerical convolution, a box f on [0, 1] with g = e^{−t} for t ≥ 0, plotted against the analytic curve I derived by hand (three cases: t < 0, 0 ≤ t ≤ 1, t > 1).
- The numerical and analytic curves agree. Checked afterwards: maximum error 0.005, equal to the step Δ, at t = 0.

### Insights
- Analytic reference by hand: for 0 ≤ t ≤ 1 the result is 1 − e^{−t}, and for t > 1 it is (e − 1) e^{−t}.
- The error of the Riemann sum is first order in Δ: the closed box counts both endpoint samples in full, so the edge error is about Δ.
- The plot shows the result, not the mechanism. For the intuition I need a view at a fixed t with f(τ), the flipped and shifted g(t − τ) and their shaded product, and the area of that product is the value at t.
- Next test of the theory is numerical: convolution in the direct domain versus transform, multiply, transform back.

### Doubts
- None open.

### Still open
- POC to-do list: readable plot with the difference shown; error versus Δ; the sliding mechanism view; other cases against known answers (box with box, Gaussian with Gaussian, narrow pulse, symmetry, area of the result equals the product of areas); the convolution theorem check through the transform; README and housekeeping.
- Rest of Riley §13.1: the convolution theorem in the transform domain, Parseval and the higher-dimensional transform.
- Session 3 part B: Riley 13.1 and 13.5, Module exercises 5 (Gaussian) and 9 (Yukawa and Coulomb) as Must; Riley 13.3, 13.7, 12.5 as Should; Riley 12.1 as Could.
- Guide layout (on Claude's side): move the problem-set table out of the module file into the exercises files, with no exercises left in the module file, then apply the same rule when refactoring Modules 03 to 22.

### Next
- Finish the POC to-do list, starting with the mechanism view.
- Finish the chapter, then go back to the exercises.

## 2026-12-13 (Sunday): EM Module 02, Session 3: end of §13.1, first exercise

### Done
- Back after a few days off. Finished the Riley §13.1 reading, without going through every detail of the convolution part.
- Started Session 3 part B with Riley 13.1: the Fourier transform of e^{−|t|}. Part (a) done by hand, using Fourier's inversion theorem and the even and odd shortcuts. Integrals checked against Wolfram and the calculator.

### Insights
- Normalization: Riley, as far as I remember, splits 1/√(2π) between the transform and its inverse, while the guide uses 1/(2π) only in the inverse. For Riley's exercises, use Riley's definition. The answer then differs from the guide's convention by a constant factor, not by an error. To confirm against the definition at the start of §13.1.
- The integral of a product is not the product of the integrals when both factors depend on the same variable (I tried to split ∫ e^{t − iωt} dt this way).
- Instead: treat c = (1 − iω) as a constant in e^{ct} and use ∫ e^{ct} dt = e^{ct}/c. At the lower limit −∞, e^{t} goes to zero and the oscillating factor e^{−iωt} has size 1, so the first factor decides.
- Dormant techniques (even and odd integrals, exponential integrals with complex constants, limits at ±∞) came back within one problem. Candidates for the cheat sheet.

### Doubts
- Convolution still feels like a mathematical curiosity: about 50% of the "why", the penny has not dropped. I want to see the need for it in the exercises. Expectation: Exercise 9 (Poisson becomes a division, Coulomb transform 4π/k²) and later Green functions.
- Understanding the mechanism at fixed t better: the sliding view in the POC to-do list.

### Still open
- Riley 13.1 item (b).
- Riley 13.5, then Exercises 5 (Gaussian) and 9 (Yukawa and Coulomb), all Must.
- Should: Riley 13.3, 13.7, 12.5. Could: Riley 12.1.
- POC to-do list, mechanism view first.
- Guide layout (on Claude's side): move the problem-set table out of the module file.

### Next
- Tomorrow is an AM day. Item (b) only if there is time, then back to the Must exercises on Thursday or Friday.

## 2026-12-28 (Monday, session ran past 1 AM on 29-12): EM Module 02, Session 3 (Riley 13.5)

### Done
- Back to EM after about two weeks on analytical mechanics. Many days on other topics, so the transform rules need a quick review.
- Riley 13.1 item (b): tried it and left it unfinished. A lot of math and I could not remember where I was. Parked, to restart from scratch some other day, preferably after Exercises 5 and 9.
- Riley 13.5 (transform of φ'' − K²φ = f(x) and show the solution): wrote the setup (transform both sides with e^{−ikx}/√(2π)) and started piece A, the integral of e^{−ikx} φ'' dx, by parts.
- Stopped at about 1:40 AM.

### Insights
- Transforming an equation means transforming both sides. Same idea as f' + a f = δ(t).
- Dummy variables: in the forward transform x is the integration variable and the transform variable is free. In the inverse, the roles swap. Use k for the transform variable from the start and capital K for the constant, so there is nothing to rename.
- Piece B (the −K²φ term) is not integrated by parts: it is just the definition of φ̃(k), with the 1/√(2π) in front. φ is the unknown, so it cannot be integrated anyway.
- Only piece A needs integration by parts, to move the derivatives off φ. Each round moves one derivative.
- With u = e^{−ikx}, du = −ik e^{−ikx} dx. The exponential stays in du. Missing it also lost a sign, and the leftover integral of φ' e^{−ikx} is not simply φ, so a second integration by parts is needed.
- Slips to watch when tired: K² turned into K, and φ dropped from the integral in B.

### Doubts
- Boundary terms: what must φ and φ' do at ±∞ for the transform to exist and for those terms to vanish?

### Still open
- Riley 13.5: finish A (two integrations by parts), get the algebraic equation for φ̃(k), invert, and compare with the target, including the minus sign and the k² + K² in the denominator.
- Riley 13.1 item (b).
- Exercises 5 (Gaussian) and 9 (Yukawa and Coulomb), all Must. Should: Riley 13.3, 13.7, 12.5. Could: Riley 12.1.
- POC to-do list, mechanism view first.

### Next
- Redo A with the corrected du, decide about the boundary terms, then solve for φ̃ and invert.

## 2026-12-29 (Tuesday, session ran past 1 AM on 30-12): EM Module 02, Session 3 (Riley 13.5 and Exercise 5 done)

### Done
- Riley 13.5 done: transformed φ'' − K²φ = f(x), solved for φ̃(k) and inverted. The result matches the formula in the statement, including the minus sign.
  - Piece A (the φ'' term): two integrations by parts. The corrected du keeps the exponential: du = −ik e^{−ikx} dx.
  - Piece B (the −K²φ term) is not integrated by parts: it is just the definition of φ̃.
  - Result of the transform: f̃(k) = −(k² + K²) φ̃(k).
- Exercise 5 (Gaussian) done, all required parts.
  - (a) Completing the square in the exponent, the k² piece comes out as a constant factor, and what is left is a shifted Gaussian integral.
  - (b) Convolution theorem stated. In the symmetric convention (1/√(2π) in both directions) the constant is √(2π): h̃ = √(2π) f̃ g̃.
  - (c) Widths with the general a, matched independently with the reference. Product of the widths is fixed.
- Opened a pull request on the study-guides repo (PR 3) with explicit statements for Exercises 5 and 9.
- Riley 13.1 item (b) is still parked.

### Insights
- Boundary terms in the by-parts: |e^{−ikx}| = 1 at both ends for real k, so the exponential never helps. What makes the boundary terms vanish is the assumption that φ, φ' and φ'' each have a transform, so they decay at ±∞. Write the assumption down explicitly.
- "Normalizable" in QM (square-integrable) is not the same condition as Riley's (absolutely integrable). Use "has a transform" on paper.
- Completing the square: add and subtract the same number inside, and the k² (with the factor in front) is the constant that leaves behind. Check by expanding the perfect square again. The imaginary shift of the variable is justified by a contour argument (complex analysis guide).
- The factor 1/(k² + K²) is the static version of a QFT propagator 1/(p² − m²). In QCD the same structure turns into the Yukawa force of a massive particle. I followed Klauber's derivations mechanically before. Now I want to understand them.
- Width of a Gaussian: match the exponent to e^{−x²/(2σ²)}. The first attempt had set a = 1 by mistake, and general a fixed it.

### Doubts
- Convolution still feels like a mathematical curiosity, and the Exercise 5 statement did not help (it did not say that part (a) is itself the transform). Decision: park it until I see a use. The expected payoff is Green functions (Module 05) and Exercise 9.
- Lesson on method: exercise statements should say explicitly what each quantity is and what the answer looks like. Preference saved with Claude.

### Still open
- Exercise 9 (Yukawa and Coulomb transforms): next Must item.
- Riley 13.1 item (b) (parked).
- Should: Riley 13.3, 13.7, 12.5. Could: Riley 12.1. Optional extension: the Green function of −d²/dx² + m².
- Review PR 3 on GitHub. Problem-set table still to move out of the module file.

### Next
- Exercise 9 with a rested head.

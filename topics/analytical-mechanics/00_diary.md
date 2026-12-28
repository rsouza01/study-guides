# Study Diary

## 12-11-2026
* Block A: exercises 13 and 14 ([01_block_a_check_exercises.md](topics/analytical-mechanics/01_block_a_check_exercises.md))

## 13-11-2026
* Block B: Taylor series and exact differentials ([01_prerequisites_and_toolkit.md](topics/analytical-mechanics/01_prerequisites_and_toolkit.md#block-b-taylor-series-and-exact-differentials))

## 15-11-2026
* Block B: Taylor series in several variables (Boas formula). Got everything wrong at first because of notation confusion.

## 16-11-2026
* Block B: restarted the Maclaurin series of cos x sinh y from scratch. Key points: the power belongs to the operator, not to the first derivatives; evaluate at (0,0) only at the end; use h, k for the displacement. Expanded with the binomial theorem; n = 0 term done. Next: n = 1 to 3.

* ## 17-11-2026
* Block B: finished the Maclaurin series of cos x sinh y with the operator formula through n = 3 and matched it against the product of the one-variable series. Parity: only odd total degree survives (cos is even, sinh is odd).
* Boas two-variable Maclaurin series, cos(x+y): worked through n = 3. Missing cross term -hk at n = 2, fixed using the check against cos(h+k).
* Block B exercise 1 (e^x cos y, second order): all terms correct, then dropped the linear term h when assembling the final result. Fixed with the check against the product of the e^x and cos y series.
* Lesson: assemble the final series from a list of all terms, including the n = 1 ones, and run the product-series check before moving on.
* Next: Block B exercises 2 and 3 (ln(1+x+y), and the potential V with a minimum at (1,0)).

## 26-11-2026
* Block B exercise 2: Taylor series of ln(1+x+y) to second order, checked against the one-variable series of ln(1+s) with s = x + y.
* Block B exercise 3: potential V with a stationary point at (1,0).
  * (a) the gradient vanishes at (1,0).
  * (b) expansion to second order about (1,0): V ≈ -1/4 + (x-1)^2 + (3/2) y^2, in displacements h = x-1 and k = y.
* Lesson: this is not a Maclaurin series. The expansion point is (1,0), so h = x-1 and k = y, and the derivatives are evaluated at (1,0). In a Maclaurin series h = x and k = y, which is why the two are easy to mix up.
* Concept: a stationary point has zero gradient, so the first-order terms vanish. The second-derivative matrix then decides whether it is a minimum, maximum or saddle (Module 06 uses this for small oscillations).
* Next: finish exercise 3 with the matrix of second derivatives and its eigenvalues. Then Block B exercises 4 to 6 (exact differentials).

## 29-11-2026 (Sunday evening, session ended after midnight)

**Module 01, Block B: exact differentials**

- Reviewed the geometric meaning of the differential: $`dy = y'\,dx`$ is the rise along the tangent line, which is just $`y-y_0=m(x-x_0)`$ rewritten as $`\Delta y = m\,\Delta x`$. No limit is needed on the tangent itself. The difference from $`\Delta y`$ along the curve is of higher order. For two variables the tangent line becomes the tangent plane, giving $`dz=\partial_x z\,dx+\partial_y z\,dy`$.
- Definition: $`P\,dx+Q\,dy`$ is exact if there is an $`f`$ with $`\partial_x f=P`$ and $`\partial_y f=Q`$. Test: $`\partial_y P=\partial_x Q`$, which follows from equality of mixed partials. On a region without holes the converse also holds.
- Source decision: Boas 4.3 has no clear definition of exact differentials. Use Stewart 16.3 as the main source, with Boas 4.3 as a second one for the thermodynamics-style examples (exercise 6). Block B table fixed in my local copy.
- Exact differential $`\Leftrightarrow`$ conservative field $`\mathbf F=\nabla f`$. Same object, different language.

**Exercises**

- Exercise 4 done: exact, and $`f(x,y)=e^{xy}+x^2+y^3+k`$. Method: integrate $`P`$ in $`x`$, add $`g(y)`$, fix $`g`$ from $`Q`$.
- Exercises 5 and 6 are next. Exercise 5 has a non-exact expression that becomes exact after multiplying by a factor.
- To redo formally: state the domain ($`\mathbb R^2`$, no holes), and verify the final $`f`$ by differentiating.

**Other**

- Axler's *Linear Algebra Done Right* is a long-term goal, after the physics core. Determinants as signed volume scaling is something to test myself with $`2\times2`$ matrices and with the rotation matrix in E11.
- Lesson: a basic fact can hide behind notation after years away (slope as rise over run).

## 30-11-2026 (Monday, session ended after midnight)

**Module 01, Block B: exact differentials (finished)**

- Exercise 5 done. $`y\,dx-x\,dy`$ is not exact, because $`\partial_y P=1`$ and $`\partial_x Q=-1`$. After multiplying by $`1/y^2`$ it is exact on $`y>0`$ and on $`y<0`$, with $`f=x/y+k`$. The line $`y=0`$ splits the domain into two half-planes, each without holes, so the test is enough on each and the constant can differ between them. The real obstacle to the converse is a puncture that a loop can encircle (the origin case), which comes back with line integrals in Module 04.
- Exercise 6 done. From $`dU=T\,dS-P\,dV`$ with $`U=U(S,V)`$, I matched $`(\partial U/\partial S)_V=T`$ and $`(\partial U/\partial V)_S=-P`$ and equated the mixed partials, which gives $`(\partial T/\partial V)_S=-(\partial P/\partial S)_V`$. This is the first Maxwell relation.
- Slip to remember: $`T`$ and $`P`$ are functions of $`(S,V)`$, not constants, so I cannot integrate $`\partial U/\partial S=T`$ as $`ST`$. The exercise only asks for the exactness test, not for $`U`$.
- Renaming variables in a subject I don't master is risky. Write what each symbol depends on before using it.

**Module 01, Block C: Lagrange multipliers (started)**

- Read Stewart 14.8. The theory is fine: at a constrained extremum $`\nabla f=\lambda\,\nabla g`$, because the level curve of $`f`$ is tangent to the constraint curve.
- Worked the first two examples. The difficulty is solving the nonlinear systems that come out of $`\nabla f=\lambda\,\nabla g`$ together with the constraint, not the setup.
- Block C in the guide converted to the A: read / B: do / Done when layout, with understanding-based gates. The "book closed" wording on the D items is a leftover, and I treat those as optional. The ones I'll actually use later are D2 and D5.

**Next**

- Block C exercises: skip-test item 4 is skipped by choice, so E5 and D5 (with notes allowed), plus Stewart 14.8 problems when I have the problem pages.
- Practice solving the nonlinear systems from Lagrange problems.
- Boas 4.9 as a second source.

## 02-12-2026 (Wednesday, session ran past midnight)

Skipped 01-12: very tired, rest day.

**Module 01, Block C: Lagrange multipliers (theory finished)**

- Finished the Stewart 14.8 theory, including the case with two constraints. The Stewart example maximizes a function on the intersection of a plane and a cylinder, which is a curve (an ellipse).
- Geometry behind two constraints: the tangent to the curve is perpendicular to both $`\nabla g`$ and $`\nabla h`$, and at a constrained extremum $`\nabla f`$ is perpendicular to it too. In 3D the perpendicular directions form a plane that contains $`\nabla g`$ and $`\nabla h`$, so $`\nabla f=\lambda\,\nabla g+\mu\,\nabla h`$. Same argument as D5, with one more gradient. The tangent direction is $`\nabla g\times\nabla h`$.
- The same surfaces that cut out the curve also describe the boundary of an integration region. Same geometry, two questions: for integrals I parametrize the boundary to write limits, for Lagrange I search for extremes along it.
- Where multipliers show up later: the eigenvalue problem (extremize $`\mathbf x^TA\mathbf x`$ on $`|\mathbf x|=1`$ gives $`A\mathbf x=\lambda\mathbf x`$, the quantum variational method), constraint forces in Lagrangian mechanics (Module 04), maximum entropy with fixed energy and particle number (Boltzmann distribution), and multiplier fields in gauge theories.
- The method is easy; what changes in the advanced cases is what gets extremized (a function, a functional, a field).

**Next**

- Block C sheet (`exercises/01_block_c_check_exercises.md`), a few at a time. Exercise 1 first, as a warm-up. There are a lot of them, so some can wait for a quiet slot.
- Optional check on the two-constraint example: confirm that $`\nabla g\times\nabla h`$ is perpendicular to $`\nabla f`$ at the solution.
- Boas 4.9 as a second source, if time allows.

## 15-12-2026 (Tuesday, session ran past midnight)

Skipped 14-12: too tired.

**Planning decisions for Module 01**

- Block C (Lagrange multipliers) is an auxiliary tool, not primary material, so I keep it light. Plan: exercises 1, 2 and 4 on the sheet, 3 if I feel like it, 6 (Gaussian integral) as a quick one, 5 (parallel gradients) optional. I skip the long Stewart 14.8 problem sets. Time goes to the primary material (normal modes, the spectral theorem, later the Lagrangian machinery).
- "Done when" works as a self-check of what to re-read later, not as a gate. The tools come back where they are needed (Lagrange multipliers in Module 04, the variational method in quantum mechanics), and I will learn them better there.

**Module 01, Block C: exercise 1 (done)**

- Nearest point of the circle $`x^2+y^2=1`$ to $`(2,1)`$, with $`f=(x-2)^2+(y-1)^2`$ and $`g=x^2+y^2`$. System: $`x-2=\lambda x`$, $`y-1=\lambda y`$, $`x^2+y^2=1`$. Eliminating $`\lambda`$ gives $`y=x/2`$, then $`x=\pm2\sqrt5/5`$ and $`y=\pm\sqrt5/5`$.
- Slip to remember: I carried the $`\pm`$ into $`y`$ as an independent choice and got four candidates. The relation $`y=x/2`$ ties the signs, so only two points solve the system. Habit: substitute every candidate back into all the original equations, including the ones used for the elimination.
- Result: nearest point $`(2\sqrt5/5,\ \sqrt5/5)`$ with $`f=6-2\sqrt5`$ and distance $`\sqrt5-1`$. Farthest point $`(-2\sqrt5/5,\ -\sqrt5/5)`$ with $`f=6+2\sqrt5`$ and distance $`\sqrt5+1`$. $`f`$ is the squared distance, so the exercise needs one more square root.
- Shortcut seen: expanding $`f`$ and using $`x^2+y^2=1`$ turns $`f`$ into a linear expression in $`x`$ and $`y`$, which makes the exact values quick.
- Used Excel for the arithmetic first, then redid it by hand on a scratch sheet to keep the official sheet clean.

**Next**

- Exercise 2 (what $`\lambda`$ measures), then exercise 4 (hyperbola), exercise 3 if time allows.
- Exercise 6 (Gaussian integral) as a quick one, exercise 5 optional.
- Then Block D (the oscillator): Stewart 17.1 and 17.3.

## 16-12-2026 (Wednesday)

**Module 01, Block C: exercises 2 and 4 (done)**

- Exercise 2: maximize $`f=xy`$ on $`x+y=c`$. System $`y=\lambda`$, $`x=\lambda`$, $`x+y=c`$, so $`\lambda=c/2`$, $`x=y=c/2`$ and $`f^*(c)=c^2/4`$. Then $`\mathrm d f^*/\mathrm d c=c/2=\lambda`$. So $`\lambda`$ is the rate at which the best achievable value changes when the constraint constant changes: relax the constraint by a little, the optimum improves by about $`\lambda`$ times that.
- Slip to remember: I wrote $`\partial_x(x+y)=0`$ instead of $`1`$ (tired). The system then forced $`x=y=0`$, which contradicts $`x+y=c`$ with $`c>0`$. A system that contradicts the constraint usually means a wrong gradient.
- Exercise 2 also needs a check that the critical point is a maximum: eliminate $`y`$ and look at the one-variable function.
- Exercise 4: extremize $`f=x^2+y^2`$ on $`xy=1`$. Two values $`\lambda=\pm2`$. For $`\lambda=2`$ the points are $`(1,1)`$ and $`(-1,-1)`$, with $`f=2`$. For $`\lambda=-2`$ there is no real solution ($`y=-x`$ contradicts $`xy=1`$). With $`x=t`$, $`y=1/t`$ we get $`f(t)=t^2+1/t^2`$, so $`f'=0`$ gives $`t=\pm1`$ and $`f''(\pm1)=8>0`$: local minimum $`f=2`$. For large $`t`$ the function grows without bound, so there is no maximum.
- The second-derivative test works by evaluating $`f''`$ at the critical points and looking at the sign, not by solving $`f''=0`$.
- Main lesson: the multiplier equations only give candidates. To decide between maximum, minimum or neither, compare values at the candidates when the constraint set is closed and bounded (extremes then exist), and otherwise check by hand: second derivative on a parametrization, elimination of a variable, or limits. Se virar nos 30.

**Planning**

- Block D (the oscillator) tomorrow: Stewart 17.1 and 17.3. Block C exercises 3, 5 and 6 depend on mood.
- In a couple of weeks: a leftover and review week (spare sessions 11 to 14 of the guide). Pending: Block A exercise 4 (cross terms), exercise 10 (the Jacobian determinant line), optional exercise 15, and Block C exercises 3, 5 and 6.


## 18-12-2026 (Friday)

**Module 01, Block D: the oscillator (started)**

- Stewart 17.1: read the part on second-order linear equations with constant coefficients up to the auxiliary equation, and stopped just before the three cases of its roots. All of it is familiar, so it is a quick review.

**Complex calculus review (day side track)**

- Boas, the chapter on complex numbers (chapter 2): read it all, with the knowledge coming back easily. Doubts about the De Moivre relation, to check with pen and paper when I work through the chapter properly.
- Had a first look at Boas's chapter on functions of a complex variable. Boas is a methods book for physicists and engineers: results come with short or sketchy proofs and many worked examples, not full rigor. For a review pass that is what I want. Plan: Boas for intuition and computation now, a formal text later, once the mechanics and the intuition are in place.
- Insight about power series: the series of $`f`$ around $`a`$ converges for $`|x-a|<r`$ and diverges for $`|x-a|>r`$, and it converges faster the closer $`x`$ is to $`a`$. The radius $`r`$ is the distance from $`a`$ to the nearest singularity of $`f`$ in the complex plane. Example: $`1/(1+x^2)`$ is smooth on the real line, but its series about $`0`$ has $`r=1`$, because the singularities are at $`\pm i`$. Divergence only means the series stops describing the function, not that the function misbehaves.

**Next**

- Finish Stewart 17.1 (the three cases of the auxiliary equation), then Stewart 17.3 (springs: simple, damped, forced).
- E6 from the main file (decay time and damped frequency for $`\gamma=0.1\omega`$); D4 is optional.
- Ask for the Block D exercise sheet when I'm ready.

## 21-12-2026 (Monday)

**Complex calculus review (side track)**

- Watched a video on the complex logarithm and got the picture of why Cauchy's theorem fails for $`1/z`$. The loop integral $`\oint dz/z=2\pi i`$ is the change of the antiderivative $`\mathrm{Log}\,z`$ around the loop, because $`\arg z`$ grows by $`2\pi`$ per lap. The function integrated is $`1/z`$ and $`\mathrm{Log}\,z`$ is its antiderivative; the loop encloses the puncture at $`0`$.
- Same story as exact differentials: $`\oint f\,dz=0`$ for every closed loop exactly when $`f`$ has a single-valued antiderivative. The form $`(-y\,dx+x\,dy)/(x^2+y^2)`$ (the differential of the angle) passes the closedness test but is not exact on the punctured plane.
- In a Laurent series every term with $`n\neq-1`$ has a single-valued antiderivative, so only $`c_{-1}`$ survives: $`\oint f\,dz=2\pi i\,c_{-1}`$. That is the residue theorem.
- This is the step I skipped in Klauber's propagator derivation (contour integral over the energy variable, closing the contour and picking up the residue). To go back to it.
- Caught a slip on the lecturer's board in the video: he wrote $`\mathrm{Log}(z)`$ where the integrand should be $`1/z`$.

## 22-12-2026 (Tuesday, session ran past 1 AM)

**Module 01, Block D: the oscillator**

- Finished Stewart 17.1 (the three cases of the auxiliary equation). Did my own examples first instead of reading the book, and the knowledge is still there.
- Started Stewart 17.3 (springs: simple, damped, forced), only the beginning so far, no pen and paper yet.
- Oscillators appear everywhere because near any stable equilibrium the potential is a parabola (the Taylor expansion of Block B). In several variables the matrix of second derivatives gives the frequencies (Module 06), and in field theory a free field is a collection of oscillators.

**Guide**

- Block D sheet written (`exercises/01_block_d_check_exercises.md`, 7 exercises). D4, E6 and E10 moved from the main file to the sheet.

**Next**

- Finish 17.3 with pen and paper, then Sheet D exercises 4 and 5. Exercises 1 and 2 are quick checks, 3 and 6 are optional, 7 comes later with Goldstein 3.3.

## 24-12-2026 (Thursday, session ran past 2 AM)

**Module 01, Block D: the oscillator**

- Finished Stewart 17.3 (springs: simple, damped, forced), started on 23-12 in the afternoon. Worked some examples by hand.
- Checked the guide before starting the exercises. Stewart 17.4 (series solutions) is not in the guide, so I skipped it. Q factor and resonance in full is Goldstein 6.5 (Module 06). Phase portraits come with Goldstein 3.3 and only matter for Sheet D exercise 7. None of them is needed for exercises 4 and 5.
- Taylor expansion and stable equilibrium are not in 17.3. The link is from Block B: near a stable equilibrium the potential is a parabola, $`V\approx V(x_0)+\tfrac12 V''(x_0)(x-x_0)^2`$, a spring with $`k=V''(x_0)`$. It comes back in Module 06 (small oscillations).

**Exercises (Sheet D)**

- Exercise 1 done and checked: $`\ddot x+\omega^2 x=0`$ with $`x(0)=x_0`$, $`\dot x(0)=0`$. Ansatz $`e^{rt}`$, $`r=\pm i\omega`$, $`x=x_0\cos\omega t`$, and in amplitude-phase form $`A=x_0`$, $`\delta=0`$. Correct.
- Habit to keep: when a step divides by something (here $`c_2\omega=0\Rightarrow c_2=0`$), write "assuming it is nonzero" next to it. It matters in exercise 5, where the limit $`\omega_d\to0`$ cannot divide by $`\omega_d`$.

**Next**

- Exercise 2 (the underdamped case with the same initial conditions), then 4 and 5. Exercises 3 and 6 are optional, 7 comes later with Goldstein 3.3.

## 27-12-2026 (Sunday night, session ran past 1 AM on 28-12)

**Module 01, Block D: the oscillator (Sheet D)**

- Exercise 2 done (underdamped, $`x(0)=x_0`$, $`\dot x(0)=0`$): $`x(t)=e^{-\gamma t}\big[x_0\cos\omega_d t+\tfrac{\gamma}{\omega_d}x_0\sin\omega_d t\big]`$, $`\omega_d=\sqrt{\omega^2-\gamma^2}`$. Both initial conditions and the decay checked. First attempt had two slips: the exponent came out $`e^{+\gamma t}`$ although I had found $`\alpha=-\gamma`$, and the derivative of $`e^{\alpha t}`$ was written with an extra $`t`$. Fix: sanity-check the shape of the answer first (a damped oscillator must decay).
- Exercise 4 done: for $`\gamma=0.1\,\omega`$, $`1/\gamma=10/\omega`$, $`\omega_d=\omega\sqrt{1-\varepsilon^2}\approx0.995\,\omega`$, relative shift $`1-\sqrt{1-\varepsilon^2}\approx5\times10^{-3}\approx\varepsilon^2/2`$ (with $`\varepsilon=\gamma/\omega`$). First attempt misread $`0.1`$ as $`0.01`$.
- Technique to keep: write $`\gamma=\varepsilon\omega`$ and factor $`\omega^2`$ out of the root. Square root of a negative: $`\sqrt{\gamma^2-\omega^2}=i\sqrt{\omega^2-\gamma^2}`$.
- Insight: the decay rate is first order in $`\varepsilon`$ ($`\gamma/\omega=\varepsilon`$), while the frequency shift is second order ($`\varepsilon^2/2`$), because $`\gamma`$ enters $`\omega_d`$ only as $`\gamma^2`$.
- Habits: reread the statement's numbers, use a separate letter for each quantity ($`\varepsilon`$ for the ratio, not $`\alpha`$), and write $`\gamma`$ and $`\omega`$ more clearly (the $`\gamma`$ looks like an $`r`$, the $`\omega`$ like a 2).

**Guide**

- The exercise 4 statement was too short, so I asked for more context. Linked the GitHub connector and Claude opened a pull request on the study-guides repo (PR 1). A fenced `math` block inside a list item did not render; inline math did, so I fixed it by hand.

**Next**

- Exercise 5 (critical damping, and the limit $`\omega_d\to0`$ of exercise 2). Take the limit, do not divide by $`\omega_d`$.
- Optional: 3 and 6. Exercise 7 waits for Goldstein 3.3.
- Tomorrow: back to EM and Fourier.

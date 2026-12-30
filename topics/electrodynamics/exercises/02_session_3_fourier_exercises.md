# Module 02, Session 3: Fourier series and Fourier transforms, exercises

Self-check for Session 3. Books, notes and your cheat sheet are all fair game, and there is no clock.

**Read first:** Riley §12.1 to §12.3 and §12.7 (pp. 415 to 426), then §13.1 (pp. 433 to 453). The study file is `02_math_patch_deltas_contours_fourier.md`.

**Notation:** $`\tilde f(k)=\int f(x)e^{-ikx}\,dx`$ and $`f(x)=\int\frac{dk}{2\pi}\tilde f(k)e^{ikx}`$. In three dimensions $`\tilde f(\mathbf k)=\int f(\mathbf x)e^{-i\mathbf k\cdot\mathbf x}\,d^3x`$.

**Exercises 6 to 8 are not here on purpose.** They moved to the complex analysis guide (CA08 and CA09), and the numbers are kept so that references to exercises 9 and 10 elsewhere in the guide stay valid. Exercise 10 is in Session 4.

## Book problems

Riley exercises: odd numbers have worked solutions in the Student Solution Manual. The Chapter 13 exercises are on pp. 460 to 462; the Chapter 12 exercises are at the end of that chapter.

| Tier | Problem | What it asks |
| --- | --- | --- |
| Must | Riley 13.1 | Fourier transform of $`e^{-\lvert t\rvert}`$ |
| Must | Riley 13.5 | transform the equation $`\phi''-K^2\phi=f(x)`$: the screened-Poisson pattern |
| Should | Riley 13.3 | Fourier transform of $`H(x-a)e^{-bx}`$ |
| Should | Riley 13.7 | Fourier transform of the unit rectangular distribution |
| Should | Riley 12.5 | Fourier series of $`f(x)=x`$ |
| Could | Riley 12.1 | orthogonality relations of Fourier series |

## Module exercises

### Exercise 5: Fourier transform of a Gaussian

**Where to read:** Riley §13.1.

**Setting.**

- $`a`$ is a real constant with $`a>0`$. It sets how narrow the Gaussian is: the larger $`a`$, the narrower $`f`$.
- $`f(x)=e^{-ax^2}`$.
- $`\tilde f(k)`$ is the Fourier transform of $`f`$ in the notation at the top of this page.

**Statement.**

(a) The transform of $`f`$ is the integral $`\tilde f(k)=\int_{-\infty}^{\infty}e^{-ax^2}e^{-ikx}\,dx`$. Evaluate it and show that it equals $`\sqrt{\frac\pi a}\,e^{-k^2/4a}`$.

(b) State the convolution theorem. Define the convolution $`(f*g)(x)=\int_{-\infty}^{\infty}f(y)\,g(x-y)\,dy`$ and write the transform of $`f*g`$ in terms of $`\tilde f`$ and $`\tilde g`$. The constant in front depends on the convention for the transform, so write the definition of $`\tilde f`$ that you use next to the formula. This part only asks you to state the theorem. No application is required.

(c) Widths. Use the following definition: a Gaussian written as $`e^{-s^2/(2\sigma^2)}`$ in a variable $`s`$ has width $`\sigma`$ (some books use $`\sigma\sqrt{2\pi}`$ instead; either is fine if you use the same one for both functions).

- Find the width of $`f`$ as a function of $`x`$, and the width of $`\tilde f`$ as a function of $`k`$, both in terms of $`a`$.
- Say how each width changes when $`a`$ grows.
- Compute the product of the two widths and say what it does as $`a`$ changes.
- Write the conclusion in one or two sentences.

(d) Optional, not needed for "Done when". Use the theorem from (b) and the result of (a) to show that the convolution of two Gaussians is again a Gaussian.

**Hint.** Two routes for (a).

- (i) Complete the square in the exponent and shift the integration variable. You then need only $`\int e^{-ax^2}dx=\sqrt{\pi/a}`$. The shift is by an imaginary amount (it contains $`ik`$), so it moves the integration line off the real axis. Justifying that needs a contour argument (complex analysis guide); you can accept it for now.
- (ii) Differentiate under the integral sign: $`\tilde f'(k)=-\frac{k}{2a}\tilde f(k)`$ (integrate by parts), with $`\tilde f(0)=\sqrt{\pi/a}`$. Route (ii) needs no complex shift.

**Expected result.** $`\sqrt{\frac\pi a}\,e^{-k^2/4a}`$. A narrow Gaussian in $`x`$ is a wide one in $`k`$: the product of the widths is fixed.

### Exercise 9: Yukawa and Coulomb transforms

**Where to read:** Riley §13.1 (Fourier transforms in higher dimensions).

**Setting.**

- $`\mathbf x`$ is a point in three-dimensional space and $`r=\lvert\mathbf x\rvert`$ is its distance from the origin.
- $`\mathbf k`$ is the wave vector (the variable of the transform) and $`k=\lvert\mathbf k\rvert`$.
- $`\mu>0`$ is a constant (an inverse length) that sets the range of the screening.
- $`f(\mathbf x)=\dfrac{e^{-\mu r}}{r}`$ is the Yukawa potential (a Coulomb potential screened by the factor $`e^{-\mu r}`$). For $`\mu=0`$ it is the Coulomb potential $`\frac1r`$.
- The three-dimensional transform, in the notation at the top of this page, is $`\tilde f(\mathbf k)=\int d^3x\,e^{-i\mathbf k\cdot\mathbf x}f(\mathbf x)`$, with the integral over all of space.

**Statement.**

(a) Show that $`\tilde f(\mathbf k)=\dfrac{4\pi}{k^2+\mu^2}`$. First say in one sentence why $`\tilde f`$ depends on $`\mathbf k`$ only through its length $`k`$.

(b) Take the limit $`\mu\to0`$ in $`f`$ and in the result of (a). This gives the transform of the Coulomb potential: $`\int d^3x\,e^{-i\mathbf k\cdot\mathbf x}\frac1r=\frac{4\pi}{k^2}`$.

(c) Link with exercise 3. On the transform side, $`-\nabla^2`$ acts as multiplication by $`k^2`$, and the transform of $`\delta^3(\mathbf x)`$ is $`1`$. Use these two facts and (b) to check that $`\nabla^2\frac1r=-4\pi\delta^3(\mathbf x)`$ is consistent with your result.

**Hint.**

- Because $`f`$ depends only on $`r`$, rotating $`\mathbf k`$ cannot change the integral, so you may take $`\mathbf k`$ along the polar axis. In spherical coordinates, $`\mathbf k\cdot\mathbf x=kr\cos\theta`$ and $`d^3x=r^2\sin\theta\,dr\,d\theta\,d\varphi`$.
- Do the angular integral first. It should come out as $`\int d\Omega\,e^{-i\mathbf k\cdot\mathbf x}=\frac{4\pi\sin kr}{kr}`$ (use this as a check on your work).
- That leaves $`\frac{4\pi}{k}\int_0^\infty e^{-\mu r}\sin kr\,dr`$. Evaluate it by writing $`\sin kr`$ as the imaginary part of $`e^{ikr}`$. The result should be $`\int_0^\infty\sin kr\,e^{-\mu r}dr=\frac{k}{k^2+\mu^2}`$.
- For (c): $`-\nabla^2\frac1r`$ becomes $`k^2\cdot\frac{4\pi}{k^2}`$ on the transform side. Compare that with the transform of $`4\pi\delta^3`$.

**Expected result.** $`\frac{4\pi}{k^2+\mu^2}`$, and in the limit $`\frac{4\pi}{k^2}`$.

## Optional extension

Derive the Green function of $`-\frac{d^2}{dx^2}+m^2`$ on the line by Fourier transform, $`G(x)=\frac{1}{2m}e^{-m\lvert x\rvert}`$, and check it directly:

- $`G`$ is continuous.
- $`-G''+m^2G=0`$ away from the origin.
- $`G'`$ jumps by $`-1`$ at $`x=0`$.

The contour evaluation of the inverse transform is CA08 exercise 2.

## Done when

- the Gaussian transform and the Yukawa transform are done
- you can say in your own words how the transform comes out of the series when the interval grows
- you can write the $`\mathbf k`$-space meaning of $`\nabla^2`$ and use it to read off exercise 9 from exercise 3

## Progress

- [ ] Riley 13.1
- [ ] Riley 13.5
- [ ] Exercise 5
- [ ] Exercise 9
- [ ] Riley 13.3, 13.7, 12.5 (Should)
- [ ] Riley 12.1 (Could)
- [ ] Optional extension

# Module 01, Block D: check exercises

Self-check for Block D (the linear oscillator: free, damped and forced). Notes, books, your cheat sheet and a calculator or CAS are all fair game.

## Read first

- Stewart 17.1: second-order linear equations with constant coefficients, the auxiliary equation and its three cases.
- Stewart 17.3: applications, springs (simple, damped, forced).
- Goldstein 3.3 (p. 76), only for exercise 7.

**Notation:** the oscillator is written $`\ddot x+2\gamma\dot x+\omega^2x=0`$, where $`\omega`$ is the natural frequency and $`\gamma`$ the damping rate. Define $`\omega_d=\sqrt{\omega^2-\gamma^2}`$ when $`\gamma<\omega`$.

## Free oscillations

1. Solve $`\ddot x+\omega^2x=0`$ with $`x(0)=x_0`$ and $`\dot x(0)=0`$. Then write the general solution in the form $`A\cos(\omega t+\varphi)`$ and say how $`A`$ and $`\varphi`$ relate to $`c_1`$ and $`c_2`$ in $`c_1\cos\omega t+c_2\sin\omega t`$. This is part (a) of skip-test item 2.

2. Solve $`\ddot x+2\gamma\dot x+\omega^2x=0`$ in the underdamped case $`\gamma<\omega`$, with $`x(0)=x_0`$ and $`\dot x(0)=0`$. Check that your solution satisfies both initial conditions and the equation. This is part (b) of skip-test item 2.

3. (Optional, old D4.) Derive the solution by the ansatz $`x=e^{\lambda t}`$. Write the auxiliary equation, solve it, and state the general solution in each of the three cases: $`\gamma>\omega`$ (overdamped), $`\gamma=\omega`$ (critically damped) and $`\gamma<\omega`$ (underdamped). In the repeated-root case, show by substitution that $`t\,e^{-\gamma t}`$ is a second solution.

4. (E6.) Weak damping, with numbers. This is the underdamped solution of exercise 2,
   ```math
   x(t)=e^{-\gamma t}\Big[x_0\cos\omega_d t+\tfrac{\gamma}{\omega_d}x_0\sin\omega_d t\Big],\qquad \omega_d=\sqrt{\omega^2-\gamma^2},
   ```
   with the damping set to $`\gamma=0.1\,\omega`$. Two numbers describe it:
   - The amplitude envelope is $`e^{-\gamma t}`$, so $`1/\gamma`$ is the time for the amplitude to fall by a factor of $`e`$. Find it in units of $`1/\omega`$.
   - The oscillation inside the bracket has frequency $`\omega_d`$, not $`\omega`$. Find $`\omega_d`$ as a multiple of $`\omega`$, and the relative shift $`(\omega-\omega_d)/\omega`$ caused by the damping.

   Keep $`\gamma`$ and $`\omega`$ symbolic until the last step, then substitute. Judge from the numbers whether "weak damping" is a fair name.

5. Critical damping. Solve $`\ddot x+2\gamma\dot x+\gamma^2x=0`$ with $`x(0)=x_0`$ and $`\dot x(0)=0`$. Then take the limit $`\omega_d\to0`$ of your solution from exercise 2 and compare.

## Forced oscillations (Stewart 17.3)

6. (Optional preview of Module 06.) Solve $`\ddot x+\omega^2x=F\cos\Omega t`$ with $`x(0)=0`$ and $`\dot x(0)=0`$, for $`\Omega\ne\omega`$. Then look at the limit $`\Omega\to\omega`$. What does the amplitude do in time?

## Phase portraits (later, with Goldstein 3.3)

7. (Old E10, do it when you reach Goldstein 3.3.) Plot $`(\theta,\dot\theta)`$ curves of the pendulum for several energies. Identify the separatrix at $`E=2mg\ell`$ (energy measured from the bottom) and the librating and rotating regions.

## Done when

- From the sign of $`\gamma^2-\omega^2`$ you can say which of the three cases you are in and write the form of the solution (exercises 3 and 5).
- You can say why complex roots mean oscillation inside a decaying envelope, and what the damped frequency is (exercises 2 and 4).
- You can say why a repeated root needs the extra solution $`t\,e^{rt}`$, and how it appears as a limit of the underdamped one (exercises 3 and 5).
- (Optional) You can say what resonance looks like when you solve the forced equation exactly (exercise 6).

## Expected results

<details>
<summary>Open only after you have tried</summary>

1. $`x=x_0\cos\omega t`$. In the form $`A\cos(\omega t+\varphi)`$ one has $`A=\sqrt{c_1^2+c_2^2}`$ and $`\tan\varphi=-c_2/c_1`$.
2. $`x=x_0\,e^{-\gamma t}\left[\cos\omega_dt+\dfrac{\gamma}{\omega_d}\sin\omega_dt\right]`$ with $`\omega_d=\sqrt{\omega^2-\gamma^2}`$.
3. Auxiliary equation $`\lambda^2+2\gamma\lambda+\omega^2=0`$, so $`\lambda=-\gamma\pm\sqrt{\gamma^2-\omega^2}`$. Overdamped: $`c_1e^{\lambda_1t}+c_2e^{\lambda_2t}`$ with two real negative roots. Critically damped: $`(c_1+c_2t)\,e^{-\gamma t}`$. Underdamped: $`e^{-\gamma t}(c_1\cos\omega_dt+c_2\sin\omega_dt)`$.
4. $`1/\gamma=10/\omega`$ and $`\omega_d=\omega\sqrt{0.99}\approx0.995\,\omega`$, so the frequency shifts by about $`0.5\%`$.
5. $`x=x_0(1+\gamma t)\,e^{-\gamma t}`$, which is exactly the limit of exercise 2 as $`\omega_d\to0`$, because $`\sin(\omega_dt)/\omega_d\to t`$.
6. $`x=\dfrac{F}{\omega^2-\Omega^2}\left(\cos\Omega t-\cos\omega t\right)`$. As $`\Omega\to\omega`$ this tends to $`\dfrac{F}{2\omega}\,t\sin\omega t`$: the amplitude grows linearly in time without bound (resonance, with no damping).
7. Closed curves around the stable equilibrium (libration) for $`E<2mg\ell`$, the separatrix through the unstable equilibrium at $`E=2mg\ell`$, and open curves (rotation) for $`E>2mg\ell`$.

</details>

## Progress

- [ ] 1
- [ ] 2
- [ ] 3 (optional)
- [ ] 4
- [ ] 5
- [ ] 6 (optional)
- [ ] 7 (later)

# Optimal time with scheduled nearest-neighbor controls

A short-range reservoir can erase the input without having to resolve the Fermi surface. It first prepares a gapped paired state whose two unpaired momenta already have the correct occupations. A coherent change of the pairing strength then resolves the Fermi surface. Two neighboring momenta give a lower bound on the time this can take, even when coherent driving and dissipation act together.

## Task and theorem

Use the [periodic register and target](model.md#register-target-and-physical-inputs) with $`N=4M+2\ge6`$ sites and one spinless fermion per site. Write $`c_k=N^{-1/2}\sum_j e^{-ikj}c_j`$ at $`k=2\pi m/N`$. The Fermi sea fills exactly the modes with $`\cos k>0`$. One prescribed schedule must give

```math
\langle\mathrm{FS}_N|\rho(T)|\mathrm{FS}_N\rangle\ge0.9
```

for **every** density matrix commuting with total fermion parity. This squared overlap asks for the entire occupation pattern. No auxiliary modes, measurements or feedback are used.

At each time take the generator $`-i[H,\cdot]+\sum_{j,\mu}\mathcal D[L_{\mu j}]`$, where $`\mathcal D[L](\rho)=L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$. With indices modulo $`N`$, set

```math
\begin{aligned}
H &=\sum_j \left[h c_j^\dagger c_j+
  (J c_j^\dagger c_{j+1}+D c_j^\dagger c_{j+1}^\dagger+\mathrm{h.c.})\right],\\
L_{\mu j}&=\sum_{r=-1}^1(u_{\mu r} c_{j+r}+w_{\mu r} c_{j+r}^\dagger).
\end{aligned}
```

Here $`h`$ is real and the Hermitian conjugate covers both bond terms. Additive scalar Hamiltonians are immaterial. Coefficients can depend on $`N`$ and vary piecewise continuously with time. Translation by one site is a symmetry at every instant. The units fix two **per-cell** bounds at each time,

```math
|h|+|J|+|D|\le1,\qquad
\sum_\mu a_\mu^2\le1,\qquad
a_\mu^2=\sum_{r=-1}^1(|u_{\mu r}|^2+|w_{\mu r}|^2).
```

The jump bound sums over all families. Even the larger radius-one class allowing both neighbors in a single jump obeys the lower bound. Each jump used in the construction acts on just two adjacent sites.

**Theorem.** The infimum of successful elapsed times in this model is $`\Theta(N)`$. The same order holds if each jump must fit on a single nearest-neighbor bond. Replacing the two unit budgets by fixed positive constants only changes the time constants, by rescaling the generator and scaling jump amplitudes by the square root of the rate factor.

The [autonomous law](paired_reservoirs.md) allows arbitrary coherent range and strength but requires a single fixed generator. At radius one the per-cell jump bound above implies a per-pair Fourier rate at most $`6`$ by Cauchy–Schwarz. Even with that rate bound relaxed by a constant, an autonomous reservoir cannot reach this all-input target for large rings, by the [stationary jump-radius theorem](https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/main/science/jump_radius.md). A stationary input would stay stationary. The scheduled protocol promises preparation at the specified endpoint.

## Why adjacent momenta require linear time

Take the physical vacuum as input. For a momentum $`k\in(0,\pi)`$, identify its pair $`(k,-k)`$ with the same ordered two-mode Fock space used for every other interior pair. Unitary Fourier mixing of the translated jump labels leaves the total dissipator unchanged. The pair Hamiltonian and the two jumps per family become

```math
\begin{aligned}
H_k&=\epsilon(k)n_k+\epsilon(-k)n_{-k}
  +(2iD\sin k\, c_k^\dagger c_{-k}^\dagger+\mathrm{h.c.}),\\
\epsilon(k)&=h+2\mathrm{Re}(J e^{ik}),\\
L_{\mu,\pm k}&=u_\mu(\pm k)c_{\pm k}+w_\mu(\pm k)c_{\mp k}^\dagger,\qquad
u_\mu(k)=\sum_r u_{\mu r}e^{irk},
\end{aligned}
```

with the same Fourier convention for $`w_\mu`$. Write $`\mathcal G_k(t)`$ for this two-mode generator. An even observable on the pair commutes with odd operators on disjoint modes. All other dissipators vanish on it in the adjoint equation, as do the other Hamiltonian commutators. Odd expectations vanish throughout because parity invariance of states is preserved. Thus the physical pair marginal obeys the ordinary two-mode Lindblad equation with generator $`\mathcal G_k(t)`$. No factorization assumption on a general input is needed.

At two interior momenta $`k,\ell`$ put $`d=|k-\ell|`$. Write $`p(A)`$ for the operator norm and $`q(\Phi)`$ for the trace-norm induced superoperator norm. In the common Fock basis the bounds are

```math
\begin{aligned}
p(H_k-H_\ell)&\le6d,\\
p(L_{\mu,\pm k})&\le\sqrt3\,a_\mu,\\
p(L_{\mu,\pm k}-L_{\mu,\pm\ell})&\le\sqrt2\,a_\mu d.
\end{aligned}
```

Indeed each number coefficient changes by at most $`2|J|d`$, and the pairing term and its adjoint together cost at most $`4|D|d`$. For a linear fermionic operator $`A`$, its squared norm is bounded by $`p(\{A,A^\dagger\})`$. Cauchy–Schwarz on its Fourier coefficients gives the two jump bounds, since $`\sum_{r=-1}^1r^2=2`$.

In the induced trace norm, expanding both products in the dissipator gives

```math
q(\mathcal D[A]-\mathcal D[B])
\le 2(p(A)+p(B))p(A-B).
```

Summing both signs over families and adding the commutator bound gives $`q(\mathcal G_k(t)-\mathcal G_\ell(t))\le C d`$ with $`C=12+8\sqrt6`$. There is no time derivative of a control in this estimate.

The two vacuum marginals start equal. With $`\Phi_k(T,t)`$ the propagator of $`\mathcal G_k`$, variation of constants gives

```math
\rho_k(T)-\rho_\ell(T)=\int_0^T
\Phi_k(T,t)\bigl[(\mathcal G_k(t)-\mathcal G_\ell(t))\rho_\ell(t)\bigr]\,dt .
```

The integrand before propagation is Hermitian. Trace-norm contraction of the completely positive trace-preserving propagator bounds the norm of the difference by $`CTd`$. The first-mode occupation contrast is at most this large. Choose $`k=\pi/2-\pi/N`$ and $`\ell=\pi/2+\pi/N`$, which belong to distinct interior pairs. Whole-state success forces occupations at least $`0.9`$ and at most $`0.1`$, respectively. Therefore

```math
T\ge\frac{0.8\,N}{2\pi C}.
```

## Erasing the input and fixing the unpaired momenta

Set $`H=0`$ and use one unit-rate family, the bond jump of [Diehl et al., Eq. (3)](https://arxiv.org/pdf/1105.5947#page=2) with the closing bond included,

```math
b_j=\tfrac12(c_j-c_{j+1}+c_j^\dagger+c_{j+1}^\dagger).
```

These four coefficients saturate the jump budget. Each $`b_j`$ combines two Majorana operators, $`c_j+c_j^\dagger`$ and $`-i(c_{j+1}-c_{j+1}^\dagger)`$, with weights $`1/2,-i/2`$. Every Majorana appears once. Thus the $`b_j`$ satisfy the canonical anticommutation relations and have a unique common vacuum $`|\Omega\rangle`$. The Fourier transform is

```math
b_k=\tfrac12(1-e^{ik})c_k+\tfrac12(1+e^{ik})c_{-k}^\dagger .
```

In particular $`b_0=c_0^\dagger`$ and $`b_\pi=c_\pi`$. The vacuum of the $`b`$ modes has momentum zero filled and momentum $`\pi`$ empty. A protocol starting the coherent stage instead from the physical vacuum would have zero target overlap. Neither unpaired occupation can change under a translation-invariant quadratic Hamiltonian.

Let $`Q=\sum_j b_j^\dagger b_j`$. The adjoint dissipator of $`b_j`$ sends its own number projector to its negative and vanishes on each of the other number projectors. Hence

```math
1-\langle\Omega|\rho(t)|\Omega\rangle
\le \langle Q\rangle_t=e^{-t}\langle Q\rangle_0\le N e^{-t}.
```

The inequality follows from the integer spectrum of $`Q`$ and its unique zero vector up to scale. At $`T_0=\log(10^4 N)`$, the trace distance (half the trace norm of the difference) to the vacuum projector is at most $`\sqrt{10^{-4}}=0.01`$ by the pure-state fidelity bound. This estimate holds for correlated and non-Gaussian inputs. The subsequent unitary preserves that distance, so the final probability of any event differs by at most $`0.01`$ from its value for the ideal start $`|\Omega\rangle`$.

## Turning off the pairing

Turn off the dissipator and run

```math
H(\lambda)=\frac N2 I+
\frac12\sum_j\bigl(-c_j^\dagger c_{j+1}
+\lambda c_j^\dagger c_{j+1}^\dagger+\mathrm{h.c.}\bigr)
```

from $`\lambda=1`$ to $`0`$. Direct expansion gives $`H(1)=Q`$. The final Hamiltonian is the target hopping Hamiltonian divided by two plus a constant. The bond budget is $`(1+\lambda)/2\le1`$.

For $`k\in(0,\pi)`$, write $`s=\sin k`$ and $`x=|\cos k|`$. In the basis of the pair vacuum and $`i c_k^\dagger c_{-k}^\dagger|00\rangle`$, the even block up to a scalar is

```math
\cos k\,\sigma_z+\lambda s\,\sigma_x,\qquad
R^2=x^2+\lambda^2 s^2 .
```

The two eigenvalues after centering are $`\pm R`$, and both odd states have centered energy zero. The ideal input therefore starts in each even ground state. The two unpaired occupations remain correct. At $`\lambda=0`$ the pair ground state is full for positive cosine and empty for negative cosine.

Put $`\delta=\sin(\pi/N)=\min_k|\cos k|`$ and $`v=1/100`$. Use one schedule for the entire ring,

```math
-\dot\lambda=v\delta^{3/4}(\lambda^2+\delta^2)^{5/8},
\qquad
T_1=\frac1{v\delta}\int_0^{1/\delta}\frac{du}{(1+u^2)^{5/8}}
\le\frac{5}{v\delta}.
```

Splitting the integral at one proves the bound. This speed is proportional to a power $`5/4`$ of the smallest pair energy scale up to constant factors. The power is large enough for a finite time integral after rescaling, yet small enough to make the excitation probabilities summable over the ring. See [prior work on varying the speed along a path](../references/RELATED_WORK.md#scheduled-preparation).

## An error estimate that sums over the ring

Let $`\theta`$ be the polar angle of $`(\lambda s,0,\cos k)`$. Then

```math
|\dot\theta|=\frac{xs|\dot\lambda|}{R^2},\qquad
\int_0^{T_1}|\dot\theta|\,dt\le\pi/2.
```

The angle is monotone within one quadrant. The real eigenvectors can be chosen as $`(-\sin(\theta/2),\cos(\theta/2))`$ for the ground state and $`(\cos(\theta/2),\sin(\theta/2))`$ for the excited state. Removing their dynamical phases gives the exact amplitude equations

```math
\begin{aligned}
\dot a_+&=\tfrac12\dot\theta\,e^{i\phi}a_-,\qquad
\dot a_-=-\tfrac12\dot\theta\,e^{-i\phi}a_+,\\
\dot\phi&=2R,\qquad (a_-(0),a_+(0))=(1,0).
\end{aligned}
```

Define $`g=|\dot\theta|/(4R)`$. It has at most one interior maximum. In fact the sign of its logarithmic derivative with respect to positive $`\lambda`$ is the sign of $`5x^2-12s^2\delta^2-7s^2\lambda^2`$. Consequently its total variation is at most $`2\max g`$. Using $`R^2\ge(x^2+\lambda^2)/2`$ and $`x\ge\delta`$ gives

```math
g=\frac{vxs\delta^{3/4}(\lambda^2+\delta^2)^{5/8}}{4R^3}
\le\frac{v x\delta^{3/4}}{\sqrt2(x^2+\lambda^2)^{7/8}}
\le\frac{v}{\sqrt2}\left(\frac{\delta}{x}\right)^{3/4}.
```

Integrate the first amplitude equation by parts using $`e^{i\phi}=(d e^{i\phi}/dt)/(2iR)`$. As $`\dot\theta`$ has fixed sign, the absolute contributions from the endpoints, the derivative of $`g`$ and the derivative of $`a_-`$ are bounded by

```math
\begin{aligned}
|a_+(T_1)|&\le 2\max g + \int_0^{T_1}|\dot g|\,dt
 +\max g\int_0^{T_1}|\dot a_-|\,dt\\
&\le (4+\pi/4)\max g
\le 4v(\delta/x)^{3/4}.
\end{aligned}
```

Here $`|a_\pm|\le1`$ and $`|\dot a_-|\le|\dot\theta|/2`$. No asymptotic expansion of the amplitudes is needed.

Each distance $`r\pi/N`$ to $`\pi/2`$ on the interior half-grid occurs at most twice, for odd positive integers $`r`$. Thus $`x=\sin(r\pi/N)\ge 2r/N`$ and

```math
\sum_{k\in K_N\cap(0,\pi)}
 \left(\frac{\delta}{|\cos k|}\right)^{3/2}
 \le2(\pi/2)^{3/2}\sum_{r=1}^\infty r^{-3/2}
 \le6(\pi/2)^{3/2}\le12.
```

Failure of the entire target pattern for the ideal start requires at least one pair excitation. The union bound on the commuting final measurements gives ideal infidelity at most $`192v^2`$. Including the cooling error, every input has final squared overlap at least $`1-192v^2-0.01=0.9708`$. Since $`\delta\ge 2/N`$, the total time $`T_0+T_1`$ is linear in $`N`$, proving the upper bound.

The [finite checks](../verification/README.md#scheduled-controls) test the periodic bond signs, the full Fock-space spectrum, the two-mode dynamics and a failed preparation with the same initial gap. The proof concerns the order of elapsed time at fixed overlap. It leaves the optimal constant, physical bath realization and control precision open.

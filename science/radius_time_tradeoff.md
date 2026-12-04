# The optimal radius–time law

## Model and theorem

On a periodic ring with $`N=4M+2`$ sites and one fermionic mode per site, the target fills the momenta with $`\cos k>0`$. The generator is autonomous and invariant under one-site translation. Linear jumps have radius at most $`R`$, and the total squared jump amplitude at each sampled momentum pair is bounded by $`\Gamma`$. Require one common time at which every physical input has squared target overlap at least $`f\in(0,1)`$. For $`C_f\log^2N\le R\le N/2`$, the optimum over the [paired model](paired_reservoirs.md) obeys

```math
\log(1+\Gamma t_{\min})=
\Theta_f\left(\log\log N+\left[\log\frac{2N}{R+1}\right]^3\right).
```

For every fixed $`p>0`$, the smallest radius allowing $`\Gamma t\le N^p`$ is $`N\exp[-\Theta_{f,p}((\log N)^{1/3})]`$. The paired converse permits arbitrary strength, range and pairing in the translation-invariant quadratic Hamiltonian, along with pairing in the linear jumps. The upper bound uses two separate linear jump families with $`H=0`$.

## Fejér polynomial and its bounds

Let $`d\ge10`$ be an integer, $`F_d(u)=\sin^2(du/2)/(d\sin^2(u/2))`$ with $`F_d(0)=d`$, and $`x_d=(1/2\pi)F_d*\operatorname{sgn}(\cos)`$ on the circle. This real even trigonometric polynomial has degree $`d-1`$, is bounded by one in magnitude, and satisfies $`x_d(k+\pi)=-x_d(k)`$. For a point on the positive half band, write $`k=\pi/2-\delta`$ by reflection, where $`0\le\delta\le\pi/2`$ is the distance to the nearest Fermi point. The exact expression is

```math
x_d(k)=\frac1\pi\left[\int_0^\delta F_d(u)\,du-\int_{\pi-\delta}^{\pi}F_d(u)\,du\right].
```

On $`0\le u\le 1/d`$, $`F_d(u)\ge (4/\pi^2)d`$ by the chord bound for sine in the numerator and $`\sin(u/2)\le u/2`$ in the denominator. The far integral is at most $`2\delta/d`$. If $`\delta\le1/d`$ this gives a lower bound proportional to $`d\delta`$. If $`\delta\ge1/d`$, use the first interval alone for the positive integral and $`\pi/d`$ for the negative integral. For $`d\ge10`$ these yield

```math
|x_d(k)|\ge \tfrac1{40}\min(1,d\delta),
\qquad
\operatorname{sgn}x_d(k)=\operatorname{sgn}\cos k .
```

The $`1/40`$ constant is valid since $`(4/\pi^2-\pi/10)/\pi>1/40`$. The wrong-half segment of the Fejér convolution lies outside the interval $`[-\delta,\delta]`$. Since $`F_d(u)\le \pi^2/(d u^2)`$ for $`0<u\le\pi`$,

```math
1-|x_d(k)|\le \frac2\pi\int_\delta^\pi F_d(u)\,du
\le \frac{2\pi}{d\delta}.
```

## Jump families, total error, and minimum rate

Put $`S_d=N/d`$ and use the [inherited geometric-root polynomial](construction.md#positive-momentum-filters)

```math
p_s(z)=\prod_{j=0}^{s^2-1}(z+e^{-j/s}).
```

Write $`h_+(k)=(1+x_d(k))p_s(x_d(k))/(2p_s(1))`$ and $`h_-(k)=h_+(k+\pi)`$. The gain and loss occupation rates are $`a(k)=\Gamma|h_+(k)|^2/4`$ and $`b(k)=\Gamma|h_-(k)|^2/4`$. Fourier coefficients of the two amplitudes, with the common factor $`\sqrt\Gamma/2`$, define two translated real creation and annihilation jump families. Each amplitude is bounded by one, so each per-momentum total rate is at most $`\Gamma/2`$ and every pair, including the convention of counting the scalar values at $`0,\pi`$ twice, respects $`\Gamma`$. The strict support radius is at most $`(d-1)(s^2+1)`$.

At distance $`\delta_j=(2j+1)\pi/N`$ from a nearest Fermi point there are at most four modes. Write $`u=|x_d(k)|`$. The stationary wrong probability is bounded by the square of the ratio of wrong to correct amplitudes:

```math
e_\infty(k)\le
\left[\frac{1-u}{1+u}\frac{|p_s(-u)|}{p_s(u)}\right]^2.
```

The polynomial ratio is at most one for all $`u\ge0`$, so $`e_\infty(k)\le 4 S_d^2/(2j+1)^2`$. With $`\epsilon=1-f`$, choose $`J=\lceil 32 S_d^2/\epsilon\rceil`$. Summing over $`j\ge J`$ then costs at most $`\epsilon/4`$. There are at most $`4J`$ remaining modes. Assume $`d\le N/2`$, as in the radius choice below. At all grid points $`u\ge c/S_d`$ since the nearest distance is $`\pi/N`$. Choose $`s\ge2`$ with $`(s^2-1)/s\ge\log(S_d/c)`$ and $`q_0^{2(s-1)}\le\epsilon/(16J)`$ where $`q_0=\tanh(1/2)`$. Such $`s`$ is $`O_f(\log(2S_d))`$. For $`u\in[e^{-(s^2-1)/s},1]`$, at least $`s-1`$ roots differ from $`u`$ by at most one in logarithm, giving $`|p_s(-u)|/p_s(u)\le q_0^{s-1}`$. The remaining modes cost at most $`\epsilon/4`$, so the total wrong-occupation budget is at most $`\epsilon/2`$.

The correct coarse factor $`(1+u)/2`$ is at least $`1/2`$, and $`p_s(u)\ge p_s(0)`$. The inherited estimate $`p_s(0)/p_s(1)\ge \exp[-(s^3+s+2)/2]`$ gives $`g_{\min}\ge(\Gamma/16)\exp[-s^3-s-2]`$, with $`g=a+b`$. The occupation equations hold even for non-Gaussian input states. The sum of the commuting wrong-occupation projectors dominates the projector onto the complement of the target state. Therefore

```math
1-F_{\rho_0}(t)\le \epsilon/2+N e^{-g_{\min}t}
```

for every physical input. This yields $`\Gamma t\le C\log(2N/\epsilon)\exp[C_f \log^3(2S_d)]`$.

## Radius and scope

Set $`L_R=\log(2N/(R+1))`$ and $`d=\lfloor (R+1)/(K_f L_R^2)\rfloor`$. The assumption $`R\ge C_f\log^2N`$ with large enough $`C_f`$ ensures $`d\ge10`$, and $`d\le N/2`$ by construction. The floor leaves $`d`$ within a factor of two of its defining quotient. Since $`R\le N/2`$, this gives

```math
\log(2S_d)
\le L_R+\log(2 K_f L_R^2)
\le C(1+\log K_f)L_R .
```

Consequently $`d(s^2+1)\le R+1`$ by taking $`K_f`$ above a constant times $`(1+\log K_f)^2`$. The strict jump radius $`(d-1)(s^2+1)`$ then fits the budget.

The [paired theorem](paired_reservoirs.md) gives $`\Gamma t\ge c_f\log N`$ with an all-odd pair input and $`\log(1+\Gamma t)\ge c_f[\log(N/(R+1))]^3`$ for sufficiently large $`N/(R+1)`$. At the remaining radii the second logarithmic term is bounded. Together the time lower bounds match the upper bound on the stated interval. Taking $`R=N\exp[-a_{f,p}(\log N)^{1/3}]`$ with small positive $`a_{f,p}`$ gives the polynomial-time upper bound. The paired converse gives the necessary scale.

## Attribution and resources

[Reservoir Locality](https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/tree/293b8e6914d8ff85ed3605d6c85dc95abfef4b61) supplies the geometric-root filter. The [compact construction](construction.md) develops its realization and all-input overlap estimate. The new step composes the inherited filter with a Fejér polynomial and uses separate error budgets near and far from the two Fermi points. Far from each crossing, the Fejér tail is square-summable on the momentum grid. The required number of accurate edge modes depends on the inverse normalized radius.

[Westhoff, Murciano and Moroder](https://arxiv.org/html/2610.13784v1) study the tradeoff between spatial tails and relaxation for critical quadratic targets. Appendix F evaluates specified truncated filters. [Tang, Barad and Wen](https://arxiv.org/html/2610.40628v1) characterize when an exact target is compatible with local dark-state jumps. The result here allows an approximate stationary state and fixes a strict radius, a sampled pair cap, and a whole-register overlap from every physical input. The constants are asymptotic and may give long absolute times on finite rings.

[Reproduce the finite diagnostics](../verification/README.md).

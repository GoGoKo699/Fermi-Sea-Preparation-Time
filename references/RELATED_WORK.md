# Related work and attribution

The task is to prepare the critical hopping-chain Fermi sea at fixed whole-state overlap from every physical input. The [scheduled theorem](../science/scheduled.md) charges coherent and dissipative strength per cell at every time. The autonomous results impose a different resource constraint. The [paired-reservoir theorem](../science/paired_reservoirs.md) permits pairing in the translated linear jumps and in the quadratic Hamiltonian. It bounds the jump radius and per-pair rate, with unrestricted coherent range and strength. The [separate gain/loss theorem](../science/time_converse.md) retains explicit finite-size estimates under a per-momentum rate cap.

## The spatial companion

[Reservoir Locality][1] derives the discrete root-deletion argument and constructs strictly supported gain/loss filters that make the stationary error small at radius $`\Theta((\log N)^2)`$. Those filters have cubic-logarithmic normalized log-time. The [companion's jump-only result][1d] shows the same minimum stationary radius even when the translation-invariant quadratic Hamiltonian is unrestricted.

The paired converse here uses the stationary gain and loss Gram matrices to bound dissipative selectivity and pair parity to bound finite-time preparation. Applying a local Taylor approximation and the discrete root estimate gives $`\log(1+\Gamma t)\ge c_f[\log(N/(R_J+1))]^3`$. Thus the inherited slow construction attains the optimum order throughout the fixed sublinear-power radius regime in which it fits. The original separate gain/loss converse uses a weighted root depth and Jensen attenuation to give an explicit finite-size bound for that subclass.

The [matched finite-radius construction](../science/radius_time_tradeoff.md) composes the inherited geometric roots with a classical Fejér average of the occupation step. The average is itself a bounded polynomial of finite Fourier degree. Squaring the wrong-to-correct amplitude ratio makes the bulk error summable, so the geometric roots only need to control the remaining edge region. This controls total stationary error and the minimum physical damping rate at the same strict radius.

## Exact locality and relaxation results

| Source | Operational model and established result | Relation to the present theorem |
| --- | --- | --- |
| Westhoff, Murciano and Moroder [2] | Exact target-preserving quadratic dynamics built from linear combinations of target Bogoliubov annihilators. Under translation invariance, momentum weights determine the relaxation rate; stronger suppression of critical algebraic jump tails forces stronger algebraic growth of preparation time. Appendix F studies specified strictly truncated filters and their overlaps. | The present stationary state may be a mixed approximation. Coefficients and jump families may vary arbitrarily with size. The lower bound optimizes over general strictly supported linear jumps at fixed global overlap and all-input time. The jumps may use any size-dependent profile. |
| Tang, Barad and Wen [3] | A spectral criterion for exponentially local dark-state linear jumps. Sign-changing Fermi-level crossings obstruct exact local preparation. Their end matter distinguishes efficient spectral-filter evaluation from mixing; uniform momentum weights give logarithmic mixing but need not be local. | The present finite-size problem permits approximate stationarity and growing strict support. It quantifies time at fixed nonzero overlap on a growing finite ring and allows size-dependent finite-support jumps. |
| Zhan et al. [4] | Spectrally filtered Lindblad preparation, mixing-time bounds for quasifree models, and rapid mixing for specified weakly interacting gapped spin and fermion classes. The filtered jumps are constructed from Hamiltonian evolution. | These positive results do not impose the present strict-support constraint on a critical Fermi-sea reservoir. A short abstract mixing time is not a statement that the required filtered jumps have logarithm-squared strict spatial support. |

For [2], the normalization $`\lVert B\rVert_{\mathrm{op}}=1`$ makes the overall dissipative scale explicit. Equations (6)–(8) and Appendix C relate momentum-weight zeros to spatial tails and asymptotic relaxation. Appendix F explains how small amplitudes amplify truncation errors and how profile changes alter finite-size performance. The paired converse allows those profile changes and applies uniformly to all admissible linear jump families.

The matching upper bound uses size-dependent strictly supported jumps and permits a controlled stationary error in squared whole-state overlap. It assigns a lower damping rate to every sampled momentum while keeping that aggregate error small. The construction addresses the optimization under a hard radius and fixed fidelity, whereas [2] starts with exact-target reservoirs and analyzes particular truncations, and [3] imposes an exact local dark-state condition.

In [3], the jump functions used for exact locality are shared across system sizes. Its end matter gives $`G\propto hP_+`$ and a mixing bound proportional to $`\Delta_h^{-2}\log(N/\epsilon^2)`$; the uniform-weight choice $`G\propto P_+`$ instead has constant mode damping. At a sign-changing Fermi crossing the latter spectral projector is nonlocal. Neither comparison contradicts a time lower bound that simultaneously charges strict spatial support and whole-state fidelity.

## Classical approximation ingredients

Root clustering and root-potential estimates are classical approximation tools. Newman's original paper [5], especially Lemma 3, supplies the continuous complex-root integral budget underlying the argument. Geometrically clustered roots give root-exponential rational approximation. Sherstov's Theorem 5.1 [6] gives sharp uniform rational sign-approximation error on an arithmetic grid; inverse-polynomial error already produces a logarithm-squared degree scale. That scale is not claimed as new approximation theory here.

The discrete curved momentum grid and the total-error budget needed for a whole-state overlap are treated in the spatial companion [1]. The separate gain/loss proof adds a logarithmic weight to that root budget. It then uses standard polynomial growth estimates and Jensen's formula to turn forced root depth into attenuation of an actual gain or loss rate near a Fermi point. This controls a physical rate polynomial, including common factors and roots near sampled momenta.

Ordinary rational approximation only controls a ratio. Here

```math
n(k)=\frac{a(k)}{a(k)+b(k)},
\qquad
g(k)=a(k)+b(k).
```

A common positive multiplier changes $`g`$ without changing $`n`$. Its realization also affects polynomial degree and hence support. Consequently an approximation-error or rational-degree bound alone does not fix the preparation time. The speed requirement makes a short local approximation accurate enough relative to the rates, forcing its rational degree to be large. Restricted-denominator approximation is itself an established topic [9]; the present claim is the stated finite-grid, aggregate-error, rate-normalized preparation bound.

Trefethen, Nakatsukasa and Weideman [8] explain exponential and tapered root/pole clustering using potential-theoretic models. Their work provides useful context for the construction and the root geometry. Neither the use of clustered roots nor the use of logarithmic potentials is an independent contribution of this project.

## Gaussian tensor-network antecedent

Franco-Rubio and Cirac [7] study the same critical hopping-chain target through Gaussian fermionic matrix product states. Their rigorous inapproximability theorem requires superpolynomial Gaussian-MPS bond dimension; their CFT and numerical analysis explores sharper scales. Appendix D constructs rational momentum occupations from polynomials and uses logarithmically distributed roots. This supplies an important representational antecedent, including the filter mechanism.

Virtual bond dimension, dissipative jump support and physical preparation time are different resources. The Gaussian-MPS theorem does not directly bound the minimum occupation damping rate of every bounded-strength reservoir. Our autonomous analysis concerns Gaussian Lindblad dynamics with finite-support jumps.

## Scheduled preparation

[Diehl et al.][10] give precisely the creation and annihilation combination used in the [cooling stage](../science/scheduled.md#erasing-the-input-and-fixing-the-unpaired-momenta). See Eq. (3) and Fig. 1 of their preprint. They study an open dissipative wire with unpaired Majoranas at the ends. Here the last bond closes the ring. We track the unpaired **Fourier** modes at zero and $`\pi`$, which must already be correct when cooling ends. The cooled state is an intermediate state.

Varying the speed of an interpolation with a power of its gap is an established adiabatic method. See Sec. VI of [Jansen, Ruskai and Seiler][11] and the AQC(p) analysis of [An and Lin][12]. The [present ramp](../science/scheduled.md#turning-off-the-pairing) uses one speed proportional to a $`5/4`$ power of a common gap scale. A separate estimate for every interior momentum pair gives an excitation probability bounded by a constant times $`(\delta/|\cos k|)^{3/2}`$. The decay with momentum distance makes the **sum** of errors finite at linear time.

[Espinós et al.][13] use invariant-based control for high-fidelity passage across critical points in Ising and long-range Kitaev models. [Kou et al.][14] optimize an adiabatic-impulse protocol for crossing a critical point and study defect scaling. [Bentes de Sales and Zawadzki][15] examine competing gaps and symmetry sectors in a driven Kitaev chain. These are close precedents for shaping coherent controls. The endpoint here is the critical hopping sea on a finite periodic grid. We bound the probability of any wrong occupation after resetting arbitrary inputs, including non-Gaussian ones.

Linear-depth preparation of a Gaussian reference state with matchgates is also established, for example by [Dallaire-Demers et al.][16]. [Langer et al.][17] study gate counts and exact or approximate preparation at prescribed circuit depth from product states. A circuit starting from a chosen input has a different resource accounting from a translation-invariant generator that must erase an unknown state and is bounded at each instant.

The comparison concerns the combination of an all-input endpoint guarantee, a summable finite-ring error estimate and an elapsed-time lower bound for the full stated scheduled class. The [lower bound](../science/scheduled.md#why-adjacent-momenta-require-linear-time) covers simultaneous time-dependent jumps and coherent couplings. It uses no stationarity assumption. The comparisons above identify specific precedents and do not establish priority.

## References

The machine-readable bibliography is [references.bib](references.bib).

1. *Fermi Sea Reservoir Locality*, scientific repository, revision [293b8e6914d8ff85ed3605d6c85dc95abfef4b61][1]. See the [range converse][1a], [construction][1b], [preparation costs][1c], and current [jump-only theorem][1d].
2. P. Westhoff, S. Murciano and M. Moroder, *Locality-Preparation Time Tradeoffs in Dissipative Quantum Systems*, [arXiv:2610.13784v1][2] (2026). See the main setup, Appendix C, and Appendix F.
3. Q. Tang, R. Barad and X. Wen, *Locality in Dissipative Ground-State Preparation*, [arXiv:2610.40628v1][3] (2026). See the exact spectral criterion and the spectral-filtering end matter.
4. Y. Zhan et al., *Rapid quantum ground state preparation via dissipative dynamics*, Phys. Rev. X **16**, 011004 (2026), [DOI][4a]; [arXiv:2503.15827v3][4]. See Sec. II, Theorems 1–3, and their model restrictions.
5. D. J. Newman, *Rational approximation to* $`|x|`$, Michigan Math. J. **11**, 11–14 (1964), [DOI][5].
6. A. A. Sherstov, *The Intersection of Two Halfspaces Has High Threshold Degree*, SIAM J. Comput. **42**, 2329–2374 (2013), [DOI][6]; [author manuscript][6a].
7. A. Franco-Rubio and J. I. Cirac, *Gaussian matrix product states cannot efficiently describe critical systems*, Phys. Rev. B **106**, 235136 (2022), [DOI][7]; [arXiv:2204.02478][7a].
8. L. N. Trefethen, Y. Nakatsukasa and J. A. C. Weideman, *Exponential node clustering at singularities for rational approximation, quadrature, and PDEs*, Numer. Math. **147**, 227–254 (2021), [DOI][8]; [author manuscript][8a].
9. E. H. Kaufman Jr. and G. D. Taylor, *Uniform approximation by rational functions having restricted denominators*, J. Approx. Theory **32**, 9–26 (1981), [DOI][9].
10. S. Diehl, E. Rico, M. A. Baranov and P. Zoller, *Topology by dissipation in atomic quantum wires*, [arXiv:1105.5947v1][10] (2011).
11. S. Jansen, M.-B. Ruskai and R. Seiler, *Bounds for the adiabatic approximation with applications to quantum computation*, [arXiv:quant-ph/0603175v3][11] (2007).
12. D. An and L. Lin, *Quantum linear system solver based on time-optimal adiabatic quantum computing and quantum approximate optimization algorithm*, [arXiv:1909.05500v3][12] (2022).
13. H. Espinós et al., *Invariant-based control of quantum many-body systems across critical points*, [arXiv:2309.05469v2][13] (2024).
14. H.-C. Kou et al., *Optimized adiabatic-impulse protocol preserving Kibble-Zurek scaling with attenuated anti-Kibble-Zurek behavior*, [arXiv:2601.21435v2][14] (2026).
15. R. Bentes de Sales and K. Zawadzki, *Minimal action shortcut to adiabaticity in a driven Kitaev chain: competing gaps in a topological transition at finite-time*, [arXiv:2604.26146v1][15] (2026).
16. P.-L. Dallaire-Demers et al., *Low-depth circuit ansatz for preparing correlated fermionic states on a quantum computer*, [arXiv:1801.01053v1][16] (2018).
17. M. Langer et al., *Matchgate circuit representation of fermionic Gaussian states: optimal preparation, approximation, and classical simulation*, [arXiv:2603.05675v2][17] (2026).

[1]: https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/tree/293b8e6914d8ff85ed3605d6c85dc95abfef4b61
[1a]: https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/293b8e6914d8ff85ed3605d6c85dc95abfef4b61/science/range_lower_bound.md
[1b]: https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/293b8e6914d8ff85ed3605d6c85dc95abfef4b61/science/reservoir_construction.md
[1c]: https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/293b8e6914d8ff85ed3605d6c85dc95abfef4b61/science/preparation_costs.md
[1d]: https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/main/science/jump_radius.md
[2]: https://arxiv.org/abs/2610.13784v1
[3]: https://arxiv.org/abs/2610.40628v1
[4]: https://arxiv.org/abs/2503.15827v3
[4a]: https://doi.org/10.1103/wzb3-dbg9
[5]: https://doi.org/10.1307/mmj/1028999029
[6]: https://doi.org/10.1137/100785260
[6a]: https://web.cs.ucla.edu/~sherstov/pdf/hshs.pdf
[7]: https://doi.org/10.1103/PhysRevB.106.235136
[7a]: https://arxiv.org/abs/2204.02478
[8]: https://doi.org/10.1007/s00211-020-01168-2
[8a]: https://people.maths.ox.ac.uk/trefethen/clustering.pdf
[9]: https://doi.org/10.1016/0021-9045(81)90018-6
[10]: https://arxiv.org/abs/1105.5947v1
[11]: https://arxiv.org/abs/quant-ph/0603175v3
[12]: https://arxiv.org/abs/1909.05500v3
[13]: https://arxiv.org/abs/2309.05469v2
[14]: https://arxiv.org/abs/2601.21435v2
[15]: https://arxiv.org/abs/2604.26146v1
[16]: https://arxiv.org/abs/1801.01053v1
[17]: https://arxiv.org/abs/2603.05675v2

# Reproduce the finite checks

Run both checks from the repository root with Python 3.11 or newer.

```bash
python3 -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python3 verification/run_all.py
OPENBLAS_NUM_THREADS=1 python3 verification/scheduled.py
```

The first command after installation runs the autonomous suite and writes [results.json](results.json). A different destination can be supplied with `--output PATH`. The paired diagnostic uses a fixed seed. The suite normally takes a few seconds. The report records the interpreter and dependency versions used. The [scheduled check](scheduled.py) reports to standard output and raises an error on failure.

## What is checked

| Diagnostic | Independent calculation | Scope |
|---|---|---|
| Occupation dynamics and target overlap | A full Jordan–Wigner Fock-space Lindblad matrix, including Fourier jump-label mixing and a number-conserving Hamiltonian, is exponentiated and compared with the population equations. | Three modes, five times, including a correlated non-Gaussian input. Three modes is an algebra check, rather than an example on the theorem's $`N=4M+2`$ grid. |
| Paired reservoir | Exact two-mode Fock dynamics tests mixed linear jumps, the Nambu covariance and stationary Gram inequalities, the scalar unwanted-rate bound, and the bound on even-pair probability from an odd input. | 64 deterministic pairs with pairing amplitudes up to $`10^8`$, evaluated at four elapsed times. |
| Worst input | The smallest eigenvalue of the evolved target projector is compared with the complementary Fock input and the full product formula. | A matrix calculation over every input state in the small system, rather than sampling a few Gaussian inputs. |
| Spectator reference | The full small-system channel is applied to diagonal and off-diagonal blocks of a system–reference entangled state. | Checks positivity, trace, reduction and target population. This does not assert a new diamond-distance preparation theorem. |
| Geometric-root construction | Direct logarithmic products over all momenta are compared with an independent 80-digit nearest-mode calculation, and the worst-input overlap equation is solved in logarithmic time. | Ideal unrounded filters at $`N=66,258,1026,4098,16386`$. |
| Finite-radius construction | A directed-interval calculation encloses every rate and the whole-state error bound on a 1,026-site ring. Independent FFT and direct polynomial calculations check the Fejér bounds, damping floor and strict Fourier support. | Five finite rings through 262,146 sites. The interval check uses 40 decimal digits. |
| Large-size rate exponent | High-precision nearest-mode rates are bracketed by the explicit geometric-root sums. | Sizes through $`4\times10^{32}+2`$; only the minimum occupation rate is evaluated at these sizes. These rows are not full-grid time calculations. |
| Weighted root argument | Root deletion and the clipped weighted kernel bound are evaluated on the tangent grid. | Real sample poles, almost coincident roots, negative roots, imaginary and nonreal roots, roots near the window boundaries, and very small or large roots. |
| Clipping and normalization | Near-root Jensen geometry, Chebyshev complex growth, and finite-grid Bernstein sampling are checked separately. | Includes positive polynomials with cancelling monomials and positive trigonometric peaks centred between sample nodes. |
| Final finite certificate | The exact $`Z_N(R,f)`$ and logarithmic time bound are evaluated with 100-digit arithmetic and exact integer cube-root grid indices. | Includes failed-condition and weak finite rows rather than treating the asymptotic theorem as a useful small-size numerical bound. |

The full-channel calculation does not factor the fermionic channel into ordinary qubit channels. Only the commuting occupation algebra has the product evolution used in the theorem. Jordan–Wigner signs remain in the matrix calculation.

## Recorded results

The checked environment was Python 3.12.14, NumPy 2.3.5 and mpmath 1.3.0. The full Fock-space target-effect comparison had maximum absolute entry error below $`4\times10^{-15}`$; occupation errors were below $`2\times10^{-15}`$. The non-Gaussian input has connected occupation correlation $`1/4`$. Small negative output eigenvalues of order $`10^{-16}`$ are numerical roundoff.

The paired diagnostic [also runs on its own](paired_reservoirs.py). It checks both target occupations, both matrix inequalities, and the finite-time parity bound for the physical input $`|01\rangle`$. The comparatively larger covariance stationarity residual at strong pairing reflects floating-point cancellation in the finite diagnostic.

The root diagnostics use the converse's final window $`a=\lceil N^{1/3}\rceil`$ and clipping point $`\ell=x_{a-1}`$. The Jensen geometry rows test five centers across the full allowed $`[-\ell,\ell]`$ range, including its endpoints, under $`\ell\le1/16`$. The finite-certificate rows use the final $`m=\lfloor4E_f\rfloor+1`$, $`Z_N(R,f)`$ and sampling conditions directly from [the temporal converse](../science/time_converse.md); no earlier auxiliary near-Fermi scale is used.

For the ideal geometric-root filter with parameter $`\epsilon=0.1`$ and requested all-input target overlap $`0.9`$:

| Sites | $`s`$ | Formal radius $`s^2`$ | $`\log(\Gamma/g_{\min})`$ | $`\log(\Gamma t_{\mathrm{worst}})`$ |
|---:|---:|---:|---:|---:|
| 66 | 7 | 49 | 221.22287 | 222.51754 |
| 258 | 7 | 49 | 282.67934 | 283.97402 |
| 1026 | 8 | 64 | 457.16212 | 458.45680 |
| 4098 | 9 | 81 | 681.32620 | 682.62087 |
| 16386 | 11 | 121 | 1242.17069 | 1243.46536 |

All logarithms are natural. At $`N=66`$ the formal radius exceeds half the ring; periodic offsets can be combined. That row checks dynamics and conventions, rather than an efficient finite-size design. Integer jumps in $`s`$ make finite ratios with $`(\log N)^3`$ nonmonotone. The very large nearest-mode rows approach the leading coefficient one without constituting a proof of that limit.

The construction's stationary infidelity is very small in these examples. The displayed floating-point overlap can round to one; `stationary_log_overlap` and `stationary_infidelity` in the report retain the small error instead of asserting exact purity.

## Scheduled controls

[The scheduled check](scheduled.py) uses six-site creation and annihilation matrices with explicit fermionic signs. It verifies the bond anticommutators, the adjoint decay of the total excitation count, the equality to the starting Hamiltonian and the singletons at zero and $`\pi`$. At pairing strengths $`0,1/3,2/3,1`$ it compares all 64 energies relative to the ground state with the subset sums of the single-particle energies. These algebra and spectrum checks use absolute tolerance $`10^{-11}`$.

For complex jumps and coherent coefficients the check compares the full six-site adjoint action with the pair formula on a basis of all eight even observables of each interior pair. For the same deterministic controls on four sizes it tests the generator difference using an upper bound on the induced trace norm from the Hilbert–Schmidt norm. This tests the [converse conventions](../science/scheduled.md#why-adjacent-momenta-require-linear-time) on examples.

The [coherent stage](../science/scheduled.md#turning-off-the-pairing) starts from the exact cooled vacuum in this calculation. One integration uses the full six-site state in physical time. A second integrates the pair equations in the decreasing pairing coordinate. Their squared overlaps must agree within $`10^{-8}`$. Representative outputs rounded to eight places are

| Sites | Speed parameter | Ideal squared overlap |
| ---: | ---: | ---: |
| 6 | 0.01 | 0.99999539 |
| 10 | 0.01 | 0.99998729 |
| 14 | 0.01 | 0.99998821 |
| 34 | 0.01 | 0.99998673 |
| 6 | 10 | 0.56588608 |

The last row deliberately drives too fast and must fall below $`0.9`$. A separate sign reversal on the neighboring site preserves the initial gap of one but exchanges the two unpaired occupations. The code checks that both occupation operators commute with the entire ramp, so this error cannot be undone. A successful run ends with `PASS: periodic cooling, pair reduction, schedules and fault controls`.

The finite trajectories quantify ideal coherent evolution. The [analytical proof](../science/scheduled.md) accounts for residual cooling error on arbitrary inputs and establishes the time order for the full class of controls.

## Numerical and scientific limits

Only the finite-radius directed-interval calculation uses interval enclosures. The other checks use floating-point or arbitrary-precision numerical arithmetic. It computes the ideal product filter directly, without synthesizing or rounding its Fourier coefficients. The finite-precision construction and its inherited rounding theorem are mathematical statements; this suite does not certify a particular rounded hardware coefficient list.

Autonomous filter times are represented by their logarithms because the rates are too small to use ordinary floating-point elapsed times. Stable logarithms of the product factors avoid overflow and underflow. The asymptotic theorem, arbitrary-root inequalities, arbitrary family count and literature comparison rest on the written scientific arguments. These finite checks target consequential conventions and examples; they do not prove those universal claims or certify publication priority.

The autonomous geometric-root construction and its parameter choice are inherited from [Fermi-Sea-Reservoir-Locality](https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/tree/293b8e6914d8ff85ed3605d6c85dc95abfef4b61), especially its `science/reservoir_construction.md` and `science/preparation_costs.md`. The optimization-over-reservoirs temporal converse is the subject of this repository.

# Scope of the preparation-time laws

## The autonomous reservoir

The [paired theorem](paired_reservoirs.md) treats one fermionic mode per site on a ring, with one-site translation invariance, a time-independent quadratic Hamiltonian and translated finite-support linear jumps. Pairing may occur in the Hamiltonian and the jumps. Only the actual jump radius $`R_J`$ is charged, and the budget $`\Gamma`$ bounds the total squared Fourier jump amplitudes per momentum pair. The coherent range and strength may depend on the system size and are unrestricted. The locality convention is fermionic. A spin representation may add Jordan–Wigner strings.

## Why whole-state fidelity matters

For the autonomous law the target is the whole Fermi sea at a fixed squared overlap $`f\in(0,1)`$. Every physical input that commutes with total fermion parity must reach that overlap at the same time. This includes non-Gaussian states and projectors onto odd Fock states. A stationary Gaussian state supplies the aggregate approximation constraint, while an initially odd momentum pair supplies the time bound. The argument allows occasional inaccurate modes and makes no Liouvillian gap identification.

The [separate gain/loss result](time_converse.md) uses a per-mode occupation-rate cap and a number-conserving Hamiltonian. It gives an explicit finite-size time certificate and the exact all-input curve. Its hypotheses and constants remain useful in that narrower setting.

## Larger range, precision and implementation

For radius budgets between a sufficiently large logarithm-squared radius and half the ring size, the [matched time law](radius_time_tradeoff.md) gives the order of the logarithm of one plus normalized time. For fixed polynomial exponent and target overlap, the minimum radius is $`N\exp[-\Theta((\log N)^{1/3})]`$. The multiplicative constant in the exponent and the optimal time at an individual finite ring size remain undetermined.

The coefficients may be arbitrary finite complex numbers. The [explicit compact reservoir](construction.md) has a sufficient finite-precision specification. The bounds charge rate, radius and elapsed Lindblad time. They do not establish a microscopic bath implementation, a calibration lower bound or an end-to-end hardware runtime.

## Coherent controls and other architectures

The [scheduled theorem](scheduled.md) fixes the squared overlap to $`0.9`$. Its coefficients can change with time according to a predetermined program. Both the Hamiltonian bond and site coefficients and the summed squared jump coefficients have per-cell budgets, and each term has radius at most one. These assumptions ensure a common bound on how rapidly neighboring momentum generators can differ, even during fast temporal switching. The unrestricted coherent strength of the autonomous theorem would invalidate that step.

The time includes erasing the old state. The guarantee applies at the endpoint and requires no stationary attraction there. The time constant, accuracy dependence, finite-precision implementation and optimum with longer scheduled interactions are open here.

Extra persistent modes, enlarged unit cells, measurements, feedback, nonlinear jumps and non-Markovian dynamics fall outside both models. Energy density and selected local observables are different scores. The [related-work comparison](../references/RELATED_WORK.md) distinguishes finite-support, whole-state approximate preparation from exact-target locality theorems and rapid mixing in other models.

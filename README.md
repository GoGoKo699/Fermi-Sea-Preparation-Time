# Fermi-Sea Preparation Time

**How fast can local controls prepare a critical Fermi sea?** A fixed translation-invariant reservoir needs a jump radius growing faster than every fixed sublinear power of the ring size to prepare the sea in polynomial time. With scheduled controls, nearest-neighbor bonds suffice and the optimal time is linear in the ring size.

Both results concern the entire state on a periodic ring of $`N=4M+2`$ sites, one spinless fermion mode per site, with no auxiliary modes. The target fills exactly the momenta with positive cosine. One device and one elapsed time must work for every physical initial density matrix, including non-Gaussian states.

| Controls | Strength budget | Result for squared whole-state overlap |
| --- | --- | --- |
| [Scheduled nearest neighbors](science/scheduled.md) | Bounded quadratic couplings and summed squared linear jump amplitudes per cell at every time | Optimal time $`\Theta(N)`$ at overlap $`0.9`$ |
| [Autonomous reservoir](science/paired_reservoirs.md) | Bounded jump rate per momentum pair, unrestricted coherent strength and range | [Matched time law](science/radius_time_tradeoff.md) at fixed $`f\in(0,1)`$ throughout the stated radius interval |

## Why a schedule helps

Nearest-neighbor dissipation first prepares a gapped paired state. Its two unpaired momenta, zero and $`\pi`$, already have the required occupations. Turning off the jumps and slowly reducing the pairing then resolves the Fermi surface. A single speed profile controls the **sum** of excitation probabilities, so the whole ring succeeds at the chosen time.

For any permitted schedule, the generators at adjacent momenta differ by order $`1/N`$ at most. Starting from vacuum, the occupations on opposite sides of the Fermi surface must end at least $`0.8`$ apart. The [linear lower bound](science/scheduled.md#why-adjacent-momenta-require-linear-time) follows even if pairing and dissipation act simultaneously.

## The autonomous time law

The generator is fixed and invariant under translation by one site. Its linear fermionic jumps have radius $`R_J`$, and the total squared jump amplitude in each momentum pair is bounded by $`\Gamma`$. The quadratic Hamiltonian can include pairing, with arbitrary strength and range.

At fixed squared whole-state overlap $`f\in(0,1)`$ from **every physical initial state**, the optimal time at jump radius at most $`R`$ obeys

```math
\begin{aligned}
\log(1+\Gamma t_{\min})
&=\Theta_f\bigl(\log\log N+L_R^3\bigr),\\
L_R&=\log\!\left(\frac{2N}{R+1}\right).
\end{aligned}
```

This holds on rings $`N=4M+2`$ from a sufficiently large logarithm-squared radius up to $`N/2`$. For any fixed $`p>0`$, the smallest radius permitting $`\Gamma t\le N^p`$ is $`N\exp[-\Theta_{f,p}((\log N)^{1/3})]`$. The construction uses no coherent Hamiltonian. It smooths the momentum occupation step with a finite Fourier polynomial and uses geometric roots to make its remaining errors near the Fermi points small enough for the entire register.

The [stationary companion](https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/main/science/jump_radius.md) proves that the minimum **jump** radius for stationary accuracy is $`\Theta_f((\log N)^2)`$, even with an unrestricted translation-invariant quadratic Hamiltonian. It supplies the discrete root-deletion method and the compact construction. The [paired converse](science/paired_reservoirs.md) and [finite-radius construction](science/radius_time_tradeoff.md) give the operational time law.

## Why compact jumps cost time

Whole-state fidelity limits the total error across momentum pairs. At stationarity that constraint forces the jump coefficients to distinguish filled from empty pairs across many scales near a Fermi point. If preparation were fast, the jump rates would have to stay large enough to change the parity of each initially odd pair. On a shrinking momentum window, a short Taylor polynomial would then preserve the rate ratios. The required step in those ratios needs more polynomial roots than the short Taylor expansion can supply.

## Read the science

Start with the [scientific overview](science/README.md), or follow a specific question.

| Question | Authoritative account |
| --- | --- |
| How do local controls attain linear time and why is that optimal? | [Schedule, whole-state error bound and converse](science/scheduled.md) |
| How does the result handle pairing and unrestricted coherent evolution? | [Paired-reservoir theorem](science/paired_reservoirs.md) |
| What happens with separate gain and loss and a number-conserving Hamiltonian? | [Model and exact dynamics](science/model.md), [weighted root estimate](science/root_budget.md), and [explicit finite-size converse](science/time_converse.md) |
| Which reservoir attains the compact-radius time order? | [Matching construction](science/construction.md) |
| How does the reservoir attain polynomial time at a smaller radius than full-ring support? | [Optimal radius–time law](science/radius_time_tradeoff.md) |
| What changes physically, and which assumptions matter? | [Interpretation](science/interpretation.md) and [limitations](science/limitations.md) |
| Which results and techniques are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [LLM reading guide](llms.txt) maps questions to the same sources. The separate gain/loss proof retains explicit finite-size constants. The paired theorem is asymptotic at fixed overlap.

## Learn the result

The educational anchor is **Breuer and Petruccione, *The Theory of Open Quantum Systems* (2002)**. The [source bridge](learning/anchor_bridge.md) connects Markovian generators and relaxation to fermionic covariance, pair parity, and the rate–radius–time proof. It also explains how changing the generator separates cooling from coherent preparation.

Start with the [worked two-mode example](learning/README.md#worked-example-two-occupations-one-slow-mode), then follow the [30 milestones](learning/milestones.md) through exact gain/loss dynamics, the paired converse, the matching radius–time construction and the optimal schedule.

## Reproduce the checks

Run both checks from the repository root.

```bash
python3 -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python3 verification/run_all.py
OPENBLAS_NUM_THREADS=1 python3 verification/scheduled.py
```

The [scheduled checks](verification/README.md#scheduled-controls) compare direct six-site evolution with the pair equations and test incorrect bond signs and an excessively fast ramp. The [verification guide](verification/README.md) also covers exact small Fock-space calculations with mixed jumps and strong pairing, separate gain/loss examples and finite root and filter diagnostics. A directed-interval witness checks the entire momentum grid on one finite ring, and Fourier diagnostics test larger rings. The analytical proofs establish the large-size bounds.

## Scope

Both models use Markovian dynamics and translation by one site. The scheduled result assumes open-loop controls and bounds coherent strength as well as dissipation. It guarantees a chosen final time and does not establish stationary attraction to the Fermi sea. The autonomous time law uses a single generator. Nonlinear jumps, enlarged cells and feedback are outside both models.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

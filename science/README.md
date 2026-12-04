# Scientific account

The task is to prepare a critical Fermi sea from every physical initial state, with an autonomous translation-invariant fermionic reservoir. Stationary feasibility and elapsed time have different optimal scalings.

1. [Preparation time with pairing](paired_reservoirs.md) proves the rate–radius–time law for arbitrary linear jumps and arbitrary translation-invariant quadratic Hamiltonians. It reduces stationary block covariances to scalar dissipative selectivity, uses parity to witness time, and applies discrete root deletion to a local Taylor approximation.
2. [The optimal radius–time law](radius_time_tradeoff.md) proves a matching upper bound from logarithm-squared to full-ring radius. The finite Fourier mask concentrates the remaining stationary-error budget near the Fermi points.
3. [Separate gain/loss model and exact occupation dynamics](model.md) give the exact worst-input curve for the narrower number-conserving model with a per-momentum rate cap.
4. [Weighted root budget](root_budget.md) and [finite-size time converse](time_converse.md) retain explicit finite-size estimates for that gain/loss model, using Jensen attenuation of actual rate polynomials.
5. [Matching compact construction](construction.md) uses the inherited positive geometric-root filters. It gives stationary accuracy, a finite-time bound and finite coefficient precision.
6. [Interpretation](interpretation.md) and [limitations](limitations.md) place the results in context and specify their physical scope.

The [stationary companion](https://github.com/GoGoKo699/Fermi-Sea-Reservoir-Locality/blob/main/science/jump_radius.md) establishes the jump-only radius threshold. See the [related-work comparison](../references/RELATED_WORK.md) for attribution and the [verification guide](../verification/README.md) for the numerical diagnostics.

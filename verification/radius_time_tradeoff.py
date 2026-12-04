#!/usr/bin/env python3
"""Check the finite-radius Fejér-compounded gain/loss reservoir.

The interval check encloses every momentum on one finite ring. The FFT
diagnostics check larger examples. The asymptotic result is analytical.
"""

import json
from math import log, pi

import mpmath as mp
import numpy as np


CASES = ((1026, 10, 4), (4098, 23, 5), (16386, 47, 5),
         (65538, 127, 5), (262146, 251, 6))


def require(condition, message):
    if not bool(condition):
        raise AssertionError(message)


def target_sign(n):
    """Exact distinction on k=2 pi j/N because N=4M+2."""
    j = np.arange(n)
    return np.where((4 * j < n) | (4 * j > 3 * n), 1, -1)


def fourier_coefficients(n, degree_parameter):
    modes = np.arange(1, degree_parameter, 2)
    positive = (2 / pi) * (1 - modes / degree_parameter)
    positive *= (-1.0) ** ((modes - 1) // 2) / modes
    coefficients = np.zeros(n)
    coefficients[modes] = positive
    coefficients[-modes] = positive
    return coefficients


def fft_check(n, degree_parameter, root_parameter):
    d, s = degree_parameter, root_parameter
    radius = (d - 1) * (s * s + 1)
    require(n % 4 == 2 and radius < n // 2, "strict support on a Fermi ring")
    k = 2 * pi * np.arange(n) / n
    delta = np.arcsin(np.abs(np.cos(k)))
    coefficients = fourier_coefficients(n, d)
    x = (n * np.fft.ifft(coefficients)).real
    u = target_sign(n) * x
    require(np.all(u >= np.minimum(1.0, d * delta) / 40), "sign and lower envelope")
    require(np.max(u) < 1.0, "Fejér range")
    require(np.all(1 - u <= 2 * pi / (d * delta)), "Fejér tail envelope")

    with np.errstate(divide="ignore"):
        good_log = np.log((1 + u) / 2)
        bad_log = np.log((1 - u) / 2)
        for j in range(s * s):
            root = np.exp(-j / s)
            normalization = np.log1p(root)
            good_log += np.log(u + root) - normalization
            bad_log += np.log(np.abs(root - u)) - normalization

    log_normalized_rate = np.logaddexp(2 * good_log, 2 * bad_log) - log(4)
    require(np.max(log_normalized_rate) <= -log(2), "paired normalization")
    require(np.min(log_normalized_rate) >= -log(16) - s**3 - s - 2, "rate floor")
    stationary_error = np.exp(2 * bad_log - log(4) - log_normalized_rate)
    total_stationary_error = float(np.sum(stationary_error))
    log_normalized_time = log(log(25 * n)) - float(np.min(log_normalized_rate))
    require(total_stationary_error < 0.04, "aggregate stationary error")

    # Use direct polynomial evaluation for the support check, independent
    # of the log-product evaluation of the valid and erroneous branches.
    h_plus = (1 + x) / 2
    for j in range(s * s):
        root = np.exp(-j / s)
        h_plus *= (x + root) / (1 + root)
    physical_coefficients = np.fft.fft(h_plus) / n
    outside_support = physical_coefficients[radius + 1:n - radius]
    support_leak = float(np.max(np.abs(outside_support)))
    require(support_leak < 2e-14, "no Fourier support beyond the strict radius")

    return {
        "ring_size": n,
        "fejer_parameter": d,
        "root_parameter": s,
        "jump_radius_bound": radius,
        "stationary_wrong_sum": total_stationary_error,
        "log_normalized_time_upper": log_normalized_time,
        "max_off_support_fft_coefficient": support_leak,
    }


def interval_check(n, degree_parameter, root_parameter):
    """Enclose the rates throughout one ring via the explicit cosine sum."""
    d, s = degree_parameter, root_parameter
    iv = mp.iv
    old_dps = iv.dps
    iv.dps = 40
    try:
        roots = [iv.exp(-iv.mpf(j) / s) for j in range(s * s)]
        harmonic_terms = [
            (m, 4 * (1 - iv.mpf(m) / d) * (-1)**((m - 1) // 2) / (iv.pi * m))
            for m in range(1, d, 2)
        ]
        sum_error = iv.mpf(0)
        min_rate_lower = iv.mpf(1)
        for j in range(n):
            sign = 1 if 4 * j < n or 4 * j > 3 * n else -1
            k = 2 * iv.pi * j / n
            u = sign * sum(weight * iv.cos(m * k) for m, weight in harmonic_terms)
            require(u > 0 and u < 1, "interval-certified sign and range")
            good, bad = (1 + u) / 2, (1 - u) / 2
            for root in roots:
                good *= (u + root) / (1 + root)
                bad *= (root - u) / (1 + root)
            rate = (good**2 + bad**2) / 4
            require(rate > 0 and rate < iv.mpf(1) / 2, "interval-certified cap and positivity")
            min_rate_lower = min(min_rate_lower, rate.a)
            sum_error += bad**2 / (4 * rate)

        time_upper = (iv.log(25 * n) / min_rate_lower).b
        error_bound = sum_error + n * iv.exp(-min_rate_lower * time_upper)
        require(error_bound < iv.mpf(1) / 10, "interval-certified all-input overlap above 0.9")
        return {
            "ring_size": n,
            "directed_interval_decimal_precision": iv.dps,
            "stationary_wrong_sum_enclosure": str(sum_error),
            "normalized_minimum_rate_lower": str(min_rate_lower),
            "log_normalized_time_upper": str(iv.log(time_upper).b),
            "whole_state_infidelity_upper_bound_enclosure": str(error_bound),
        }
    finally:
        iv.dps = old_dps


def run():
    return {
        "interval_witness": interval_check(*CASES[0]),
        "fft_witnesses": [fft_check(*case) for case in CASES],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

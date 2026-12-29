"""Numerical checks for science/scheduled.md. Run from the repository root."""

import numpy as np
from scipy.integrate import quad, solve_ivp

SPEED = 0.01


def dagger(a):
    return a.conj().T


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def close(a, b, tol=1e-11):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def sites(n):
    """Fock basis indexed by bit strings with site 0 the low bit."""
    c = np.zeros((n, 1 << n, 1 << n), dtype=complex)
    for j in range(n):
        mask = 1 << j
        for bits in range(1 << n):
            if bits & mask:
                sign = (-1) ** ((bits & (mask - 1)).bit_count())
                c[j, bits ^ mask, bits] = sign
    return c


def bonds(c, sign=1):
    return [(a + dagger(a) + sign * (dagger(b) - b)) / 2
            for a, b in zip(c, np.roll(c, -1, axis=0))]


def adjoint(observable, hamiltonian, jumps):
    result = 1j * (hamiltonian @ observable - observable @ hamiltonian)
    for jump in jumps:
        rate = dagger(jump) @ jump
        result += dagger(jump) @ observable @ jump - (
            rate @ observable + observable @ rate) / 2
    return result


def h_and_q(c):
    n = len(c)
    identity = np.eye(1 << n)
    b = bonds(c)
    for j, a in enumerate(b):
        for l, d in enumerate(b):
            close(a @ d + d @ a, 0)
            close(a @ dagger(d) + dagger(d) @ a, identity * (j == l))

    q = sum(dagger(a) @ a for a in b)
    close(adjoint(q, 0 * q, b), -q)

    hopping = sum(dagger(a) @ b for a, b in zip(c, np.roll(c, -1, axis=0)))
    pairing = sum(dagger(a) @ dagger(b) for a, b in zip(c, np.roll(c, -1, axis=0)))
    h0 = n / 2 * identity - (hopping + dagger(hopping)) / 2
    h1 = (pairing + dagger(pairing)) / 2
    close(h0 + h1, q)
    return h0, h1, q


def ground_and_gap(h):
    energies, vectors = np.linalg.eigh(h)
    return vectors[:, 0], energies[1] - energies[0]


def occupations(vector, modes):
    return np.array([np.linalg.norm(c @ vector) ** 2 for c in modes])


def test_spectrum(c, h0, h1, q):
    n = len(c)
    k = 2 * np.pi * np.arange(n) / n
    modes = np.fft.fft(c, axis=0, norm="ortho")
    omega, gap = ground_and_gap(q)
    close(gap, 1)
    close(occupations(omega, modes), (1 + np.cos(k)) / 2)
    sea, _ = ground_and_gap(h0)
    close(occupations(sea, modes), (np.cos(k) > 0).astype(float))

    # This fault preserves the cooling gap and swaps the two unpaired momenta.
    wrong = sum(dagger(a) @ a for a in bonds(c, -1))
    bad_omega, bad_gap = ground_and_gap(wrong)
    close(bad_gap, 1)
    close(occupations(bad_omega, modes)[[0, n // 2]], [0, 1])
    for index in [0, n // 2]:
        occupation = dagger(modes[index]) @ modes[index]
        for h in [h0, h1]:
            close(h @ occupation, occupation @ h)

    for lam in [0, 1/3, 2/3, 1]:
        energies = np.linalg.eigvalsh(h0 + lam * h1)
        sums = np.array([0.])
        for energy in np.hypot(np.cos(k), lam * np.sin(k)):
            sums = np.r_[sums, sums + energy]
        close(energies - energies[0], np.sort(sums))
    return omega, sea


def two_mode_generator(a, b, k, h, hopping, pairing, families):
    def epsilon(momentum):
        return h + 2 * np.real(hopping * np.exp(1j * momentum))

    off = 2j * pairing * np.sin(k) * (dagger(a) @ dagger(b))
    ham = epsilon(k) * (dagger(a) @ a) + epsilon(-k) * (dagger(b) @ b)
    jumps = []
    for u, w in families:
        for p, first, second in [(k, a, b), (-k, b, a)]:
            phases = np.exp(1j * p * np.arange(-1, 2))
            jumps.append((u @ phases) * first + (w @ phases) * dagger(second))
    return ham + off + dagger(off), jumps


def test_reduction(c):
    """Compare all even adjoint equations at once, retaining fermionic signs."""
    n = len(c)
    modes = np.fft.fft(c, axis=0, norm="ortho")
    rng = np.random.default_rng(894)
    families = rng.normal(size=(3, 2, 3)) + 1j * rng.normal(size=(3, 2, 3))
    families /= np.linalg.norm(families)
    h, hopping, pairing = 0.12, 0.23 + 0.09j, -0.07 + 0.22j
    controls = h, hopping, pairing, families
    full_h = np.zeros_like(c[0])
    full_jumps = []
    for j, a in enumerate(c):
        b = c[(j + 1) % n]
        bond = hopping * (dagger(a) @ b) + pairing * (dagger(a) @ dagger(b))
        full_h += h * (dagger(a) @ a) + bond + dagger(bond)
        for u, w in families:
            window = c[(j + np.arange(-1, 2)) % n]
            full_jumps.append(sum(x * d + y * dagger(d)
                                  for x, y, d in zip(u, w, window)))

    for m in range(1, n // 2):
        a, b = modes[m], modes[-m]
        pair = two_mode_generator(a, b, 2 * np.pi * m / n, *controls)
        na, nb = dagger(a) @ a, dagger(b) @ b
        for obs in [np.eye(1 << n), na, nb, na @ nb, dagger(a) @ b,
                    dagger(b) @ a, a @ b, dagger(b) @ dagger(a)]:
            close(adjoint(obs, full_h, full_jumps), adjoint(obs, *pair))

    # Bound the induced trace norm by 2 times the Hilbert-Schmidt induced
    # norm on four-dimensional matrices. The adjoint has the same 2-norm.
    a, b = sites(2)

    def superoperator(momentum):
        params = two_mode_generator(a, b, momentum, *controls)
        basis = np.eye(16).reshape(16, 4, 4)
        return np.array([adjoint(obs, *params).ravel() for obs in basis])

    for size in [6, 10, 34, 1026]:
        d = np.pi / size
        diff = superoperator(np.pi / 2 + d) - superoperator(np.pi / 2 - d)
        check(0 < 2 * np.linalg.norm(diff, 2) <= (12 + 8 * np.sqrt(6)) * 2 * d,
              "neighboring generator contrast")


def evolve(rhs, interval, initial):
    result = solve_ivp(rhs, interval, initial, method="DOP853",
                       rtol=1e-11, atol=1e-13, t_eval=[interval[1]])
    check(result.success, result.message)
    return result.y[:, -1]


def site_ramp(n, speed, h0, h1, omega, sea):
    """Direct site-basis evolution, with physical time as integration variable."""
    delta = np.sin(np.pi / n)

    def rate(lam):
        return speed * delta ** 0.75 * (lam ** 2 + delta ** 2) ** 0.625

    duration = quad(lambda lam: 1 / rate(lam), 0, 1)[0]
    h = h0 - n / 2 * np.eye(len(h0))

    def rhs(_, y):
        lam = y[0].real
        psi = y[1:]
        return np.r_[-rate(lam), -1j * (h @ psi + lam * (h1 @ psi))]

    final = evolve(rhs, (0, duration), np.r_[1., omega])
    close(final[0], 0, 1e-9)
    close(np.linalg.norm(final[1:]), 1, 1e-8)
    return abs(np.vdot(sea, final[1:])) ** 2


def pair_ramp(n, speed):
    """Solve the pair equations directly in the decreasing pairing coordinate."""
    delta = np.sin(np.pi / n)
    k = 2 * np.pi * np.arange(1, n // 2) / n
    z, x = np.cos(k), np.sin(k)
    initial = np.array([-np.sin(k / 2), np.cos(k / 2)], dtype=complex)

    def rhs(lam, y):
        p, q = y.reshape(2, -1)
        hpsi = np.array([z * p + lam * x * q, lam * x * p - z * q])
        return 1j * hpsi.ravel() / (speed * delta**2 * (1 + (lam/delta)**2)**0.625)

    final = evolve(rhs, (1, 0), initial.ravel()).reshape(2, -1)
    close(np.linalg.norm(final, axis=0), 1, 1e-8)
    failure = abs(np.where(z > 0, final[0], final[1]))**2
    weights = (delta / abs(z))**1.5
    check(weights.sum() <= 12, "moment sum")
    check(np.all(failure <= 16 * speed**2 * weights + 1e-10), "pair leakage")
    return np.prod(1 - failure)


def main():
    c = sites(6)
    h0, h1, q = h_and_q(c)
    omega, sea = test_spectrum(c, h0, h1, q)
    test_reduction(c)
    for n in [6, 10, 14, 34]:
        result = pair_ramp(n, SPEED)
        check(result >= 1 - 192 * SPEED**2, "ideal ramp fidelity")
        if n == 6:
            close(site_ramp(n, SPEED, h0, h1, omega, sea), result, 1e-8)
        print(f"N={n:2d}  v={SPEED}  ideal squared overlap {result:.8f}")
    sudden = site_ramp(6, 10., h0, h1, omega, sea)
    close(sudden, pair_ramp(6, 10.), 1e-8)
    check(sudden < 0.9, "deliberately fast ramp should fail")
    print(f"N= 6  v=10    fast control          {sudden:.8f}")
    print("PASS: periodic cooling, pair reduction, schedules and fault controls")


if __name__ == "__main__":
    main()

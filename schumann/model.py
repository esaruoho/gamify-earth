"""The magnetic field of one lightning flash at a given distance, in an Earth-ionosphere space with the same ceiling everywhere (losses: Ishaq and Jones 1977)."""
import numpy as np
from numpy.polynomial import legendre as L
N = 80; n = np.arange(1, N + 1)
def nu(f):
    cv = 1.64 - .1759 * np.log(f) + .0179 * np.log(f)**2; al = .063 * f**.64
    k = 2 * np.pi * f * 6.371e6 / 2.998e8 * (cv - 1j * 5.49 * al / f); return -.5 + np.sqrt(.25 + k**2)
def H(f, deg):
    """complex spectrum at the frequencies f (Hz), deg = distance in degrees of arc; a short flash of steady strength at all frequencies"""
    x = np.cos(np.radians(deg)); e = np.eye(N + 1); d = np.array([-np.sqrt(1 - x * x) * L.legval(x, L.legder(e[i])) for i in n])
    d = d * (1 - (n / (N + 1.))**2)**2                                        # smooth end of the sum
    v = nu(np.asarray(f, float)); return (d[None] * (2 * n + 1) / (n * (n + 1) - (v * (v + 1))[:, None])).sum(1)

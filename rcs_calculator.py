import numpy as np
from scipy.constants import c
from scipy.special import spherical_jn, spherical_yn


class RCSCalculator:

    def __init__(self, diameter, n_terms=40):
        self.radius = diameter / 2
        self.n_terms = n_terms

    def calculate(self, frequencies):
        wavelengths = c / np.asarray(frequencies, dtype=float)
        n = np.arange(1, self.n_terms + 1)
        rcs = np.empty_like(wavelengths)
        for index, wavelength in enumerate(wavelengths):
            x = 2 * np.pi * self.radius / wavelength
            j = spherical_jn(n, x)
            j_prev = spherical_jn(n - 1, x)
            h = j + 1j * spherical_yn(n, x)
            h_prev = j_prev + 1j * spherical_yn(n - 1, x)
            a = j / h
            b = (x * j_prev - n * j) / (x * h_prev - n * h)
            total = np.sum((-1.0)**n * (n + 0.5) * (b - a))
            rcs[index] = wavelength**2 / np.pi * abs(total)**2
        return wavelengths, rcs

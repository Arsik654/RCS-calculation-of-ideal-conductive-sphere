from scipy.special.cython_special import spherical_jn, spherical_yn
from math import pi

class ConductiveSphereBuilder:
    def __init__(self, diameter):
        self.diameter = diameter
        self.radius = diameter / 2

    @staticmethod
    def _spherical_hn(order, arg):
        return spherical_jn(order, arg) + 1j * spherical_yn(order, arg)

    def calculate_rcs(self, freq):
        k = (2 * pi * freq) / 3e8
        x = k * self.radius
        nmax = round(x + 4 * (x ** (1/3)) + 2)

        an = [
            (spherical_jn(n, x) / self._spherical_hn(n, x))
            for n in range(1, nmax + 1)
        ]

        bn = [
            ((x * spherical_jn(n-1, x) - n * spherical_jn(n, x)) / (x * self._spherical_hn(n-1, x) - n * self._spherical_hn(n, x)))
            for n in range(1, nmax + 1)
        ]

        wave_length = 3e8 / freq
        rcs = ((wave_length ** 2) / pi) * ((abs(sum([(((-1) ** n) * (n + 0.5) * (bn[n-1] - an[n-1])) for n in range(1, nmax + 1)]))) ** 2)

        return rcs
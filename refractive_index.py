import numpy as np

def make_n_func(epsilon, delta):
    """
    Returns refractive index function n(r)
    """

    def n_func(r):
        r = np.longdouble(r)
        return np.longdouble(
            1.5 + np.heaviside(r - (1 - epsilon), 1) *
            np.sin(1 / (1 + delta - r))
        )

    return n_func

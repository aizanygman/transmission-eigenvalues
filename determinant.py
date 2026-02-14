import numpy as np
from scipy.special import spherical_jn

def determinant_variable(k, l, n_func):
    """
    Computes determinant for transmission eigenvalue problem.
    """

    k = np.longdouble(k)

    r = np.linspace(0, 1, 500, dtype=np.longdouble)
    n_vals = np.array([n_func(ri) for ri in r])

    jl = spherical_jn(l, k * r)
    djl = spherical_jn(l, k * r, derivative=True)

    integrand = n_vals * jl * djl
    return np.trapz(integrand, r)

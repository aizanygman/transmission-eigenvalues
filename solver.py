import numpy as np

def secant(f, x0, x1, tol=1e-12, maxiter=100):
    """
    Secant method root finder
    """
    for _ in range(maxiter):
        f0 = f(x0)
        f1 = f(x1)

        if abs(f1 - f0) < 1e-15:
            break

        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)

        if abs(x2 - x1) < tol:
            return x2, True

        x0, x1 = x1, x2

    return x1, False

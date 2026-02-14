import numpy as np
import matplotlib.pyplot as plt

from refractive_index import make_n_func
from determinant import determinant_variable
from solver import secant


def run_experiment():

    epsilons = [0.06, 0.04, 0.02, 0.01, 0.005, 0.001, 0.0]
    deltas = [0.1, 0.01, 0.006, 0.004, 0.001, 0.0001]

    k_range = (13.6, 13.8)
    ks = np.linspace(k_range[0], k_range[1], 300)

    fig, axs = plt.subplots(1, 2, figsize=(14, 6))

    # n(r) plot
    plt.figure(figsize=(9, 6))
    r_vals = np.linspace(0, 1, 800)

    for delta in deltas:
        for eps in epsilons:

            n_func = make_n_func(eps, delta)

            n_vals = [n_func(r) for r in r_vals]
            plt.plot(r_vals, n_vals,
                     label=f"ε={eps}, δ={delta}")

            det_func = lambda k: determinant_variable(k, l=1, n_func=n_func)
            fs = [det_func(k) for k in ks]
            axs[0].plot(ks, fs)

            try:
                root, _ = secant(det_func, 13.7, 13.75)
                axs[1].plot(eps, root, 'o')
            except:
                pass

    plt.title("Refractive Index n(r)")
    plt.xlabel("r")
    plt.ylabel("n(r)")
    plt.legend(fontsize=6)
    plt.grid(True)
    plt.show()

    axs[0].set_title("Determinant vs k")
    axs[0].axhline(0, linestyle="--")

    axs[1].set_title("Transmission Eigenvalues vs ε")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run_experiment()

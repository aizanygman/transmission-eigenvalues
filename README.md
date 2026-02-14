# Transmission Eigenvalue Analysis

Numerical investigation of transmission eigenvalues in spherically symmetric inhomogeneous media.

This project studies how small perturbations in the refractive index profile affect transmission eigenvalues by computing determinant functions and applying adaptive root-finding methods.

## Features

- High-precision numerical computations (NumPy long double)
- Adaptive secant method for root finding
- Variable refractive index profiles n(r)
- Determinant computation for spherical wave equations
- Parameter sweep over ε and δ
- Visualization of:
  - n(r) vs r
  - Determinant vs k
  - Transmission eigenvalue vs ε

## Dependencies

See `requirements.txt`

## How to Run

```bash
python main.py

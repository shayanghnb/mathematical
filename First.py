import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
import sympy as sp

x_pts = np.array([1, 2, 3, 4, 5, 6])
y_pts = np.array([1, 3, 5, 8, 5, 2])

x = sp.Symbol('x')
lagrange_poly = 0

for i in range(len(x_pts)):
    term = y_pts[i]
    for j in range(len(x_pts)):
        if i != j:
            term *= (x - x_pts[j]) / (x_pts[i] - x_pts[j])
    lagrange_poly += term

lagrange_poly_simplified = sp.simplify(lagrange_poly)
print(lagrange_poly_simplified)

cs = CubicSpline(x_pts, y_pts, bc_type='natural')

for i in range(len(x_pts) - 1):
    coeffs = cs.c[:, i]
    expr = coeffs[0]*(x - x_pts[i])**3 + coeffs[1]*(x - x_pts[i])**2 + coeffs[2]*(x - x_pts[i]) + coeffs[3]
    print(sp.simplify(expr))

x_val = np.linspace(1, 6, 500)
f_lagrange = sp.lambdify(x, lagrange_poly_simplified, 'numpy')

plt.figure(figsize=(10, 6))
plt.scatter(x_pts, y_pts, color='red', s=50, zorder=5)
plt.plot(x_val, f_lagrange(x_val), linestyle='--')
plt.plot(x_val, cs(x_val), linestyle='-')
plt.grid(True)
plt.show()

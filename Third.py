import numpy as np
from scipy.integrate import trapezoid, simpson

def f(x):
    return np.exp(x**2)

a = 0
b = 1
N = 100 
x_vals = np.linspace(a, b, N + 1)
y_vals = f(x_vals)

integral_trapezoidal = trapezoid(y_vals, x_vals)
integral_simpson = simpson(y_vals, x_vals)

print(integral_trapezoidal)
print(integral_simpson)

def gauss_legendre_2point(f, a, b):
    nodes = np.array([-1/np.sqrt(3), 1/np.sqrt(3)])
    weights = np.array([1, 1])
    x_mapped = 0.5 * (b - a) * nodes + 0.5 * (a + b)
    integral = 0.5 * (b - a) * np.sum(weights * f(x_mapped))
    return integral

integral_gauss = gauss_legendre_2point(f, a, b)
print(integral_gauss)

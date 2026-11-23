"""
DAMPED HARMONIC OSCILLATOR SIMULATION
=====================================
This script numerically solves and visualizes the motion of a one-dimensional
damped harmonic oscillator under two different damping regimes over time
(t = 0 to 100).

Physical Model:
- Second-order ODE: d²x/dt² + gamma * (dx/dt) + k * x = 0
- Rewritten as a first-order system:
    dx/dt = v
    dv/dt = -gamma * v - k * x

Parameters & Initial Conditions:
- Spring constant (k): 1.0
- Damping coefficients (gamma): 0.01 (lightly damped) and 0.2 (more strongly damped)
- Initial state: x(0) = 0 (equilibrium position), v(0) = 1 (initial velocity)

Methodology:
- Uses SciPy's solve_ivp to integrate the coupled ODE system across 500
  evenly spaced time points for each damping coefficient.

Output:
- Displays a Matplotlib plot comparing displacement x(t) over time for both
  gamma values, illustrating how higher damping accelerates amplitude decay.
"""


import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Define the damped harmonic oscillator differential equation
def damped_oscillator(t, y, gamma, k):
    x, v = y
    dxdt = v
    dvdt = -gamma * v - k * x
    return [dxdt, dvdt]

# Time range for the solution
t = np.linspace(0, 100, 500)

# Initial conditions: x(0) = 0, v(0) = 1
y0 = [0, 1]

# Solve the differential equation for two values of gamme
gamma_values = [0.01, 0.2]
k = 1  # Spring constant

for gamma in gamma_values:
    solution = solve_ivp(damped_oscillator, [0, 100], y0, t_eval=t, args=(gamma, k))
    x_sol = solution.y[0]
    
###    plt.plot(t, x_sol, label=f"$\gamma = {gamma}$")
    plt.plot(t, x_sol, label=rf"$\gamma = {gamma}$")

plt.title("Damped Harmonic Oscillator")
plt.xlabel("Time t")
plt.ylabel("Displacement x(t)")
plt.legend()
plt.grid(True)
plt.show()

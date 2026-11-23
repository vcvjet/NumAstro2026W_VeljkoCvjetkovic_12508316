"""
SOLVING A STIFF ORDINARY DIFFERENTIAL EQUATION (ODE)
====================================================
This script compares the numerical stability and accuracy of explicit versus
implicit ODE solvers when integrating a stiff differential equation over a
short time interval (t = 0 to 0.02, y(0) = 0).

Problem Definition:
- Stiff ODE: dy/dt = -1000*y + 3000 - 2000*exp(-t)
- Analytical Solution: y(t) = 3 - 0.998*exp(-1000*t) - 2.002*exp(-t)
- Stiffness Cause: The equation combines a very fast decaying transient term
  (-1000*y) with a slow forcing term (-2000*exp(-t)).

Numerical Methods Compared:
1. Forward Euler (Explicit, Fixed Step dt = 0.001):
   Demonstrates numerical instability when the step size is too large for the
   fast transient dynamics (requires dt <= 0.002 to avoid blow-up).
2. Runge-Kutta-Fehlberg / RK45 (Explicit, Adaptive Step):
   Uses SciPy's solve_ivp to automatically adjust step sizes to maintain
   accuracy, requiring many small steps to remain stable.
3. Backward Euler (Implicit, Fixed Step dt = 0.001):
   Solves an algebraically rearranged implicit update step, remaining
   unconditionally stable even with a relatively large fixed time step.
4. Radau (Implicit, Adaptive Step):
   Uses SciPy's implicit Runge-Kutta solver designed specifically for stiff
   systems, achieving high accuracy efficiently.

Output:
- Generates a Matplotlib comparison plot showing all four numerical
  approximations against the exact analytical solution.
"""


import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# An example of a stiff ODE: dy/dt = -1000y + 3000 - 2000*exp(-t) ; the terms on the hight-hand side change with different speeds
def stiff_ode(t, y):
    return -1000 * y + 3000 - 2000 * np.exp(-t)

# Exact solution for comparison
def exact_solution(t):
    return 3 - 0.998 * np.exp(-1000 * t) - 2.002 * np.exp(-t)

# We integrate within this time interval
t_start, t_end = 0, 0.02 
y0 = 0  # Initial condition

# Time grid for Forward Euler 
# small step size needed for stability, at least dt_fe = 0.00001 
# Try reducing the time step and see how the solution behaves
dt_fe = 0.001  
t_fe = np.arange(t_start, t_end + dt_fe, dt_fe)

# Implementation of the Forward Euler method
y_fe = np.zeros_like(t_fe)
y_fe[0] = y0
for i in range(1, len(t_fe)):
    y_fe[i] = y_fe[i - 1] + dt_fe * stiff_ode(t_fe[i - 1], y_fe[i - 1])

# A solution with Runge-Kutta-Fehlberg (adaptive time step, RK45)
solution_rk45 = solve_ivp(stiff_ode, [t_start, t_end], [y0], method='RK45', atol=1e-3, rtol=1e-3) # atol = absolute tolerance, rtol = relative tolerance

# A solution with Backward Euler Method (implicit solver)
def backward_euler(f, t_range, y0, dt):
    t = np.arange(t_range[0], t_range[1] + dt, dt)
    y = np.zeros_like(t)
    y[0] = y0
    for i in range(1, len(t)):
        # Implicit equation: y[i] = y[i-1] + dt * f(t[i], y[i])
        # Solve for y[i] using a simple fixed-point iteration or analytical rearrangement
        # This version uses a rearranged eq: y[i] = (y[i-1] + dt * (3000 - 2000 * exp(-t[i]))) / (1 + 1000 * dt)
        y[i] = (y[i - 1] + dt * (3000 - 2000 * np.exp(-t[i]))) / (1 + 1000 * dt)
    return t, y


dt_be = 0.001  # Larger step size for Backward Euler; try different ones
t_be, y_be = backward_euler(stiff_ode, [t_start, t_end], y0, dt_be)

# A solution using Radau (adaptive implicit solver)
solution_radau = solve_ivp(stiff_ode, [t_start, t_end], [y0], method='Radau', atol=1e-3, rtol=1e-3)

# Calculation of the exact solution for comparison
t_exact = np.linspace(t_start, t_end, 1000)
y_exact = exact_solution(t_exact)

# Plot results
plt.figure(figsize=(10, 6))
plt.plot(t_exact, y_exact, 'k-', label='Exact Solution', linewidth=2)
plt.plot(t_fe, y_fe, 'b--', label='Forward Euler (Explicit)')
plt.plot(solution_rk45.t, solution_rk45.y[0], 'g-.', label='Runge-Kutta-Fehlberg (RK45)')
plt.plot(t_be, y_be, 'r:', label='Backward Euler (Implicit, Fixed dt)')
plt.plot(solution_radau.t, solution_radau.y[0], 'm-', label='Radau (Adaptive Implicit)')
plt.xlabel('Time (t)',fontsize = 20)
plt.ylabel('y(t)',fontsize = 20)
plt.title('Solving a Stiff ODE with Different Methods')
plt.legend(fontsize = 20)
plt.grid()
plt.show()

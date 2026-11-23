"""
LORENZ ATTRACTOR
================
The Lorenz attractor is a set of chaotic solutions to three differential
equations introduced by meteorologist Edward Lorenz in 1963 to model
atmospheric convection. Plotted in three dimensions, its trajectory forms a
famous "butterfly" or figure-eight shape that never repeats or crosses itself.

Key Characteristics:
- Deterministic chaos: The equations follow fixed, rule-based math without
  randomness, yet long-term outcomes remain unpredictable.
- Sensitivity to initial conditions: Tiny changes in starting values cause
  paths to diverge rapidly—the core idea behind the butterfly effect.
- Strange attractor: Trajectories stay bounded within a specific two-lobed
  region while switching unpredictably between wings. It has a fractal
  dimension slightly above 2 (around 2.06).

The Equations and Standard Parameters:
The Lorenz system is defined by three coupled equations:
- dx/dt = sigma * (y - x)
- dy/dt = x * (rho - z) - y
- dz/dt = x * y - beta * z

Classic chaotic behavior occurs with standard parameters:
- sigma = 10
- rho = 28
- beta = 8 / 3

Reference: https://wikipedia.org

Common Uses and Examples:
- Weather and fluid dynamics: Originally simplified fluid convection models
  showing why long-range weather forecasting faces inherent limits.
- Physics and engineering: Used to study laser instabilities, electric
  circuits, chemical reactions, and dynamo models.
- Computing and education: Frequently coded in Python or plotted on
  oscilloscopes to demonstrate chaotic dynamics.
"""



import numpy as np
from scipy.integrate import odeint, solve_ivp
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
 
def lorenz(t, state, sigma, beta, rho):
    x, y, z = state
     
    dx = sigma * (y - x)
    dy = x * (rho - z) - y
    dz = x * y - beta * z
     
    return [dx, dy, dz]
 
sigma = 10.0
beta = 8.0 / 3.0
rho = 28.0
 
p = (sigma, beta, rho)  # Parameters of the system
 
y0 = [1.0, 1.0, 1.0]  # Initial state of the system

t_span = (0.0, 40.0)
t = np.arange(0.0, 40.0, 0.01)

solve_ivp_rk45 = solve_ivp(lorenz, t_span, y0, args=p,
                            method='RK45')
solve_ivp_lsoda = solve_ivp(lorenz, t_span, y0, args=p,
                           method='LSODA')

solve_ivp_radau = solve_ivp(lorenz, t_span, y0, args=p,
                           method='Radau', atol=1e-6, rtol=1e-6)
 
fig = plt.figure()
ax = fig.add_subplot(1, 2, 1, projection='3d')
ax.plot(solve_ivp_rk45.y[0, :],
        solve_ivp_rk45.y[1, :],
        solve_ivp_rk45.y[2, :])
ax.set_title("RK45")
 
ax = fig.add_subplot(1, 2, 2, projection='3d')
ax.plot(solve_ivp_lsoda.y[0, :],
        solve_ivp_lsoda.y[1, :],
        solve_ivp_lsoda.y[2, :])
ax.set_title("LSODA")

plt.show()

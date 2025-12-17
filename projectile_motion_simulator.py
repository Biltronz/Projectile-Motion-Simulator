import numpy as np
import matplotlib.pyplot as pp
import pandas as pd
from scipy.integrate import solve_ivp
import scipy.constants as const
import matplotlib.animation as animate

#initial variables
V0 = float(input("Enter Initial Lauch Speed: "))
theta0 = float(input("Enter Launch Angle wrt Ground in Radians: "))
m = float(input("Enter Projectile Mass: "))
Cd = float(input("Enter Drag Coefficient: "))
A = float(input("Enter cross-sectional area: "))
rho = float(input("Enter air-density: "))
drag_type = int(input("Enter drag type \n 1. Linear      2. Quadratic"))
end_time = int(input('enter end time to caculate trajectory to in seconds: '))
instances = int(input('instances to analyse for: '))

if drag_type == 1:
    c = float(input("Enter linear drag constant (kg/s): "))
elif drag_type ==2:
    c = 0.5*rho*A*Cd
Vx0 = V0*np.cos(theta0)
Vy0 = V0*np.sin(theta0)

def dudt(t,u):
    x,y,vx,vy = u
    dx_dt = vx
    dy_dt = vy
    v = np.sqrt((vx**2) + (vy**2))
    if drag_type == 1:
        Dx = c*vx
        Dy = c*vy
        dvx_dt = -Dx/m
        dvy_dt = -const.g-(Dy/m)
    elif drag_type ==2 :
        Dx = c*v*vx
        Dy = c*v*vy
        dvx_dt = -Dx/m
        dvy_dt = -const.g-(Dy/m)
    return dx_dt, dy_dt, dvx_dt, dvy_dt
def hit_ground(t,u):
    return u[1]
hit_ground.terminal = True
hit_ground.direction = -1
#solving ODEs
t_span = [0,end_time]
t_eval = np.linspace(0,end_time, instances)
u0 = [0,0,Vx0,Vy0]
sol = solve_ivp(dudt, t_span, u0, t_eval= t_eval, events = hit_ground )

#trajectory graphing
pp.plot(sol.y[0], sol.y[1], label = 'trajectory')
pp.legend()
pp.title("x vs. y position")
pp.show()
#Velocity graphing
pp.plot(sol.t, sol.y[2], label = 'x-velocity')
pp.plot(sol.t, sol.y[3], label = 'y-velocity')
pp.legend()
pp.title('Veolcity vs. Time')
pp.show()
#PE-KE Graphing
KE = 0.5*m*(sol.y[2]**2 + sol.y[3]**2)
PE = m*const.g*sol.y[1]
TE = PE + KE
pp.plot(sol.t,KE, label = 'Kinetic Energy')
pp.plot(sol.t,PE, label = 'Potential Energy')
pp.plot(sol.t, TE, label = 'Total Energy')
pp.legend()
pp.title('KE vs. PE plot')
pp.show()

#data exportation
data = { 'time' : sol.t,
        'x-position' : sol.y[0],
        'y-position' : sol.y[1],
        'x-velocity' : sol.y[2],
        'y-velocity' : sol.y[3]
}

df = pd.DataFrame(data)
df.to_csv('projectile_motion_data.csv', index= False)
#animation
fig,ax = pp.subplots()
line, = ax.plot([],[], 'bo', label = 'projectile')
ax.set_xlim(0,max(sol.y[0]*1.1))
ax.set_ylim(0,max(sol.y[1]*1.1))
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Projection Motion Animation')

def init():
    line.set_data([],[])
    return line,
def update(frame):
    x = sol.y[0][frame]
    y = sol.y[1][frame]
    line.set_data([x], [y])
    return line,

ani = animate.FuncAnimation(fig, update, frames=len(sol.t),
                              init_func=init, blit=True, interval=30)

pp.show()
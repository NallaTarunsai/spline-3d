import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.interpolate import CubicSpline
from matplotlib.animation import FuncAnimation

# ---------------------------
# 1. Define 3D keyframes
# ---------------------------
t = np.array([0, 1, 2, 3, 4, 5])   # time/keyframe indices
x = np.array([0, 1, 2, 1, 0, -1])  # x-coordinates
y = np.array([0, 2, 0, -2, 0, 2])  # y-coordinates
z = np.array([0, 1, 0, 1, 0, 1])   # z-coordinates

# ---------------------------
# 2. Fit cubic splines
# ---------------------------
cs_x = CubicSpline(t, x)
cs_y = CubicSpline(t, y)
cs_z = CubicSpline(t, z)

# Create smooth timeline
t_smooth = np.linspace(t.min(), t.max(), 300)
x_smooth = cs_x(t_smooth)
y_smooth = cs_y(t_smooth)
z_smooth = cs_z(t_smooth)

# ---------------------------
# 3. Setup 3D plot
# ---------------------------
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

# Plot spline path and keyframes
ax.plot(x_smooth, y_smooth, z_smooth, color='blue', linewidth=2, label="Spline Path")
ax.scatter(x, y, z, color='red', s=50, label="Keyframes")

# Point (moving object)
point, = ax.plot([], [], [], 'go', markersize=10, label="Moving Object")

ax.set_title("3D Motion Smoothing with Cubic Splines")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()

# ---------------------------
# 4. Animation function
# ---------------------------
def update(frame):
    point.set_data([x_smooth[frame]], [y_smooth[frame]])
    point.set_3d_properties([z_smooth[frame]])
    return point,

# ---------------------------
# 5. Run animation
# ---------------------------
ani = FuncAnimation(fig, update, frames=len(t_smooth), interval=50, blit=True)
plt.show()

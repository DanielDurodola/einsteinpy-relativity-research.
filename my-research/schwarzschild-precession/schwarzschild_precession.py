import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from einsteinpy.geodesic import Timelike

# Schwarzschild spacetime
# Geometrized units: G = c = M = 1

position = [40.0, np.pi / 2, 0.0]
momentum = [0.0, 0.0, 3.83405]

geodesic = Timelike(
    metric="Schwarzschild",
    metric_params=(0.0,),
    position=position,
    momentum=momentum,
    steps=5500,
    delta=1,
    suppress_warnings=True,
    return_cartesian=True
)

# Extract trajectory
trajectory = np.asarray(geodesic.trajectory[1])

x = trajectory[:, 1]
y = trajectory[:, 2]
z = trajectory[:, 3]

radius = np.sqrt(x**2 + y**2 + z**2)

# Save numerical results
results = pd.DataFrame({
    "x": x,
    "y": y,
    "z": z,
    "radial_distance": radius
})

results.to_csv("schwarzschild_trajectory.csv", index=False)

# Plot orbit
plt.figure(figsize=(9, 9))

plt.plot(x, y, label="Timelike geodesic")

plt.scatter(
    0, 0,
    color="black",
    marker="*",
    s=180,
    label="Black hole centre"
)

plt.xlabel("X coordinate (geometric units)")
plt.ylabel("Y coordinate (geometric units)")

plt.title("Particle Trajectory in Schwarzschild Spacetime")

plt.axis("equal")
plt.grid(alpha=0.3)
plt.legend()

plt.savefig("schwarzschild_orbit.png", dpi=300)
plt.close()

print("Schwarzschild geodesic simulation completed.")
print("Number of trajectory points:", len(x))
print("Minimum radial distance:", radius.min())
print("Maximum radial distance:", radius.max())

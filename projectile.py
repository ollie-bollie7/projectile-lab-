
import math

# Parameters of the throw
v0 = 20.0
angle_deg = 45.0
g = 9.81

# Calculate projectile range
angle = math.radians(angle_deg)
range_m = v0**2 * math.sin(2 * angle) / g

print(f"Range: {range_m:.2f} m")

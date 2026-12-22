import math
def update_angle(old_angle, gyro_rate, acell_angle, dt, alpha):
    """Input:Starting angle, Rotation rate gyro measures, Tilt calculated from gravity; 
    Output: Angle after nudge toward accelerometer""" 
    predicted = old_angle + gyro_rate*dt
    return alpha*predicted+(1-alpha)*acell_angle

new_angle = update_angle(10, 5, 12, 0.01, 0.98)

print(f"Updated Angle: {new_angle}")

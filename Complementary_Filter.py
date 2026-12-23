import math
import random
gyro_only = 0.0
bias = 0.05
def update_angle(old_angle, gyro_rate, acell_angle, dt, alpha):
    """Input:Starting angle, Rotation rate gyro measures, Tilt calculated from gravity; 
    Output: Angle after nudge toward accelerometer""" 
    predicted = old_angle + gyro_rate*dt
    return alpha*predicted+(1-alpha)*acell_angle

alphas = [0.98, 0.995, 0.999]
for alpha in alphas:
    filtered = 0.0
    new_angle = 0.0
    sum_error = 0.0
    dt = 0.01 
    for i in range(6000):
        gyro_rate = 0 + bias + random.gauss(0, 0.1)
        acell_angle = 0 + random.gauss(0, 2)
        filtered = update_angle(filtered, gyro_rate, acell_angle, dt, alpha)
        error = (filtered - 0)**2
        sum_error = sum_error + error
    RMS = (sum_error/6000)**(1/2)
    print(f"alpha = {alpha}")
    print(f"RMS = {RMS}")
    print(f"Filtered = {filtered}")


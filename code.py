import numpy as np
from scipy import stats
import matplotlib.pyplot as plt


# Data
time = np.array([0, 2, 4, 6, 8, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 30, 32, 34, 36, 38])
mass = np.array([161.7, 154.8, 149.5, 144.2, 139.2, 134.2, 129, 
                 125.0, 119.5, 113.8, 107.9, 101.8, 95.5, 89.0, 
                 82.3, 75.4, 68.3, 61.0, 53.5, 49.2, 45.1, 
                 41.2, 37.5, 34.0, 30.7, 27.6, 24.7])

# Stable heating period (14-21 min)
stable_heating_mask = (time >= 14) & (time <= 21)
slope2, intercept2, _, _, _ = stats.linregress(time[stable_heating_mask], mass[stable_heating_mask])

# Convert to kg/s
slope2_kgs = abs(slope2) / 1000 / 60

# power values
V = [3.92, 3.92, 3.67, 4.60, 4.53, 4.43, 4.53, 4.35, 4.35, 4.35, 4.28, 12.50, 12.57, 13.48]
I = [3.35, 3.33, 3.23, 3.19, 3.13, 3.10, 3.04, 2.98, 2.98, 2.95, 2.93, 2.89, 2.87, 2.87]

average_V = sum(V) / len(V)
average_I = sum(I) / len(I)

power = average_V * average_I  # in Watts

# Experimental Lv
Lv_experimental = power / slope2_kgs

# Theoretical value
Lv_theoretical = 1.99e5  # J/kg
percent_error = abs(Lv_experimental - Lv_theoretical) / Lv_theoretical * 100



# Define the phases based on your experiment description
# Phase 1: Natural evaporation (0-10 min)
phase1_mask = time <= 10
# Phase 2: Heating period (12-23 min) - adjusted based on data pattern
phase2_mask = (time >= 12) & (time <= 23)
# Phase 3: Cooling period (24-38 min)
phase3_mask = time >= 24

# Perform linear regression for each phase
slope1, intercept1, r_value1, p_value1, std_err1 = stats.linregress(time[phase1_mask], mass[phase1_mask])
slope2, intercept2, r_value2, p_value2, std_err2 = stats.linregress(time[phase2_mask], mass[phase2_mask])
slope3, intercept3, r_value3, p_value3, std_err3 = stats.linregress(time[phase3_mask], mass[phase3_mask])

# Create fitted lines
time_fit1 = np.array([0, 10])
mass_fit1 = slope1 * time_fit1 + intercept1

time_fit2 = np.array([12, 23])
mass_fit2 = slope2 * time_fit2 + intercept2

time_fit3 = np.array([24, 38])
mass_fit3 = slope3 * time_fit3 + intercept3

# Plot original data and fitted lines
plt.figure(figsize=(10, 6))
plt.plot(time, mass, 'bo-', label='Original Data', alpha=0.7)
plt.plot(time_fit1, mass_fit1, 'r-', linewidth=2, label=f'Phase 1 Fit: slope = {slope1:.3f} g/min')
plt.plot(time_fit2, mass_fit2, 'g-', linewidth=2, label=f'Phase 2 Fit: slope = {slope2:.3f} g/min')
plt.plot(time_fit3, mass_fit3, 'purple', linewidth=2, label=f'Phase 3 Fit: slope = {slope3:.3f} g/min')

# Drawing vertical line at center of heating period
heating_center = (12 + 23) / 2
plt.axvline(x=heating_center, color='black', linestyle='--', linewidth=2, 
            label=f'Center of heating period (t = {heating_center} min)')

plt.xlabel('Time (min)')
plt.ylabel('Mass (g)')
plt.title('Liquid Nitrogen Mass Loss with Linear Fits')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print(f"Mass loss rate: {abs(slope2):.3f} g/min")
print(f"Mass loss rate: {slope2_kgs:.6f} kg/s")
print(f"Power = {power} W")
print(f"Experimental Lv = {Lv_experimental:.0f} J/kg")
print(f"Theoretical Lv = {Lv_theoretical:.0f} J/kg")
print(f"Percent Error = {percent_error:.1f}%")

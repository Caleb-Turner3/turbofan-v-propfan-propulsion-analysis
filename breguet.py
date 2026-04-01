import random
import numpy as np
import matplotlib.pyplot as plt

g = 9.81
L_D = 18.0
W1 = 250000
W2 = 175000

def breguet_range(v, sfc_mg, l_d, w1, w2):
    sfc_kg = sfc_mg * 0.000001
    R = (v / (sfc_kg * g)) * l_d * np.log(w1/w2)
    return R
mach_numbers = [0.4, 0.5, 0.6, 0.7, 0.8]

turbofan_data = [
    (127.1, 10.25),
    (155.8, 11.22),
    (183.1, 12.50),
    (211.0, 14.60),
    (236.4, 16.95)
]

propfan_data = [
    (118.0, 7.70),
    (148.0, 9.60),
    (177.0, 12.00),
    (207.0, 15.50),
    (236.0, 20.00)
]

tf_means = []
pf_means = []
tf_stds = []
pf_stds = []

for idx in range(5):
    results_turbofan = []
    results_propfan = []

    for i in range(10000):
        v_tf = random.gauss(turbofan_data[idx][0], turbofan_data[idx][0] * 0.01)
        sfc_tf = random.gauss(turbofan_data[idx][1], turbofan_data[idx][1] * 0.02)
        w1 = random.gauss(W1, 2500)
        w2 = random.gauss(W2, 1750)
        R_tf = breguet_range(v_tf, sfc_tf, L_D, w1, w2)
        results_turbofan.append(R_tf / 1000)

        v_pf = random.gauss(propfan_data[idx][0], propfan_data[idx][0] * 0.01)
        sfc_pf = random.gauss(propfan_data[idx][1], propfan_data[idx][1] * 0.02)
        R_pf = breguet_range(v_pf, sfc_pf, L_D, w1, w2)
        results_propfan.append(R_pf / 1000)

    tf_means.append(np.mean(results_turbofan))
    pf_means.append(np.mean(results_propfan))
    tf_stds.append(np.std(results_turbofan))
    pf_stds.append(np.std(results_propfan))

    print(f"\nMach {mach_numbers[idx]}")
    print(f"  Turbofan Range: {np.mean(results_turbofan):.1f} km  Std: {np.std(results_turbofan):.1f} km")
    print(f"  Propfan  Range: {np.mean(results_propfan):.1f} km  Std: {np.std(results_propfan):.1f} km")

print("\n========== FINAL SUMMARY ==========")
for idx in range(5):
    print(f"\nMach {mach_numbers[idx]}")
    print(f"  Turbofan: {tf_means[idx]:.1f} km  (±{tf_stds[idx]:.1f} km)")
    print(f"  Propfan:  {pf_means[idx]:.1f} km  (±{pf_stds[idx]:.1f} km)")
    if tf_means[idx] > pf_means[idx]:
        print(f"  Winner: Turbofan")
    else:
        print(f"  Winner: Propfan")
print("\n====================================")

plt.plot(mach_numbers, tf_means, 'b-o', label='Turbofan (Trent 1000)')
plt.plot(mach_numbers, pf_means, 'r-o', label='Propfan (SR-7L)')
plt.xlabel('Mach Number')
plt.ylabel('Range (km)')
plt.title('Breguet Range — Turbofan vs Propfan across Mach 0.4–0.8')
plt.legend()
plt.grid(True)
plt.show()
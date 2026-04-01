import random
import numpy as np
import matplotlib.pyplot as plt

LHV = 43200000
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

def overall_efficiency(v_aircraft, sfc_mg): 
    sfc_kg = sfc_mg * 0.000001
    eta = v_aircraft / (sfc_kg * LHV)
    return eta

mach_numbers = [0.4, 0.5, 0.6, 0.7, 0.8]
tf_means = []
pf_means = []

for idx in range(5):
    results_turbofan = []
    results_propfan = []

    for i in range (10000):
        v_tf = random.gauss(turbofan_data[idx][0], turbofan_data[idx][0]* 0.01)
        sfc_tf = random.gauss(turbofan_data[idx][1], turbofan_data[idx][1] * 0.02)
        eta_tf = overall_efficiency(v_tf, sfc_tf)
        results_turbofan.append(eta_tf)

        v_pf = random.gauss(propfan_data[idx][0], propfan_data[idx][0] * 0.01)
        sfc_pf = random.gauss(propfan_data[idx][1], propfan_data[idx][1] * 0.02)
        eta_pf = overall_efficiency(v_pf, sfc_pf)
        results_propfan.append(eta_pf)



    tf_means.append(np.mean(results_turbofan))
    pf_means.append(np.mean(results_propfan))

    print(f"\nMach {mach_numbers[idx]}")
    print(f" Turbofan Mean: {np.mean(results_turbofan):.4f} Std: {np.std(results_turbofan):.4f}") 
    print(f"Propfan Mean: {np.mean(results_propfan):.4f} Std: { np.std(results_propfan):.4f}")
    if np.mean(results_turbofan) > np.mean(results_propfan):
        print(f" Winner: Turbofan")
    else: 
        print(f" Winner: Propfan")

plt.plot(mach_numbers, tf_means, 'b-o', label='Turbofan (Trent 1000))')
plt.plot(mach_numbers, pf_means, 'r-o', label='Propfan (SR-7L)')
plt.xlabel('Mach Number')
plt.ylabel('Overall Efficiency')
plt.title('Monte Carlo Simulaton - Turbofan v. Propfan')
plt.legend()
plt.grid(True)
plt.show()
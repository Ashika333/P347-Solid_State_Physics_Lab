import time
import numpy as np

import matplotlib.pyplot as plt




# 1. Initialize Connection
import eyes17.eyes as eyes
p = eyes.open()
p.select_range('A1', 8.0)
slope = []
err = []


# 2. Experimental Setup: Calibration
for frequency in [300,600,900,1200,1500]:
    
    # Using integers to prevent the set_sine_amp float crash
    w1_built=[0,1,2] #0=80mV , 1=1V , 2 = 3V
    w1_voltages = [0.08,1,3] #peak value
    divider_ratio = 100 / 10100.0 


    v_sig_rms = []
    v_dc_measured = []


    print(f"--- Calibration Started at {frequency}Hz ---")


    # 3. Automated Data Collection Loop
    for i in range(3):
        w1_amp=w1_built[i]
        w1=w1_voltages[i]
        p.set_sine(frequency)
        p.set_sine_amp(w1_amp) 


        v_peak = w1 * divider_ratio 
        v_rms = v_peak/np.sqrt(2)
        v_sig_rms.append(v_rms)


        print(f"\nCurrent W1: {w1}V |  Signal rms value(V_sig): {v_rms*1000:.2f} mV")


        time.sleep(5.0) 
        v_dc = p.get_voltage('A1') 
        v_dc_measured.append(v_dc)
    print(f"V_dc value is:{v_dc_measured}")

    # 4. Least Squares Fitting
    x = np.array(v_sig_rms) * 1e3 
    y = np.array(v_dc_measured) * 1e3
    n = len(x)


    # --- Least Squares Calculation ---
    Sx = np.sum(x)
    Sy = np.sum(y)
    Sxx = np.sum(x**2)
    Sxy = np.sum(x*y)


    delta = n*Sxx - Sx**2
    a1 = (n*Sxy - Sx*Sy) / delta  # Slope
    a0 = (Sxx*Sy - Sx*Sxy) / delta  # Intercept


    # --- Error Analysis ---
    y_fit = a0 + a1*x
    residuals = y - y_fit
    sigma_y = np.sqrt(np.sum(residuals**2) / (n-2))
    sigma_a1 = sigma_y * np.sqrt(n / delta)
    sigma_a0 = sigma_y * np.sqrt(Sxx / delta)


    # --- Plotting ---
    plt.figure(figsize=(8,6))
    plt.scatter(x, y, color='navy', label='Measured Data', s=40)
    plt.plot(x, y_fit, color='crimson', linewidth=2,
        label=f'Least Squares Fit:\n$y = ({a1:.2f} \pm {sigma_a1:.2f})x + ({a0:.2f} \pm {sigma_a0:.2f},frequency={frequency})$')
    plt.xlabel('V_sig (mV)', fontsize=12)
    plt.ylabel(r'V_DC Measured (mV)')
    plt.title(r"Linear fit for calibration", fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()


    slope.append(a1)
    err.append(sigma_a1)


print(f"the amplification factors are:{slope}")
print(f"error in amplification factors{err}")
amp = np.mean(slope)
amp_err = np.sqrt(np.sum(np.array(err)**2)) / len(err)
amp_fact=amp
print(f"Amplification factor (mean slope): {amp:.2f} ± {amp_err:.2f} ")



#############################################################################################
#Finding low resistance 

for frequency in [300,600,900,1200,1500]:
    # Using integers to prevent the set_sine_amp float crash
    w1_built=[0,1,2] #0=80mV , 1=1V , 2 = 3V
    w1_voltages = [0.08,1,3] #peak value
    R_H=100 
    w1_rms=[]
    v_dc_measured = []


    print(f"--- Calibration Started at {frequency}Hz ---")


    # 3. Automated Data Collection Loop
    for i in range(3):
        w1_amp=w1_built[i]
        w1=w1_voltages[i]
        p.set_sine(frequency)
        p.set_sine_amp(w1_amp) 


        v_rms =w1/np.sqrt(2)
        w1_rms.append(v_rms)


        print(f"\nCurrent W1: {w1}V")


        time.sleep(5.0) 
        v_dc = p.get_voltage('A1') 
        v_dc_measured.append(v_dc)

    print(f"V_dc value is:{v_dc_measured}")
    # 4. Least Squares Fitting
    x = np.array(w1_rms) * 1e3 #mv
    y = np.array(v_dc_measured) * 1e3 #mv
    n = len(x)


    # --- Least Squares Calculation ---
    Sx = np.sum(x)
    Sy = np.sum(y)
    Sxx = np.sum(x**2)
    Sxy = np.sum(x*y)


    delta = n*Sxx - Sx**2
    a1 = (n*Sxy - Sx*Sy) / delta  # Slope
    a0 = (Sxx*Sy - Sx*Sxy) / delta  # Intercept


    # --- Error Analysis ---
    y_fit = a0 + a1*x
    residuals = y - y_fit
    sigma_y = np.sqrt(np.sum(residuals**2) / (n-2))
    sigma_a1 = sigma_y * np.sqrt(n / delta)
    sigma_a0 = sigma_y * np.sqrt(Sxx / delta)


    # --- Plotting ---
    plt.figure(figsize=(8,6))
    plt.scatter(x, y, color='navy', label='Measured Data', s=40)
    plt.plot(x, y_fit, color='crimson', linewidth=2,
        label=f'Least Squares Fit:\n$y = ({a1:.2f} \pm {sigma_a1:.2f})x + ({a0:.2f} \pm {sigma_a0:.2f})$,frequency is{frequency}')
    plt.xlabel('V_sig (mV)', fontsize=12)
    plt.ylabel(r'V_DC Measured (mV)')
    plt.title(r"Linear fit for calibration", fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()


    slope.append(a1)
    err.append(sigma_a1)

amp_fact=67.13
avg_slope = np.mean(slope)
amp_err = np.sqrt(np.sum(np.array(err)**2)) / len(err)
r=(R_H*avg_slope)/amp_fact
print(f"low tesistance(jump wire of length 10cm) is :{r:.3f}")
#print(f"resistance if the given low resistor 1.1 ohm in DGMM is :{r:.3f}")

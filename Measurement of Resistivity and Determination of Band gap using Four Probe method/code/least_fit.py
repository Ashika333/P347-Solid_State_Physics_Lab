
# Least Squares Linear Fit with Statistical Error Tables (Taylor's Method)
import numpy as np
import matplotlib.pyplot as plt
from prettytable import PrettyTable
import csv


# --- Least Squares Linear Fit ---
def least_sqr_fit(x, y,n):
    #return slope, intercept, error in slope, error in intercept, y_fit
    # x, y: input data arrays
    # n: number of data points
    # --- Data Table ---
    table_data = PrettyTable(["i", "x", "y", "x²", "xy"])
    for i in range(n):
        table_data.add_row([i+1, round(x[i], 3), round(y[i], 3), round(x[i]**2, 3), round(x[i]*y[i], 3)])
    table_data.add_row(["Σ", round(np.sum(x), 3), round(np.sum(y), 3), round(np.sum(x**2), 3), round(np.sum(x*y), 3)])
    table_data.title = "Input Data"
    print(table_data, "\n")

    # --- Least Squares Calculation ---
    Sx = np.sum(x)
    Sy = np.sum(y)
    Sxx = np.sum(x**2)
    Sxy = np.sum(x*y)

    delta = n*Sxx - Sx**2
    a1 = (n*Sxy - Sx*Sy) / delta  # Slope
    a0 = (Sxx*Sy - Sx*Sxy) / delta  # Intercept

    # --- Error Analysis (Taylor's Book) ---
    y_fit = a0 + a1*x
    residuals = y - y_fit
    sigma_y = np.sqrt(np.sum(residuals**2) / (n - 2))
    sigma_a1 = sigma_y * np.sqrt(n / delta)
    sigma_a0 = sigma_y * np.sqrt(Sxx / delta)

    # --- Results Table ---
    results = PrettyTable(["Parameter", "Value", "Uncertainty"])
    results.title = "Fit Results & Statistical Errors"
    results.add_row(["Slope (a₁)", f"{a1:.5f}", f"±{sigma_a1:.5f}"])
    results.add_row(["Intercept (a₀)", f"{a0:.4f}", f"±{sigma_a0:.4f}"])
    results.add_row(["σ_y (Std. Error)", f"{sigma_y:.4f}", ""])
    results.add_row(["Δ (delta)", f"{delta:.4f}", ""])
    print(results, "\n")

    # --- Fitted Values Table ---
    fit_table = PrettyTable(["x", "y (measured)", "y (fit)"])
    fit_table.title = "Measured vs Fitted Values"
    for xi, yi, yfi in zip(x, y, y_fit):
        fit_table.add_row([round(xi, 3), round(yi, 3), round(yfi, 3)])
    print(fit_table, "\n")

    # --- Save Input Data Table as CSV ---
    with open("InputData.csv", "w", newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(table_data.field_names)
        for row in table_data._rows:
            writer.writerow(row)
    # --- Save Results Table as CSV ---
    with open("FitResults.csv", "w", newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(results.field_names)
        for row in results._rows:
            writer.writerow(row)
    # --- Save Fitted Values Table as CSV ---
    with open("FittedValues.csv", "w", newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(fit_table.field_names)
        for row in fit_table._rows:
            writer.writerow(row)
    
    '''
    # --- Plotting ---

    plt.figure(figsize=(7,5))
    plt.scatter(x, y, color='navy', label='Measured Data', s=40)
    plt.plot(x, y_fit, color='crimson', linewidth=2,
            label=f'Least Squares Fit:\n$y = ({a1:.7f} \pm {sigma_a1:.7f})x + ({a0:.4f} \pm {sigma_a0:.4f})$')
    plt.xlabel(r'm', fontsize=12)
    plt.ylabel(r'X$_{m}$', fontsize=12)
    plt.title("Least Squares Linear Fit", fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()
    '''
    '''
    ###---copy and paste the below code while calling this function---###
    # This prints the slope, intercept, error in slope and intercept, and fitted y values
    # And also plots the data and the fitted line
    
    slope, intercept, sigma_slope, sigma_intercept, y_fit = least_sqr_fit(x, y, n)
    print(f"Slope: {slope} ± {sigma_slope}")
    print(f"Intercept: {intercept} ± {sigma_intercept}")
    print(f"Fitted y values: {y_fit}")

    plt.figure(figsize=(7,5))
    plt.scatter(x, y, color='navy', label='Measured Data', s=40)
    plt.plot(x, y_fit, color='crimson', linewidth=2,
            label=f'Least Squares Fit:\n$y = ({slope:.7f} \pm {sigma_slope:.7f})x + ({intercept:.4f} \pm {sigma_intercept:.4f})$')
    plt.xlabel(r'm', fontsize=12)
    plt.ylabel(r'X$_{m}$', fontsize=12)
    plt.title("Least Squares Linear Fit", fontsize=14)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.show()

    ###------------------------------------------------###
    '''
    return a1, a0, sigma_a1, sigma_a0, y_fit 
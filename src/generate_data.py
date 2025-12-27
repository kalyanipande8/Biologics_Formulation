import numpy as np
import pandas as pd
import os

def generate_simulated_data(n_samples=1200):
    """
    Generates simulated data for protein formulation samples.
    Includes FTIR, UV, and Light Scattering metrics.
    """
    np.random.seed(42)
    
    # Sample IDs
    sample_ids = [f"SMP_{i:04d}" for i in range(n_samples)]
    
    # Formulation variables
    ph_levels = np.random.choice([5.0, 5.5, 6.0, 6.5, 7.0, 7.5], n_samples)
    excipients = np.random.choice(['Sucrose', 'Trehalose', 'Mannitol', 'Arginine', 'None'], n_samples)
    concentrations = np.random.choice([10, 25, 50, 100], n_samples) # mg/mL
    temperatures = np.random.choice([4, 25, 40], n_samples) # Storage temperature in Celsius
    
    # Simulated Response Variables (with some logic to make it realistic)
    
    # FTIR: Amide I band shift (wavenumber cm-1) - indicator of secondary structure change
    # Higher shift often implies unfolding/aggregation. 
    # Base is ~1650. Stress (Temp, pH) causes shifts.
    ftir_shift = np.random.normal(1650, 2, n_samples)
    ftir_shift += (temperatures - 4) * 0.05 # Higher temp -> shift
    ftir_shift += np.abs(ph_levels - 6.0) * 1.5 # Deviation from pH 6 -> shift
    
    # UV Spectroscopy: A280/A320 ratio (purity/aggregation)
    # Lower ratio can indicate aggregation (scattering at 320nm)
    uv_ratio = np.random.normal(50, 5, n_samples)
    uv_ratio -= (temperatures - 4) * 0.5
    uv_ratio -= (concentrations / 100) * 2.0 # Higher conc -> slightly more aggregation risk
    
    # Light Scattering (DLS): Z-average diameter (nm)
    # Monomer might be ~5-10nm. Aggregates are larger.
    z_avg = np.random.normal(8.0, 1.0, n_samples)
    z_avg += (temperatures == 40) * np.random.exponential(5, n_samples) # High temp spikes size
    z_avg += (excipients == 'None') * 2.0 # No excipient -> larger size
    
    # Create DataFrame
    df = pd.DataFrame({
        'Sample_ID': sample_ids,
        'pH': ph_levels,
        'Excipient': excipients,
        'Concentration_mg_mL': concentrations,
        'Temperature_C': temperatures,
        'FTIR_AmideI_cm1': ftir_shift,
        'UV_Ratio_280_320': uv_ratio,
        'DLS_Z_Average_nm': z_avg
    })
    
    # Save to CSV
    output_path = os.path.join('data', 'raw', 'formulation_data.csv')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Generated {n_samples} samples and saved to {output_path}")

if __name__ == "__main__":
    generate_simulated_data()

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def analyze_data():
    # Load data
    data_path = os.path.join('data', 'raw', 'formulation_data.csv')
    if not os.path.exists(data_path):
        print("Data file not found. Please run src/generate_data.py first.")
        return

    df = pd.read_csv(data_path)
    
    # Create results directory
    results_dir = os.path.join('results', 'figures')
    os.makedirs(results_dir, exist_ok=True)
    
    # Analysis 1: Effect of Temperature on Stability (DLS Size)
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Temperature_C', y='DLS_Z_Average_nm', data=df)
    plt.title('Effect of Storage Temperature on Particle Size (DLS)')
    plt.ylabel('Z-Average Diameter (nm)')
    plt.savefig(os.path.join(results_dir, 'temp_vs_dls.png'))
    plt.close()
    
    # Analysis 2: Effect of pH and Excipient on FTIR Shift
    plt.figure(figsize=(12, 6))
    sns.scatterplot(x='pH', y='FTIR_AmideI_cm1', hue='Excipient', data=df, alpha=0.7)
    plt.title('FTIR Amide I Shift vs pH by Excipient')
    plt.ylabel('Amide I Wavenumber (cm-1)')
    plt.savefig(os.path.join(results_dir, 'ph_excipient_ftir.png'))
    plt.close()
    
    # Analysis 3: Correlation Matrix
    plt.figure(figsize=(8, 6))
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Matrix of Formulation Parameters')
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, 'correlation_matrix.png'))
    plt.close()
    
    print("Analysis complete. Figures saved to results/figures/")

if __name__ == "__main__":
    analyze_data()

# Biologics Formulation Stability & Manufacturing Process Development

## Project Overview
This project focuses on the analysis of protein formulation stability and kinetics to optimize biologics manufacturing processes. It involves the processing and analysis of experimental data from over 1,200 protein formulation samples using various spectroscopic and scattering techniques.

## Techniques Used
- **FTIR (Fourier Transform Infrared Spectroscopy)**: Used to analyze secondary structure changes in proteins.
- **UV Spectroscopy**: Used for concentration determination and aggregation detection.
- **Light Scattering (DLS/SLS)**: Used to measure particle size and monitor aggregation.

## Project Structure
- `data/`: Contains raw and processed experimental data.
- `src/`: Source code for data generation, processing, and analysis.
- `notebooks/`: Jupyter notebooks for interactive analysis and visualization.
- `results/`: Generated figures and reports.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the data simulation (if no raw data is present):
   ```bash
   python src/generate_data.py
   ```
3. Run the analysis:
   ```bash
   python src/analyze_stability.py
   ```

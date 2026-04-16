"""
Generate synthetic climate data (temperature, rainfall, CO2, sea level) 
for demonstration since real institutional data isn't available.
"""
import numpy as np
import pandas as pd

def generate_data(output_csv='data/raw/climate_data.csv'):
    np.random.seed(0)
    # Create monthly date range
    dates = pd.date_range(start='2000-01-01', end='2020-12-31', freq='ME')
    years = dates.year
    months = dates.month

    # Simulate seasonal temperature: colder in Jan, warmer in Jul
    angles = 2 * np.pi * (months - 1) / 12.0
    season_temp = 10 * np.sin(angles - np.pi/2)  # sine wave for season
    trend_temp = 0.02 * (years - 2000)           # slight warming trend per year
    temperature = 15 + season_temp + trend_temp + np.random.normal(scale=2, size=len(dates))

    # Simulate rainfall (could peak in different months)
    season_rain = 20 * np.cos(angles - np.pi/2)  # example seasonal pattern
    trend_rain = 0.5 * (years - 2000)            # slight increasing trend
    rainfall = 50 + season_rain + trend_rain + np.random.normal(scale=5, size=len(dates))

    # Simulate CO2 (rising linearly)
    co2 = 370 + 2.0 * (years - 2000) + np.random.normal(scale=1, size=len(dates))

    # Simulate sea level (rising)
    sea_level = 0.1 * (years - 2000) + np.random.normal(scale=0.5, size=len(dates))

    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Year': years,
        'Month': months,
        'Temperature': temperature,
        'Rainfall': rainfall,
        'CO2': co2,
        'Sea_Level': sea_level
    })

    # Introduce some missing values and outliers for cleaning demo
    # Randomly make 5% of Temperature NaN
    mask = np.random.rand(len(df)) < 0.05
    df.loc[mask, 'Temperature'] = np.nan
    # Random outlier
    df.loc[100, 'Temperature'] = 100.0
    df.loc[200, 'Rainfall'] = 300.0

    # Save to CSV
    df.to_csv(output_csv, index=False)
    print(f"Synthetic data generated and saved to {output_csv}")

if __name__ == "__main__":
    generate_data()

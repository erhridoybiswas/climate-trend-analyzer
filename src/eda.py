"""
Exploratory Data Analysis (EDA) on climate data:
Plots and summary statistics to uncover basic patterns.
"""
import pandas as pd
import matplotlib.pyplot as plt

def describe_data(df):
    """Print summary statistics of climate variables."""
    print("=== Data Description ===")
    print(df.describe())

def plot_time_series(df, column, title, filename):
    """Plot a time-series of a given column (by Date)."""
    plt.figure(figsize=(8,4))
    plt.plot(df['Date'], df[column], marker='.', linestyle='-', alpha=0.7)
    plt.title(title)
    plt.xlabel('Year')
    plt.ylabel(column)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Saved plot: {filename}")

if __name__ == "__main__":
    df = pd.read_csv('data/processed/climate_clean.csv', parse_dates=['Date'])
    # Summary stats
    describe_data(df[['Temperature','Rainfall','CO2','Sea_Level']])
    # Plots
    plot_time_series(df, 'Temperature', 'Monthly Average Temperature (Synthetic)', 'outputs/charts/temperature_time_series.png')
    plot_time_series(df, 'Rainfall', 'Monthly Rainfall (Synthetic)', 'outputs/charts/rainfall_time_series.png')

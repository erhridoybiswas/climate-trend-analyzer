"""
Trend analysis: fit linear models to detect climate trends.
"""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def compute_trend(df, column):
    """
    Compute linear trend of 'column' over time (by year).
    Returns slope (unit change per year) and intercept.
    """
    # Use year as independent variable
    X = df['Year'].values.reshape(-1,1)
    y = df[column].values
    model = LinearRegression()
    model.fit(X, y)
    slope = model.coef_[0]
    intercept = model.intercept_
    print(f"Trend for {column}: slope={slope:.4f} per year, intercept={intercept:.2f}")
    return slope, intercept

def plot_trend(df, column, slope, intercept, filename):
    """Plot the data points and fitted trend line."""
    plt.figure(figsize=(6,4))
    plt.scatter(df['Year'], df[column], alpha=0.5, label=column)
    # Compute fitted values
    years = np.array(df['Year'].unique())
    trend_line = intercept + slope * years
    plt.plot(years, trend_line, color='red', label='Trend')
    plt.title(f"{column} Trend Over Years")
    plt.xlabel('Year')
    plt.ylabel(column)
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Saved trend plot: {filename}")

if __name__ == "__main__":
    import matplotlib.pyplot as plt
    df = pd.read_csv('data/processed/climate_clean.csv')
    # Compute and plot trend
    slope, intercept = compute_trend(df, 'Temperature')
    plot_trend(df, 'Temperature', slope, intercept, 'outputs/charts/temp_trend.png')

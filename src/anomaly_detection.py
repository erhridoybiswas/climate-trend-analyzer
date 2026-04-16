"""
Anomaly detection: find values far from the norm.
"""
import pandas as pd
import matplotlib.pyplot as plt
import os

def detect_anomalies(df, column, z_threshold=2.0):
    """
    Simple anomaly detection using Z-score
    """
    mean = df[column].mean()
    std = df[column].std()
    df['Zscore'] = (df[column] - mean) / std

    anomalies = df[abs(df['Zscore']) > z_threshold]

    print(f"Detected {len(anomalies)} anomalies in {column} (|z| > {z_threshold})")
    return anomalies


def plot_anomalies(df, anomalies):
    # Create folder if not exists
    os.makedirs("outputs", exist_ok=True)

    plt.figure(figsize=(12,6))

    # Plot full data
    plt.plot(df['Date'], df['Temperature'], label='Temperature')

    # Plot anomalies (if exists)
    if not anomalies.empty:
        plt.scatter(anomalies['Date'], anomalies['Temperature'],
                    color='red', label='Anomalies')

    plt.title("Temperature Anomalies")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    # 🔥 SAVE IMAGE
    plt.savefig("outputs/charts/anomaly_plot.png")

    plt.close()


if __name__ == "__main__":
    df = pd.read_csv('data/processed/climate_clean.csv', parse_dates=['Date'])

    anomalies = detect_anomalies(df, 'Temperature', z_threshold=1.5)

    print(anomalies[['Date','Temperature','Zscore']].head())

    # Save CSV
    os.makedirs("outputs/reports", exist_ok=True)
    anomalies.to_csv('outputs/reports/temperature_anomalies.csv', index=False)

    # 🔥 IMPORTANT: call plot function
    plot_anomalies(df, anomalies)

    print("Anomaly plot saved at outputs/charts/anomaly_plot.png")
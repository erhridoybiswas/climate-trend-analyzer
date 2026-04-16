"""
Data cleaning functions: load raw data, handle missing values and outliers.
"""
import pandas as pd
import numpy as np

def load_data(filepath):
    """Load raw climate CSV into a DataFrame."""
    df = pd.read_csv(filepath, parse_dates=['Date'])
    print("Data loaded:", df.shape, "records")
    return df

def clean_data(df):
    """
    Clean climate data:
    - Drop duplicates
    - Handle missing values
    - Cap outliers
    """
    initial_count = len(df)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Handle missing values
    df['Temperature'] = df['Temperature'].interpolate().bfill().ffill()
    df['Rainfall'] = df['Rainfall'].interpolate().bfill().ffill()

    # Remove any remaining NaNs
    df = df.dropna()

    # Cap extreme outliers
    df.loc[df['Temperature'] > 60, 'Temperature'] = df['Temperature'].median()
    df.loc[df['Rainfall'] > 500, 'Rainfall'] = df['Rainfall'].median()

    final_count = len(df)
    print(f"Cleaned data: dropped {initial_count-final_count} rows, remaining {final_count}")

    return df

if __name__ == "__main__":
    df_raw = load_data('data/raw/climate_data.csv')
    df_clean = clean_data(df_raw)
    df_clean.to_csv('data/processed/climate_clean.csv', index=False)
    print("Clean data saved.")
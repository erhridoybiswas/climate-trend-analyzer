import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def forecast_arima(df, column, periods=12):
    # Set Date as index and use Month-End frequency
    ts = df.set_index('Date')[column].asfreq('ME')

    # Fill missing values
    ts = ts.interpolate().bfill().ffill()

    # Build ARIMA model
    model = ARIMA(ts, order=(2, 1, 2))
    model_fit = model.fit()

    # Forecast future values
    forecast = model_fit.forecast(steps=periods)

    return forecast

if __name__ == "__main__":
    df = pd.read_csv("data/processed/climate_clean.csv", parse_dates=['Date'])

    forecast = forecast_arima(df, 'Temperature', periods=12)

    print("12-Month Forecast:")
    print(forecast)
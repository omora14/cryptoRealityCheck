import os
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("GECKO_API")

HEADERS = {
    "accept": "application/json",
    "x-cg-demo-api-key": API_KEY 
}

def fetch_historical_data(coin_id: str, days: int = 365, vs_currency: str = "usd") -> pd.DataFrame:
    """
    Fetch historical market data for a specific coin from CoinGecko API.
    Includes price, market cap, and total volume.
    Args:
        coin_id (str): The CoinGecko coin ID (e.g., 'bitcoin', 'ethereum').
        days (int): Number of days to fetch data for.
        vs_currency (str): The target currency (default is 'usd').
    Returns:
        pd.DataFrame: DataFrame containing date, coin, price, market cap, and total volume.

    """
    url = f"{BASE_URL}/coins/{coin_id}/market_chart"
    params = {"vs_currency": vs_currency, "days": days}

    response = requests.get(url, headers=HEADERS, params=params)
    response.raise_for_status()

    data = response.json()

    # build DataFrame with price, market cap, and volume
    df = pd.DataFrame({
        "timestamp": [p[0] for p in data["prices"]],
        "price": [p[1] for p in data["prices"]],
        "market_cap": [m[1] for m in data["market_caps"]],
        "total_volume": [v[1] for v in data["total_volumes"]],
    })

    df["date"] = pd.to_datetime(df["timestamp"], unit="ms")
    df["coin"] = coin_id.capitalize()

    df = df[["date", "coin", "price", "market_cap", "total_volume"]]

    return df

def get_crypto_prices(save_csv: bool = True) -> pd.DataFrame:
    """
    Fetch Bitcoin and Ethereum data, combine, and save as CSV.
    c
    """
    print("Fetching Bitcoin data...")
    btc = fetch_historical_data("bitcoin")

    print("Fetching Ethereum data...")
    eth = fetch_historical_data("ethereum")

    combined = pd.concat([btc, eth], ignore_index=True)

    os.makedirs("data", exist_ok=True)

    if save_csv:
        filepath = os.path.join("data", "prices.csv")
        combined.to_csv(filepath, index=False)
        print(f"Data saved to {filepath}")

    return combined

if __name__ == "__main__":
    df = get_crypto_prices()
    print(df.head())

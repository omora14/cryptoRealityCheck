# clean_data.py

import pandas as pd
import os

def load_and_clean_data(filepath="data/prices.csv") -> pd.DataFrame:
    """
    Load and clean the crypto price data.
    Steps:
      - Load CSV
      - Convert date to datetime
      - Remove duplicates
      - Sort by date
      - Resample to daily mean
      - Normalize numeric columns
      - Smooth price column using rolling average
      - Save cleaned CSV as prices_cleaned.csv
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    df = pd.read_csv(filepath)
    df["date"] = pd.to_datetime(df["date"])

    # remove duplicates, sort
    df = df.drop_duplicates().sort_values(by=["coin", "date"])

    df = (
        df.set_index("date")
        .groupby("coin")
        .resample("1D")
        .mean(numeric_only=True)
        .reset_index()
    )

    for col in ["price", "market_cap", "total_volume"]:
        df[f"{col}_norm"] = df.groupby("coin")[col].transform(
            lambda x: (x - x.min()) / (x.max() - x.min())
        )

    df["price_smoothed"] = df.groupby("coin")["price"].transform(
        lambda x: x.rolling(window=3, min_periods=1).mean()
    )

    cleaned_path = "data/prices_cleaned.csv"
    df.to_csv(cleaned_path, index=False)
    print(f"Crypto data cleaned and saved to {cleaned_path}")

    return df


def clean_social_data(filepath: str) -> pd.DataFrame:
    """
    Clean and prepare the social sentiment dataset.
    Steps:
      - Build date from Year, Month, Day
      - Convert Sentiment to numeric score
      - Drop missing rows
      - Compute daily average sentiment
      - Save cleaned CSV as sentimentdataset_cleaned.csv
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    df = pd.read_csv(filepath)

    if all(col in df.columns for col in ["Year", "Month", "Day"]):
        df["date"] = pd.to_datetime(df[["Year", "Month", "Day"]])
    else:
        # fallback to Timestamp if available
        df["date"] = pd.to_datetime(df["Timestamp"], errors="coerce")

    sentiment_map = {"Positive": 1, "Neutral": 0, "Negative": -1}
    df["sentiment_score"] = df["Sentiment"].str.strip().map(sentiment_map)

    df = df.dropna(subset=["sentiment_score", "date"])

    daily_sentiment = (
        df.groupby("date")["sentiment_score"]
        .mean()
        .reset_index()
    )

    cleaned_path = "data/sentimentdataset_cleaned.csv"
    daily_sentiment.to_csv(cleaned_path, index=False)
    print(f"Social sentiment data cleaned and saved to {cleaned_path}")

    return daily_sentiment


if __name__ == "__main__":
    clean_df = load_and_clean_data()
    print(clean_df.head())

    social_df = clean_social_data("data/sentimentdataset.csv")
    print(social_df.head())

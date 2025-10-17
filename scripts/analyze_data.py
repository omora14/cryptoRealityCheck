import pandas as pd
from clean_data import load_and_clean_data, clean_social_data
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

def analyze_data(crypto_file="data/prices.csv", sentiment_file="data/sentimentdataset.csv"):
    crypto_df = load_and_clean_data(crypto_file)
    social_df = clean_social_data(sentiment_file)

    crypto_df["daily_change"] = crypto_df.groupby("coin")["price"].pct_change().fillna(0)

    crypto_daily = crypto_df.pivot(index="date", columns="coin", values="daily_change").reset_index()
    crypto_daily.columns.name = None
    crypto_daily = crypto_daily.rename(columns={"Bitcoin": "btc_change", "Ethereum": "eth_change"})


    crypto_daily["date"] = pd.to_datetime(crypto_daily["date"]).dt.date
    social_df["date"] = pd.to_datetime(social_df["date"]).dt.date

 
    merged_df = pd.merge(crypto_daily, social_df, how="left", on="date")

    # drop rows without sentiment_score for regression
    merged_df = merged_df.dropna(subset=["sentiment_score"])

    if merged_df.empty:
        raise ValueError("Merged dataset is empty! No overlapping dates with sentiment data.")

   
    corr_btc = merged_df["btc_change"].corr(merged_df["sentiment_score"])
    corr_eth = merged_df["eth_change"].corr(merged_df["sentiment_score"])

    X = merged_df[["sentiment_score"]]
    y_btc = merged_df["btc_change"]

    btc_model = LinearRegression()
    btc_model.fit(X, y_btc)
    merged_df["btc_predicted"] = btc_model.predict(X)
    r2_btc = r2_score(y_btc, merged_df["btc_predicted"])


    results = {
        "merged_data": merged_df,
        "corr_btc": corr_btc,
        "corr_eth": corr_eth,
        "btc_r2": r2_btc,
        "btc_model": btc_model
    }

    return results

if __name__ == "__main__":
    res = analyze_data()
    print("Correlation BTC vs Sentiment:", res["corr_btc"])
    print("Correlation ETH vs Sentiment:", res["corr_eth"])
    print("R^2 BTC regression:", res["btc_r2"])
    print(res["merged_data"].head())

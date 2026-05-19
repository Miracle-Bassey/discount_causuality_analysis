import numpy as np
import pandas as pd
import os


def generate_data(n_days=365, seed=42):
    """
    Generates synthetic daily e-commerce store highlighting just a product data with intentional confounding.
    Discounts are more likely to happen on high-demand days.
    Parameters:
    -----------
    n_days : int, default=365
        Number of days of data to generate
    seed : int, default=42
        Random seed for reproducibility
    Returns:
    --------
    pd.DataFrame
        DataFrame containing the generated data

    """
    np.random.seed(seed)
    # Create date range starting from January 1, 2025
    dates = pd.date_range(start="2025-01-01", periods=n_days)
    df = pd.DataFrame({"date": dates})

    # Seasonality
    df["day_of_week"] = df["date"].dt.dayofweek
    # binary indicator for weekends (Saturday=5, Sunday=6)
    df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)

    # Holidays
    # Randomly assign 8% of days as holidays (that is proxy of 29 days per year)
    df["holiday"] = (np.random.rand(n_days) < 0.08).astype(int)

    # Traffic is our confounder,it affects discount decisions and sales.
    # so base traffic: 800 visitors
    # Weekend boost: +300 visitors
    # Holiday boost: +500 visitors
    # Random daily visitors variation: normal distribution with an std of 100
    df["traffic"] = (
        800
        + 300 * df["is_weekend"]
        + 500 * df["holiday"]
        + np.random.normal(0, 100, n_days)
    ).astype(int)


    # Pricing
    df["base_price"] = 100

    # Discount assignment is NOT random, bust based off high traffics days and holidays
    df["is_discount_day"] = (
        (df["traffic"] > 1100) | (df["holiday"] == 1)
    ).astype(int)

    # Assign discount percentage on discount days
    # 50% chance of 10% off, 30% chance of 20% off, 20% chance of 30% off
    df["discount"] = df["is_discount_day"] * np.random.choice(
        [0.1, 0.2, 0.3],  # probability
        size=n_days, p=[0.5, 0.3, 0.2] # discount in percentage
    )

    # Calculate final price after discount
    df["price"] = df["base_price"] * (1 - df["discount"])

    # Sales Model (this is the causaul relationship we want to uncover/estimate)
    df["sales"] = (
        0.05 * df["traffic"]
        # 5% of traffic converts to sales
        + 15 * df["discount"] * 10
        # Discount effect (15 sales per 1% discount)
        + 10 * df["holiday"]
        # Holiday sales boost
        + np.random.normal(0, 20, n_days)
        # Random daily variation
    ).clip(lower=0).astype(int)
    # Ensure no negative sales

    # Revenue
    df["revenue"] = df["sales"] * df["price"]

    return df


if __name__ == "__main__":
        
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    # Generate the data
    df = generate_data(n_days=365, seed=42)
    
    # Save to CSV in the data folder
    df.to_csv("data/sales.csv", index=False)
    
    print("Data generated successfully!")
    print(f"Shape: {df.shape}")
    print(df.head())
    

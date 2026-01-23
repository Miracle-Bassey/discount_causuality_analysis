
import pandas as pd

def load_sales_data(path="data/sales.csv"):
    """
    Load and lightly prepare sales data for analysis.
    """
    df = pd.read_csv(path)

    # Parse dates
    df["date"] = pd.to_datetime(df["date"])

    return df

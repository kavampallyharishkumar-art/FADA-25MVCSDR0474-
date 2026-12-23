import pandas as pd
import numpy as np
from pathlib import Path
 
DATA_FILE = Path(__file__).parent / "retail_sales.csv"
 
def main():
    df = pd.read_csv(DATA_FILE)
    print("ORIGINAL DATA")
    print(df.to_string(index=False))
 
    print("\nDATA TYPES")
    print(df.dtypes.to_string())
 
    # Clean missing values and duplicate rows.
    df = df.drop_duplicates()
    df["quantity"] = df["quantity"].fillna(df["quantity"].median())
    df["price"] = df["price"].fillna(df["price"].median())
    df["quantity"] = df["quantity"].astype(int)
    df["price"] = df["price"].astype(float)
 
    # Create a calculated column.
    df["sales"] = df["quantity"] * df["price"]
 
    print("\nCLEANED DATA")
    print(df.to_string(index=False))
 
    print("\nFILTER: sales >= 500")
    print(df[df["sales"] >= 500].to_string(index=False))
 
    print("\nSORTED BY SALES (HIGH TO LOW)")
    print(df.sort_values("sales", ascending=False)[["product", "sales"]].to_string(index=False))
 
    print("\nTOTAL SALES BY CATEGORY")
    print(df.groupby("category")["sales"].sum().to_string())
 
    # Compare NumPy vectorisation with a normal Python loop.
    quantities = df["quantity"].to_numpy()
    prices = df["price"].to_numpy()
    vector_result = quantities * prices
    loop_result = [int(q) * float(p) for q, p in zip(quantities, prices)]
 
    print("\nNUMPY VECTORISED SALES:", vector_result.tolist())
    print("PYTHON LOOP SALES:      ", loop_result)
print("\nPrepared by Parthavi")
__name__ == "__main__":
    main()

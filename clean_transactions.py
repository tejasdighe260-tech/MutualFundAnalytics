import pandas as pd

df = pd.read_csv("data/raw/08_investor_transactions.csv")

df = df.drop_duplicates()

df = df[df["amount_inr"] > 0]

df.to_csv(
    "data/processed/clean_transactions.csv",
    index=False
)

print("Transactions cleaned")

import pandas as pd
from pathlib import Path

df = pd.read_csv("data/raw.csv")
before = len(df)

df = df.drop_duplicates(subset="id")
df = df.dropna()
df = df[
    (df["quantity"] > 0) &
    (df["price"] > 0) &
    (df["revenue"] > 0)
]

Path("data").mkdir(exist_ok=True)
df.to_csv("data/clean.csv", index=False)

print("До очистки:", before)
print("После очистки:", len(df))
print("Потери:", before - len(df))


import json
import numpy as np
import pandas as pd
from pathlib import Path

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

rows = int(__import__("sys").argv[1])
seed = config["seed"]
rng = np.random.default_rng(seed)

df = pd.DataFrame({
    "id": np.arange(1, rows + 1),
    "customer_id": rng.integers(1, 10001, rows),
    "date": pd.date_range("2025-01-01", periods=rows, freq="min"),
    "quantity": rng.integers(1, 10, rows),
    "price": rng.uniform(500, 20000, rows).round(2)
})

df["revenue"] = (df["quantity"] * df["price"]).round(2)

Path("data").mkdir(exist_ok=True)
df.to_csv("data/raw.csv", index=False)

print(f"Создано записей: {len(df)}")

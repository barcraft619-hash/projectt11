
import pandas as pd

df = pd.read_csv("data/clean.csv")

customers = df.groupby("customer_id").agg(
    orders=("id", "count"),
    revenue=("revenue", "sum")
).reset_index()

customers["segment"] = pd.qcut(
    customers["revenue"].rank(method="first"),
    q=3,
    labels=["Низкий", "Средний", "Высокий"]
)

customers.to_csv("data/segments.csv", index=False)

print(customers["segment"].value_counts())

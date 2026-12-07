
import pandas as pd
import json
from pathlib import Path
from sklearn.metrics import mean_absolute_error
from sklearn.ensemble import RandomForestRegressor
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean.csv")
df["date"] = pd.to_datetime(df["date"])

daily = df.groupby(df["date"].dt.date)["revenue"].sum()
daily = daily.reset_index()
daily.columns = ["date", "revenue"]

daily["day"] = range(len(daily))

if len(daily) < 5:
    raise ValueError("Недостаточно дней для прогноза")

split = max(1, int(len(daily) * 0.8))
train = daily.iloc[:split]
test = daily.iloc[split:]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(train[["day"]], train["revenue"])
predictions = model.predict(test[["day"]])

mae = mean_absolute_error(test["revenue"], predictions)

plt.figure(figsize=(10, 5))
plt.plot(test["day"], test["revenue"], label="Факт")
plt.plot(test["day"], predictions, label="Прогноз")
plt.legend()
plt.title("Прогноз продаж")
plt.savefig("data/forecast.png")
plt.close()

print("MAE:", round(mae, 2))

with open("data/mae.json", "w") as f:
    json.dump({"mae": float(mae)}, f)

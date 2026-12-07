
import argparse
import json
import subprocess
import sys
import time
import os
from pathlib import Path
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument(
    "--mode",
    choices=["daily", "benchmark"],
    default="daily"
)
args = parser.parse_args()

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

rows = config[
    "daily_rows" if args.mode == "daily"
    else "benchmark_rows"
]

Path("data").mkdir(exist_ok=True)

steps = [
    ("generate_sales.py", [str(rows)]),
    ("clean_sales.py", []),
    ("segment.py", []),
    ("forecast.py", [])
]

started = time.time()

for script, extra in steps:
    print(f"\nЗапуск: {script}")
    result = subprocess.run(
        [sys.executable, script] + extra,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(result.stderr)
        raise SystemExit(f"Ошибка этапа: {script}")

    print(result.stdout)

    required = {
        "generate_sales.py": "data/raw.csv",
        "clean_sales.py": "data/clean.csv",
        "segment.py": "data/segments.csv",
        "forecast.py": "data/forecast.png"
    }

    output = Path(required[script])

    if not output.exists() or output.stat().st_size == 0:
        raise SystemExit(f"Нет результата этапа: {script}")

raw = pd.read_csv("data/raw.csv")
clean = pd.read_csv("data/clean.csv")
segments = pd.read_csv("data/segments.csv")

if raw["id"].duplicated().any():
    raise SystemExit("Дубли ID в исходных данных")

if clean["id"].duplicated().any():
    raise SystemExit("Дубли ID после очистки")

if len(clean) > len(raw):
    raise SystemExit("Ошибка баланса очистки")

with open("data/mae.json") as f:
    mae = json.load(f)["mae"]

summary = {
    "mode": args.mode,
    "started_at": time.strftime(
        "%Y-%m-%d %H:%M:%S",
        time.localtime(started)
    ),
    "seed": config["seed"],
    "raw_rows": len(raw),
    "clean_rows": len(clean),
    "cleaning_losses": len(raw) - len(clean),
    "revenue": round(float(clean["revenue"].sum()), 2),
    "segments": {
        str(k): int(v)
        for k, v in segments["segment"].value_counts().items()
    },
    "mae": mae,
    "charts": ["data/forecast.png"]
}

temp = Path("data/summary.tmp")
temp.write_text(
    json.dumps(summary, ensure_ascii=False, indent=4),
    encoding="utf-8"
)
os.replace(temp, "data/summary.json")

print("\nКОНВЕЙЕР УСПЕШНО ЗАВЕРШЁН")
print("Отчёт: data/summary.json")
print("Время:", round(time.time() - started, 2), "сек.")

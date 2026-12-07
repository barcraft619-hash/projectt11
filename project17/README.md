
# Автоматизированная аналитическая система

## Установка

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Установка библиотек:

```bash
pip install -r requirements.txt
```

## Ежедневный режим

```bash
python pipeline.py --mode daily
```

## Benchmark

```bash
python pipeline.py --mode benchmark
```

## Dashboard

```bash
streamlit run dashboard.py
```

## Результаты

- data/raw.csv — исходные данные
- data/clean.csv — очищенные данные
- data/segments.csv — сегменты клиентов
- data/forecast.png — график прогноза
- data/summary.json — итоговый отчёт

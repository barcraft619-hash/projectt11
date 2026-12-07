
import streamlit as st
import pandas as pd
import json
from pathlib import Path

st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Аналитическая система продаж")

if not Path("data/summary.json").exists():
    st.warning("Сначала запустите pipeline.py")
    st.stop()

with open("data/summary.json", encoding="utf-8") as f:
    data = json.load(f)

st.header("Главная сводка")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Исходные записи", f'{data["raw_rows"]:,}')
c2.metric("После очистки", f'{data["clean_rows"]:,}')
c3.metric("Выручка", f'{data["revenue"]:,.2f} ₸')
c4.metric("MAE", f'{data["mae"]:,.2f}')

st.caption("Источник: data/summary.json")

st.header("Качество данных")

st.write("Потери при очистке:", data["cleaning_losses"])

if data["raw_rows"]:
    loss_rate = data["cleaning_losses"] / data["raw_rows"] * 100
    st.metric("Доля потерь", f"{loss_rate:.2f}%")

    if loss_rate > 10:
        st.error("Проверка качества: потери превышают 10%")
    else:
        st.success("Проверка качества пройдена")

st.header("Сегментация клиентов")

segments = pd.DataFrame(
    list(data["segments"].items()),
    columns=["Сегмент", "Количество"]
)

st.bar_chart(
    segments.set_index("Сегмент")
)

st.header("Прогноз продаж")

if Path("data/forecast.png").exists():
    st.image("data/forecast.png")

st.caption("Источник прогноза: forecast.py. MAE — средняя абсолютная ошибка прогноза.")

st.header("Данные SQL-эксперимента")

if Path("data/clean.csv").exists():
    df = pd.read_csv("data/clean.csv")
    st.dataframe(df.head(100), use_container_width=True)
else:
    st.info("Данные пока отсутствуют")

st.caption(f'Режим: {data["mode"]} | Seed: {data["seed"]}')

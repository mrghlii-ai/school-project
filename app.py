
import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

# Название программы
st.title("Анализ динамики акций")
st.write("Программа для анализа биржевых данных.")

# Ввод тикера
ticker = st.text_input("Введите тикер акции", "AAPL")

# Выбор периода
period_name = st.selectbox(
    "Выберите период",
    ["1 месяц", "3 месяца", "6 месяцев", "1 год", "5 лет"]
)

# Перевод периода для загрузки данных
if period_name == "1 месяц":
    period = "1mo"
elif period_name == "3 месяца":
    period = "3mo"
elif period_name == "6 месяцев":
    period = "6mo"
elif period_name == "1 год":
    period = "1y"
else:
    period = "5y"

# Загрузка данных
if st.button("Загрузить данные"):
    stock = yf.Ticker(ticker)
    data = stock.history(period=period)

    if data.empty:
        st.write("Данные не найдены. Проверьте тикер.")
    else:
        # Расчёт показателей
        prices = data["Close"]

        first_price = prices.iloc[0]
        last_price = prices.iloc[-1]

        change = (last_price - first_price) / first_price * 100
        average = prices.mean()

        # Расчёт скользящей средней за 20 дней
        ma20 = prices.rolling(20).mean()
        data["MA20"] = ma20

        # Перевод названий столбцов
        data = data.rename(columns={
            "Open": "Цена открытия",
            "High": "Максимальная цена",
            "Low": "Минимальная цена",
            "Close": "Цена закрытия",
            "Volume": "Объём торгов",
            "Dividends": "Дивиденды",
            "Stock Splits": "Дробление акций",
            "MA20": "Скользящая средняя (20 дней)"
        })

        # Вывод таблицы
        st.subheader("Исторические данные")
        st.dataframe(data)

        # Вывод результатов
        st.subheader("Результаты анализа")
        st.write("Изменение цены:", round(change, 2), "%")
        st.write("Средняя цена:", round(average, 2))

        # График цены акции
        st.subheader("График изменения цены")

        plt.figure(figsize=(10, 5))
        plt.plot(prices, label="Цена акции")
        plt.xlabel("Дата")
        plt.ylabel("Цена")
        plt.legend()
        plt.grid()
        st.pyplot(plt)
        plt.close()

        # График скользящей средней
        st.subheader("График скользящей средней")

        plt.figure(figsize=(10, 5))
        plt.plot(prices, label="Цена акции")
        plt.plot(ma20, label="Скользящая средняя (20 дней)")
        plt.xlabel("Дата")
        plt.ylabel("Цена")
        plt.legend()
        plt.grid()
        st.pyplot(plt)
        plt.close()

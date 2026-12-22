import pandas as pd
import matplotlib.pyplot as plt


# 1. Загрузка и очистка данных
def load_books(filename):
    df = pd.read_csv(filename)
    df.columns = df.columns.str.strip()

    # Приводим названия столбцов Kaggle к названиям из ДЗ
    df = df.rename(columns={
        "Book Name": "title",
        "Author": "authors",
        "Book_average_rating": "average_rating",
        "Book_ratings_count": "ratings_count",
        "units sold": "units_sold"
    })

    # Оставляем поля, необходимые для анализа
    columns = ["title", "authors", "genre", "average_rating",
               "ratings_count", "units_sold"]
    df = df[columns].dropna(subset=[
        "title", "genre", "average_rating", "ratings_count", "units_sold"
    ])
    df = df[df["average_rating"].between(0, 5)]
    df = df[(df["ratings_count"] >= 0) & (df["units_sold"] >= 0)]
    return df


# 2. Фильтрация по количеству оценок и жанру
def filter_books(df, min_ratings=100, genre=None):
    filtered = df[df["ratings_count"] >= min_ratings]
    if genre is not None:
        filtered = filtered[filtered["genre"] == genre]
    return filtered


# 3. Расчет среднего рейтинга
def calculate_average_rating(df):
    return df["average_rating"].mean()


# 4. Топ книг по рейтингу или продажам
def get_top_books(df, n=5, by="average_rating"):
    return df.sort_values(by=by, ascending=False).head(n)


# 5. Общее количество проданных экземпляров
def calculate_total_sales(df):
    return df["units_sold"].sum()


# 6. Суммарные продажи по жанрам
def sales_by_genre(df):
    return df.groupby("genre")["units_sold"].sum().sort_values(ascending=False)


# 7. Диаграмма топ-5
def plot_books(df, by="average_rating"):
    books = get_top_books(df, 5, by)
    plt.figure(figsize=(10, 4))
    bars = plt.barh(books["title"], books[by], color="steelblue")
    plt.gca().invert_yaxis()
    if by == "average_rating":
        plt.xlabel("Средний рейтинг")
        plt.xlim(0, 5)
        plt.bar_label(bars, fmt="%.2f", label_type="center", color="white")
        plt.title("Топ-5 книг по рейтингу")
    else:
        plt.xlabel("Продано, экз.")
        plt.bar_label(bars, fmt="%.0f", label_type="center", color="white")
        plt.title("Топ-5 книг по продажам")
    plt.tight_layout()
    plt.show()

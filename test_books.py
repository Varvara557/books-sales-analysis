import pandas as pd
import pytest

from books_module import (
    load_books, filter_books, calculate_average_rating,
    get_top_books, calculate_total_sales, sales_by_genre
)


# Тестовые данные из ДЗ, дополненные жанрами и продажами
@pytest.fixture
def sample_books():
    return pd.DataFrame({
        "title": ["Книга 1", "Книга 2", "Книга 3"],
        "authors": ["Автор 1", "Автор 2", "Автор 3"],
        "genre": ["fiction", "fiction", "nonfiction"],
        "ratings_count": [150, 50, 300],
        "average_rating": [4.5, 3.8, 4.9],
        "units_sold": [100, 50, 200]
    })


# Четыре исходных сценария из ДЗ
def test_filter_books(sample_books):
    result = filter_books(sample_books, 100)
    assert len(result) == 2
    assert all(result["ratings_count"] >= 100)


def test_average_rating(sample_books):
    assert round(calculate_average_rating(sample_books), 2) == 4.40


def test_get_top_books(sample_books):
    result = get_top_books(sample_books, 2)
    assert len(result) == 2
    assert result.iloc[0]["title"] == "Книга 3"


def test_load_books(sample_books, tmp_path):
    file = tmp_path / "books.csv"
    sample_books.iloc[:1].rename(columns={
        "title": "Book Name",
        "authors": "Author",
        "average_rating": "Book_average_rating",
        "ratings_count": "Book_ratings_count",
        "units_sold": "units sold"
    }).to_csv(file, index=False)
    result = load_books(file)
    assert len(result) == 1
    assert "title" in result.columns


# Новые проверки
def test_clean_books(sample_books, tmp_path):
    file = tmp_path / "books.csv"
    sample_books.loc[0, "title"] = None
    sample_books.loc[1, "average_rating"] = 7
    sample_books.to_csv(file, index=False)
    assert len(load_books(file)) == 1


def test_filter_genre(sample_books):
    result = filter_books(sample_books, 100, "fiction")
    assert result["title"].tolist() == ["Книга 1"]


def test_top_sales(sample_books):
    result = get_top_books(sample_books, 2, "units_sold")
    assert result["title"].tolist() == ["Книга 3", "Книга 1"]


def test_total_sales(sample_books):
    assert calculate_total_sales(sample_books) == 350


def test_sales_by_genre(sample_books):
    result = sales_by_genre(sample_books)
    assert result["fiction"] == 150
    assert result["nonfiction"] == 200

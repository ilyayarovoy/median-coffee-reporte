import pytest
from reports.median_coffee import MedianCoffeeReport


def test_basic_case():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "300"},
        {"student": "B", "coffee_spent": "200"},
    ]

    result = MedianCoffeeReport().build(data)

    assert result[0]["student"] == "A"
    assert result[0]["median_coffee"] == 200


def test_even_number_of_values():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "300"},
    ]

    result = MedianCoffeeReport().build(data)

    assert result[0]["median_coffee"] == 200


def test_single_value():
    data = [
        {"student": "A", "coffee_spent": "500"},
    ]

    result = MedianCoffeeReport().build(data)

    assert result[0]["median_coffee"] == 500

    result = MedianCoffeeReport().build([])

def test_multiple_students():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "200"},
        {"student": "B", "coffee_spent": "300"},
        {"student": "B", "coffee_spent": "500"},
    ]

    result = MedianCoffeeReport().build(data)

    students = {r["student"]: r["median_coffee"] for r in result}

    assert students["A"] == 150
    assert students["B"] == 400


def test_sorting_descending():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "200"},
        {"student": "B", "coffee_spent": "500"},
        {"student": "B", "coffee_spent": "700"},
    ]

    result = MedianCoffeeReport().build(data)

    assert result[0]["student"] == "B"
    assert result[1]["student"] == "A"


def test_empty_input():
    # передаём пустой список → ожидаем пустой результат
    result = MedianCoffeeReport().build([])
    assert result == []
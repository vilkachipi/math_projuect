import pytest

from app.geometry.rectangle import rectangle_area


def test_rectangle_area_correct_length():
    """Проверяем корректное вычисление площади прямоугольника"""
    # Arrange
    width = "5"
    height = "3"
    expected_result = 15

    # Act
    actual_result = rectangle_area(width, height)

    # Assert
    assert actual_result == pytest.approx(expected_result)  # Важно для чисел с плавающей точкой

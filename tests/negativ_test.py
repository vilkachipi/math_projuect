import pytest

from app.geometry.rectangle import rectangle_area


def test_rectangle_area_string_data():
    """Проверяем появление ValueError при строковых значениях сторон прямоугольника"""
    # Arrange
    width = "hello"
    height = "world"

    # Act & Assert
    with pytest.raises(ValueError) as exc_info:
        rectangle_area(width, height)

    assert str(exc_info.value) == "Введено не числовое значение стороны"
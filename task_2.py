from __future__ import annotations
from typing import Sequence
from math import sqrt


class Vector:
    values: list[float]

    def __init__(self, values: Sequence[float]) -> None:
        """
        Ініціалізує вектор із заданими координатами.

        Args:
            values (Sequence[float]): послідовність чисел (координати вектора)
        """
        self.values = list(values)

    def __add__(self, other: Vector) -> Vector:
        """
        Повертає суму двох векторів (поелементно).

        Args:
            other (Vector): другий вектор для додавання

        Raises:
            ValueError: якщо розмірності векторів не співпадають

        Returns:
            Vector: новий вектор, що є сумою self та other
        """
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be of same length for addition.")
        return Vector([a + b for a, b in zip(self.values, other.values)])

    def __sub__(self, other: Vector) -> Vector:
        """
        Повертає різницю двох векторів (поелементно).

        Args:
            other (Vector): другий вектор для віднімання

        Raises:
            ValueError: якщо розмірності векторів не співпадають

        Returns:
            Vector: новий вектор, що є різницею self та other
        """
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be of same length for subtraction.")
        return Vector([a - b for a, b in zip(self.values, other.values)])

    def __mul__(self, scalar: float) -> Vector:
        """
        Множить вектор на скаляр.

        Args:
            scalar (float): число, на яке множаться всі координати self.values

        Returns:
            Vector: новий вектор, помножений на скаляр
        """
        return Vector([a * scalar for a in self.values])

    def __eq__(self, other: object) -> bool:
        """
        Порівнює два вектори за довжиною (на рівність).

        Args:
            other (object): об'єкт для порівняння (очікується Vector)

        Returns:
            bool: True, якщо довжини векторів рівні, інакше False
        """
        if not isinstance(other, Vector):
            return NotImplemented
        return self.length() == other.length()

    def __lt__(self, other: Vector) -> bool:
        """
        Порівнює два вектори за довжиною (менше).

        Args:
            other (Vector): другий вектор для порівняння

        Returns:
            bool: True, якщо self коротший за other
        """
        return self.length() < other.length()

    def length(self) -> float:
        """
        Обчислює довжину (модуль) вектора.

        Returns:
            float: довжина (модуль) вектора
        """
        return sqrt(sum(a * a for a in self.values))

    def __repr__(self) -> str:
        """
        Повертає строкове представлення вектора.

        Returns:
            str: строкове представлення self.values
        """
        return f"Vector({self.values})"


def test_vector() -> None:
    """
    Тестує основні операції з Vector.

    Створює тестові вектори v1, v2.
    Перевіряє додавання, віднімання, множення, порівняння, довжину, repr і винятки.

    Raises:
        AssertionError: якщо будь-який тест не проходить
    """
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, 5, 6])
    assert (v1 + v2) == Vector([5, 7, 9])
    assert (v2 - v1) == Vector([3, 3, 3])
    assert (v1 * 2) == Vector([2, 4, 6])
    assert (v1 == Vector([1, 2, 3]))
    assert (v1 < v2) == (v1.length() < v2.length())
    assert abs(v1.length() - 3.74165738677) < 1e-8
    assert repr(v1) == "Vector([1, 2, 3])"
    # Перевірка винятків
    try:
        v1 + Vector([1, 2])
    except ValueError as e:
        assert str(e) == "Vectors must be of same length for addition."
    else:
        assert False, "ValueError not raised for addition of different length vectors"
    try:
        v1 - Vector([1, 2])
    except ValueError as e:
        assert str(e) == "Vectors must be of same length for subtraction."
    else:
        assert False, "ValueError not raised for subtraction of different length vectors"


if __name__ == "__main__":
    test_vector()

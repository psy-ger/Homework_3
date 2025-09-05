from math import sqrt
from typing import Sequence, Any


class Vector:
    """
    Клас для представлення n-вимірного вектора та операцій над ним.
    values: координати вектора (list[float])
    """

    def __init__(self, values: Sequence[float]) -> None:
        """
        Ініціалізує вектор з координатами.

        Args:
                values (Sequence[float]): координати вектора
        """
        self.values = list(values)

    def __add__(self, other: 'Vector') -> 'Vector':
        """
        Додає два вектори поелементно.

        Args:
                other (Vector): другий вектор

        Raises:
                ValueError: якщо розмірності не співпадають

        Returns:
                Vector: сума векторів
        """
        if len(self.values) != len(other.values):
            raise ValueError(
                "Vectors must have the same dimension for addition.")
        return Vector([a + b for a, b in zip(self.values, other.values)])

    def __sub__(self, other: 'Vector') -> 'Vector':
        """
        Віднімає два вектори поелементно.

        Args:
                other (Vector): другий вектор

        Raises:
                ValueError: якщо розмірності не співпадають

        Returns:
                Vector: різниця векторів
        """
        if len(self.values) != len(other.values):
            raise ValueError(
                "Vectors must have the same dimension for subtraction.")
        return Vector([a - b for a, b in zip(self.values, other.values)])

    def __mul__(self, other: Any) -> float:
        """
        Обчислює скалярний добуток двох векторів.

        Args:
                other (Vector): другий вектор

        Raises:
                ValueError: якщо розмірності не співпадають

        Returns:
                float: скалярний добуток
        """
        if not isinstance(other, Vector):
            return NotImplemented
        if len(self.values) != len(other.values):
            raise ValueError(
                "Vectors must have the same dimension for dot product.")
        return sum(a * b for a, b in zip(self.values, other.values))

    def length(self) -> float:
        """
        Обчислює довжину (модуль) вектора.

        Returns:
                float: довжина вектора
        """
        return sqrt(sum(a * a for a in self.values))

    def __lt__(self, other: 'Vector') -> bool:
        """
        Порівнює два вектори за довжиною (менше).

        Args:
                other (Vector): другий вектор

        Returns:
                bool: True, якщо self коротший за other
        """
        return self.length() < other.length()

    def __eq__(self, other: Any) -> bool:
        """
        Перевіряє рівність векторів за координатами.

        Args:
                other (Any): інший об'єкт

        Returns:
                bool: True, якщо координати співпадають
        """
        if not isinstance(other, Vector):
            return NotImplemented
        return self.values == other.values

    def __repr__(self) -> str:
        """
        Повертає строкове представлення вектора.

        Returns:
                str: строкове представлення
        """
        return f"Vector({self.values})"


def test_vector() -> None:
    """
    Тестує основні операції з Vector.

    Raises:
            AssertionError: якщо будь-який тест не проходить
    """
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, 5, 6])
    assert (v1 + v2) == Vector([5, 7, 9])
    assert (v2 - v1) == Vector([3, 3, 3])
    assert abs((v1 * v2) - 32) < 1e-8  # 1*4+2*5+3*6=32
    assert v1 < v2
    assert v1 == Vector([1, 2, 3])
    assert abs(v1.length() - 3.74165738677) < 1e-8
    # Перевірка винятків
    try:
        v1 + Vector([1, 2])
    except ValueError as e:
        assert str(e) == "Vectors must have the same dimension for addition."
    else:
        assert False, "ValueError not raised for addition of different dimension vectors"


if __name__ == "__main__":
    test_vector()

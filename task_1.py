from __future__ import annotations
from math import gcd


class Fraction:
    """
    Клас для роботи з дробовими числами, підтримує основні арифметичні операції.
    numerator: чисельник дробу
    denominator: знаменник дробу
    """

    numerator: int
    denominator: int

    def __init__(self, numerator: int, denominator: int) -> None:
        """
        Ініціалізує дріб та скорочує його до найпростішого вигляду.

        Args:
            numerator (int): чисельник дробу
            denominator (int): знаменник дробу

        Raises:
            ValueError: якщо знаменник дорівнює нулю
        """
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")
        common: int = gcd(numerator, denominator)
        self.numerator = numerator // common
        self.denominator = denominator // common
        if self.denominator < 0:
            self.numerator *= -1
            self.denominator *= -1

    def __add__(self, other: Fraction) -> Fraction:
        """
        Додає два дроби.

        Args:
            other (Fraction): другий дріб для додавання

        Returns:
            Fraction: результат додавання (новий дріб)
        """
        num: int = self.numerator * other.denominator + other.numerator * self.denominator
        den: int = self.denominator * other.denominator
        return Fraction(num, den)

    def __sub__(self, other: Fraction) -> Fraction:
        """
        Віднімає два дроби.

        Args:
            other (Fraction): другий дріб для віднімання

        Returns:
            Fraction: результат віднімання (новий дріб)
        """
        num: int = self.numerator * other.denominator - other.numerator * self.denominator
        den: int = self.denominator * other.denominator
        return Fraction(num, den)

    def __mul__(self, other: Fraction) -> Fraction:
        """
        Множить два дроби.

        Args:
            other (Fraction): другий дріб для множення

        Returns:
            Fraction: результат множення (новий дріб)
        """
        num: int = self.numerator * other.numerator
        den: int = self.denominator * other.denominator
        return Fraction(num, den)

    def __truediv__(self, other: Fraction) -> Fraction:
        """
        Ділить два дроби.

        Args:
            other (Fraction): другий дріб для ділення

        Raises:
            ZeroDivisionError: якщо чисельник other дорівнює нулю

        Returns:
            Fraction: результат ділення (новий дріб)
        """
        if other.numerator == 0:
            raise ZeroDivisionError("Cannot divide by zero fraction.")
        num: int = self.numerator * other.denominator
        den: int = self.denominator * other.numerator
        return Fraction(num, den)

    def __eq__(self, other: object) -> bool:
        """
        Перевіряє рівність двох дробів.

        Args:
            other (object): інший дріб для порівняння

        Returns:
            bool: True, якщо дроби рівні
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return self.numerator == other.numerator and self.denominator == other.denominator

    def __repr__(self) -> str:
        """
        Повертає строкове представлення дробу у форматі "чисельник/знаменник".

        Returns:
            str: строкове представлення дробу
        """
        return f"{self.numerator}/{self.denominator}"


def test_fraction() -> None:
    """
    Тестує основні операції з Fraction.

    Створює тестові дроби a, b, c, d.
    Перевіряє додавання, віднімання, множення, ділення, скорочення, від'ємний знаменник, repr і винятки.

    Raises:
        AssertionError: якщо будь-який тест не проходить
    """
    a: Fraction = Fraction(1, 2)
    b: Fraction = Fraction(1, 3)
    assert repr(a) == "1/2"
    assert repr(b) == "1/3"
    assert (a + b) == Fraction(5, 6)
    assert (a - b) == Fraction(1, 6)
    assert (a * b) == Fraction(1, 6)
    assert (a / b) == Fraction(3, 2)
    c: Fraction = Fraction(2, 4)
    assert repr(c) == "1/2"
    d: Fraction = Fraction(-2, -4)
    assert repr(d) == "1/2"
    try:
        Fraction(1, 0)
    except ValueError as e:
        assert str(e) == "Denominator cannot be zero."
    else:
        assert False, "ValueError not raised for zero denominator"
    try:
        a / Fraction(0, 1)
    except ZeroDivisionError as e:
        assert str(e) == "Cannot divide by zero fraction."
    else:
        assert False, "ZeroDivisionError not raised for division by zero fraction"


if __name__ == "__main__":
    test_fraction()

from typing import Any


class Price:
    """
    Клас для представлення ціни з округленням до 2 знаків, арифметикою та порівняннями.
    value: значення ціни (float, округлене до 2 знаків)
    """

    def __init__(self, value: float) -> None:
        """
        Ініціалізує ціну з округленням до 2 знаків.

        Args:
                value (float): значення ціни

        Raises:
                ValueError: якщо ціна від'ємна

        Returns:
                None
        """
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._value = round(float(value), 2)

    @property
    def value(self) -> float:
        """
        Повертає значення ціни (float, 2 знаки).

        Returns:
                float: значення ціни
        """
        return self._value

    def __add__(self, other: 'Price') -> 'Price':
        """
        Додає дві ціни.

        Args:
                other (Price): інша ціна

        Returns:
                Price: сума цін
        """
        return Price(self.value + other.value)

    def __sub__(self, other: 'Price') -> 'Price':
        """
        Віднімає одну ціну від іншої.

        Args:
                other (Price): інша ціна

        Raises:
                ValueError: якщо результат від'ємний

        Returns:
                Price: різниця цін
        """
        result = self.value - other.value
        if result < 0:
            raise ValueError("Resulting price cannot be negative")
        return Price(result)

    def __eq__(self, other: Any) -> bool:
        """
        Перевіряє рівність цін.

        Args:
                other (Any): інший об'єкт

        Returns:
                bool: True, якщо ціни рівні
        """
        if not isinstance(other, Price):
            return NotImplemented
        return self.value == other.value

    def __lt__(self, other: 'Price') -> bool:
        """
        Порівнює ціни (менше).

        Args:
                other (Price): інша ціна

        Returns:
                bool: True, якщо self < other
        """
        return self.value < other.value

    def __repr__(self) -> str:
        """
        Повертає строкове представлення ціни.

        Returns:
                str: "Price(12.34)"
        """
        return f"Price({self.value:.2f})"


def test_price() -> None:
    """
    Тестує основні операції з Price.

    Raises:
            AssertionError: якщо будь-який тест не проходить
    """
    p1 = Price(10.123)
    p2 = Price(5.555)
    assert p1.value == 10.12
    assert p2.value == 5.55
    assert (p1 + p2) == Price(15.67)
    assert (p1 - p2) == Price(4.57)
    assert (p1 > p2)
    assert (p2 < p1)
    assert Price(10.00) == Price(10)
    # Від'ємна ціна
    try:
        Price(-1)
    except ValueError as e:
        assert str(e) == "Price cannot be negative"
    else:
        assert False, "ValueError not raised for negative price"
    # Від'ємний результат
    try:
        p2 - p1
    except ValueError as e:
        assert str(e) == "Resulting price cannot be negative"
    else:
        assert False, "ValueError not raised for negative result"


if __name__ == "__main__":
    test_price()

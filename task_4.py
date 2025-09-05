class BinaryNumber:
    """
    Клас для представлення двійкового числа та виконання двійкових операцій.
    value: ціле число, що зберігає значення у десятковій системі.
    """

    def __init__(self, value: int) -> None:
        """
        Ініціалізує BinaryNumber з цілим значенням.

        Args:
                value (int): десяткове представлення двійкового числа
        """
        self.value = value

    def __and__(self, other: 'BinaryNumber') -> 'BinaryNumber':
        """
        Виконує побітову операцію AND між двома BinaryNumber.

        Args:
                other (BinaryNumber): другий операнд

        Returns:
                BinaryNumber: результат AND
        """
        return BinaryNumber(self.value & other.value)

    def __or__(self, other: 'BinaryNumber') -> 'BinaryNumber':
        """
        Виконує побітову операцію OR між двома BinaryNumber.

        Args:
                other (BinaryNumber): другий операнд

        Returns:
                BinaryNumber: результат OR
        """
        return BinaryNumber(self.value | other.value)

    def __xor__(self, other: 'BinaryNumber') -> 'BinaryNumber':
        """
        Виконує побітову операцію XOR між двома BinaryNumber.

        Args:
                other (BinaryNumber): другий операнд

        Returns:
                BinaryNumber: результат XOR
        """
        return BinaryNumber(self.value ^ other.value)

    def __invert__(self) -> 'BinaryNumber':
        """
        Виконує побітову операцію NOT (інверсія всіх бітів).

        Returns:
                BinaryNumber: результат NOT
        """
        # Для 8-бітного представлення (0..255)
        return BinaryNumber(~self.value & 0xFF)

    def __repr__(self) -> str:
        """
        Повертає строкове представлення у вигляді двійкового числа.

        Returns:
                str: двійковий рядок (наприклад, '0b1010')
        """
        return bin(self.value)


def test_binary_number() -> None:
    """
    Тестує основні двійкові операції для BinaryNumber.

    Створює тестові числа, перевіряє AND, OR, XOR, NOT, repr.

    Raises:
            AssertionError: якщо будь-який тест не проходить
    """
    a = BinaryNumber(0b1010)  # 10
    b = BinaryNumber(0b1100)  # 12
    assert (a & b).value == 0b1000
    assert (a | b).value == 0b1110
    assert (a ^ b).value == 0b0110
    assert (~a).value == 0b11110101 & 0xFF  # ~10 = 0b11110101 (8-біт)
    assert repr(a) == '0b1010'
    assert repr(b) == '0b1100'


if __name__ == "__main__":
    test_binary_number()

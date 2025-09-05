from typing import List


class Person:
    """
    Клас для представлення людини з ім'ям та віком, підтримує порівняння за віком.
    name: ім'я людини
    age: вік людини
    """

    def __init__(self, name: str, age: int) -> None:
        """
        Ініціалізує об'єкт Person з ім'ям та віком.

        Args:
                name (str): ім'я людини
                age (int): вік людини
        """
        self.name = name
        self.age = age

    def __lt__(self, other: 'Person') -> bool:
        """
        Порівнює двох людей за віком (менше).

        Args:
                other (Person): інша людина для порівняння

        Returns:
                bool: True, якщо self молодший за other
        """
        return self.age < other.age

    def __eq__(self, other: object) -> bool:
        """
        Перевіряє рівність людей за віком.

        Args:
                other (object): інша людина для порівняння

        Returns:
                bool: True, якщо вік однаковий
        """
        if not isinstance(other, Person):
            return NotImplemented
        return self.age == other.age

    def __gt__(self, other: 'Person') -> bool:
        """
        Порівнює двох людей за віком (більше).

        Args:
                other (Person): інша людина для порівняння

        Returns:
                bool: True, якщо self старший за other
        """
        return self.age > other.age

    def __repr__(self) -> str:
        """
        Повертає строкове представлення об'єкта Person.

        Returns:
                str: "Person(name, age)"
        """
        return f"Person({self.name!r}, {self.age})"


def test_person_sort() -> None:
    """
    Тестує сортування списку об'єктів Person за віком.

    Створює список людей, сортує його та перевіряє правильність порядку.

    Raises:
            AssertionError: якщо сортування некоректне
    """
    people: List[Person] = [
        Person("Alice", 30),
        Person("Bob", 25),
        Person("Charlie", 40),
        Person("Diana", 20)
    ]
    sorted_people = sorted(people)
    assert [p.name for p in sorted_people] == [
        "Diana", "Bob", "Alice", "Charlie"]
    assert Person("A", 10) < Person("B", 20)
    assert Person("A", 10) == Person("B", 10)
    assert Person("A", 30) > Person("B", 20)


if __name__ == "__main__":
    test_person_sort()

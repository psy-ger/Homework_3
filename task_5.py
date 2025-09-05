from typing import Any, Iterable, Iterator


def my_len(obj: Any) -> int:
    """
    Повертає довжину об'єкта, використовуючи __len__ або __getitem__.

    Args:
            obj (Any): об'єкт, що підтримує __len__ або __getitem__

    Raises:
            TypeError: якщо об'єкт не підтримує підрахунок довжини

    Returns:
            int: довжина об'єкта
    """
    if hasattr(obj, '__len__'):
        return obj.__len__()
    elif hasattr(obj, '__getitem__'):
        i = 0
        try:
            while True:
                obj[i]
                i += 1
        except IndexError:
            return i
    else:
        raise TypeError('Object has no len() or __getitem__')


def my_sum(iterable: Iterable[Any], start: Any = 0) -> Any:
    """
    Повертає суму елементів ітерабельного об'єкта.

    Args:
            iterable (Iterable[Any]): ітерабельний об'єкт
            start (Any, optional): початкове значення. За замовчуванням 0.

    Returns:
            Any: сума елементів
    """
    total = start
    for x in iterable:
        total += x
    return total


def my_min(iterable: Iterable[Any]) -> Any:
    """
    Повертає мінімальний елемент ітерабельного об'єкта.

    Args:
            iterable (Iterable[Any]): ітерабельний об'єкт

    Raises:
            ValueError: якщо ітерабельний об'єкт порожній

    Returns:
            Any: мінімальний елемент
    """
    iterator = iter(iterable)
    try:
        min_value = next(iterator)
    except StopIteration:
        raise ValueError('my_min() arg is an empty sequence')
    for x in iterator:
        if x < min_value:
            min_value = x
    return min_value

# Клас для тестування


class MyList:
    """
    Клас-обгортка над list для демонстрації роботи my_len, my_sum, my_min.
    data: список елементів
    """

    def __init__(self, data: list[Any]) -> None:
        """
        Ініціалізує MyList з даними.

        Args:
                data (list[Any]): список елементів
        """
        self.data = data

    def __len__(self) -> int:
        """
        Повертає кількість елементів у списку.

        Returns:
                int: довжина списку
        """
        return len(self.data)

    def __getitem__(self, idx: int) -> Any:
        """
        Повертає елемент за індексом.

        Args:
                idx (int): індекс елемента

        Returns:
                Any: елемент за індексом
        """
        return self.data[idx]

    def __iter__(self) -> Iterator[Any]:
        """
        Повертає ітератор по елементах списку.

        Returns:
                Iterator[Any]: ітератор по data
        """
        return iter(self.data)


def test_my_functions() -> None:
    """
    Тестує функції my_len, my_sum, my_min на різних типах даних.

    Raises:
            AssertionError: якщо будь-який тест не проходить
    """
    lst = MyList([1, 2, 3, 4])
    assert my_len(lst) == 4
    assert my_sum(lst) == 10
    assert my_min(lst) == 1
    # Перевірка з вбудованим list
    assert my_len([1, 2, 3]) == 3
    assert my_sum([1, 2, 3]) == 6
    assert my_min([5, 2, 7]) == 2
    # Перевірка винятку для my_min
    try:
        my_min([])
    except ValueError as e:
        assert str(e) == 'my_min() arg is an empty sequence'
    else:
        assert False, 'ValueError not raised for empty sequence'


if __name__ == "__main__":
    test_my_functions()

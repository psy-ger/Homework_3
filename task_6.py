import re


class User:
    """
    Клас для представлення користувача з ім'ям, прізвищем та email.
    first_name: ім'я
    last_name: прізвище
    email: email-адреса
    """

    def __init__(self, first_name: str, last_name: str, email: str) -> None:
        """
        Ініціалізує користувача з ім'ям, прізвищем та email.

        Args:
                first_name (str): ім'я
                last_name (str): прізвище
                email (str): email-адреса
        """
        self._first_name = first_name
        self._last_name = last_name
        self._email = email

    @property
    def first_name(self) -> str:
        """
        Повертає ім'я користувача.

        Returns:
                str: ім'я
        """
        return self._first_name

    @first_name.setter
    def first_name(self, value: str) -> None:
        """
        Встановлює ім'я користувача.

        Args:
                value (str): нове ім'я
        """
        self._first_name = value

    @property
    def last_name(self) -> str:
        """
        Повертає прізвище користувача.

        Returns:
                str: прізвище
        """
        return self._last_name

    @last_name.setter
    def last_name(self, value: str) -> None:
        """
        Встановлює прізвище користувача.

        Args:
                value (str): нове прізвище
        """
        self._last_name = value

    @property
    def email(self) -> str:
        """
        Повертає email користувача.

        Returns:
                str: email-адреса
        """
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        """
        Встановлює email користувача.

        Args:
                value (str): новий email
        """
        self._email = value

    def is_valid_email(self) -> bool:
        """
        Перевіряє коректність формату email-адреси.

        Returns:
                bool: True, якщо email валідний
        """
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        return re.match(pattern, self._email) is not None


def test_user() -> None:
    """
    Тестує властивості та перевірку email у класі User.

    Raises:
            AssertionError: якщо будь-який тест не проходить
    """
    user = User("Ivan", "Ivanov", "ivan@example.com")
    assert user.first_name == "Ivan"
    assert user.last_name == "Ivanov"
    assert user.email == "ivan@example.com"
    user.first_name = "Petro"
    user.last_name = "Petrov"
    user.email = "petro@site.com"
    assert user.first_name == "Petro"
    assert user.last_name == "Petrov"
    assert user.email == "petro@site.com"
    assert user.is_valid_email() is True
    user.email = "bad-email"
    assert user.is_valid_email() is False


if __name__ == "__main__":
    test_user()

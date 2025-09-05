from typing import Any

"""get/set"""


class ProductWithGetSet:
    """
    Клас Product з get/set методами для price.
    name: назва товару
    _price: ціна товару (float)
    """

    def __init__(self, name: str, price: float) -> None:
        """
        Ініціалізує товар з ім'ям та ціною.

        Args:
            name (str): назва товару
            price (float): ціна товару

        Returns:
            None
        """
        self.name = name
        self._price = None
        self.set_price(price)

    def get_price(self) -> float:
        """
        Повертає ціну товару.

        Returns:
            float: ціна товару
        """
        return self._price

    def set_price(self, value: float) -> None:
        """
        Встановлює ціну товару, перевіряє невід'ємність.

        Args:
            value (float): нова ціна

        Raises:
            ValueError: якщо ціна від'ємна

        Returns:
            None
        """
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = float(value)


"""property"""


class ProductWithProperty:
    """
    Клас Product з @property для price.
    name: назва товару
    _price: ціна товару (float)
    """

    def __init__(self, name: str, price: float) -> None:
        """
        Ініціалізує товар з ім'ям та ціною.

        Args:
            name (str): назва товару
            price (float): ціна товару

        Returns:
            None
        """
        self.name = name
        self._price = None
        self.price = price

    @property
    def price(self) -> float:
        """
        Повертає ціну товару.

        Returns:
            float: ціна товару
        """
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        """
        Встановлює ціну товару, перевіряє невід'ємність.

        Args:
            value (float): нова ціна

        Raises:
            ValueError: якщо ціна від'ємна

        Returns:
            None
        """
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = float(value)


"""descriptor"""


class PriceDescriptor:
    """
    Дескриптор для price з перевіркою невід'ємності.
    """

    def __set_name__(self, owner, name):
        """
        Зберігає ім'я приватного атрибута для price.

        Args:
            owner: клас-власник
            name: ім'я атрибута

        Returns:
            None
        """
        self.private_name = '_' + name

    def __get__(self, instance, owner) -> float:
        """
        Повертає значення price з екземпляра.

        Args:
            instance: екземпляр класу
            owner: клас

        Returns:
            float: значення price
        """
        return getattr(instance, self.private_name)

    def __set__(self, instance, value: float) -> None:
        """
        Встановлює значення price, перевіряє невід'ємність.

        Args:
            instance: екземпляр класу
            value (float): нове значення ціни

        Raises:
            ValueError: якщо ціна від'ємна

        Returns:
            None
        """
        if value < 0:
            raise ValueError("Price cannot be negative")
        setattr(instance, self.private_name, float(value))


class CurrencyDescriptor:
    """
    Дескриптор для валюти (usd/eur), конвертує ціну при встановленні.
    """
    rates = {'usd': 1.0, 'eur': 0.9}  # 1 usd = 0.9 eur

    def __set_name__(self, owner, name):
        """
        Зберігає ім'я приватного атрибута для currency.

        Args:
            owner: клас-власник
            name: ім'я атрибута

        Returns:
            None
        """
        self.private_name = '_' + name

    def __get__(self, instance, owner) -> str:
        """
        Повертає поточну валюту екземпляра.

        Args:
            instance: екземпляр класу
            owner: клас

        Returns:
            str: поточна валюта ('usd' або 'eur')
        """
        return getattr(instance, self.private_name, 'usd')

    def __set__(self, instance, value: str) -> None:
        """
        Встановлює валюту, конвертує ціну при зміні валюти.

        Args:
            instance: екземпляр класу
            value (str): нова валюта ('usd' або 'eur')

        Raises:
            ValueError: якщо валюта не підтримується

        Returns:
            None
        """
        if value not in self.rates:
            raise ValueError("Currency must be 'usd' or 'eur'")
        old_cur = getattr(instance, self.private_name, 'usd')
        if hasattr(instance, 'price'):
            price = instance.price
            if old_cur != value:
                # Перевести в usd, потім у нову валюту
                price_usd = price / self.rates[old_cur]
                new_price = price_usd * self.rates[value]
                instance.price = new_price
        setattr(instance, self.private_name, value)


class ProductWithDescriptor:
    """
    Клас Product з дескриптором для price і currency.
    name: назва товару
    price: ціна (float, дескриптор)
    currency: валюта (usd/eur, дескриптор)
    """
    price = PriceDescriptor()
    currency = CurrencyDescriptor()

    def __init__(self, name: str, price: float, currency: str = 'usd') -> None:
        """
        Ініціалізує товар з ім'ям, ціною та валютою.

        Args:
            name (str): назва товару
            price (float): ціна товару
            currency (str): валюта ('usd' або 'eur')

        Returns:
            None
        """
        self.name = name
        self.price = price
        self.currency = currency


def test_products() -> None:
    """"""
    p1 = ProductWithGetSet('Apple', 10)
    assert p1.get_price() == 10
    p1.set_price(20)
    assert p1.get_price() == 20
    try:
        p1.set_price(-5)
    except ValueError:
        pass
    else:
        assert False, 'ValueError not raised for negative price (get/set)'

    # 2. ProductWithProperty
    p2 = ProductWithProperty('Banana', 5)
    assert p2.price == 5
    p2.price = 15
    assert p2.price == 15
    try:
        p2.price = -1
    except ValueError:
        pass
    else:
        assert False, 'ValueError not raised for negative price (property)'

    # 3. ProductWithDescriptor
    p3 = ProductWithDescriptor('Orange', 8, 'usd')
    assert p3.price == 8
    p3.price = 12
    assert p3.price == 12
    try:
        p3.price = -2
    except ValueError:
        pass
    else:
        assert False, 'ValueError not raised for negative price (descriptor)'
    # Перевірка валюти
    p3.currency = 'eur'
    assert abs(p3.price - 10.8) < 1e-8  # 12 usd -> eur
    p3.currency = 'usd'
    assert abs(p3.price - 12) < 1e-8
    try:
        p3.currency = 'uah'
    except ValueError:
        pass
    else:
        assert False, 'ValueError not raised for wrong currency'


if __name__ == "__main__":
    test_products()

# --- Висновок ---
#
# Сеттери/геттери (get/set): прості у реалізації, але менш зручні для користувача (неприродний синтаксис).
# @property: зручний, інтуїтивний, дозволяє перевірки та інкапсуляцію, рекомендований для більшості випадків.
# Дескриптори: потужні для повторного використання логіки, підходять для складних сценаріїв (наприклад, кілька класів, конвертація валют).
# У більшості випадків @property — найзручніший і найчитабельніший підхід для Python-коду.

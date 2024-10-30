"""
Домашнее задание №1
Функции и структуры данных
"""


def power_numbers(*numbers: int) -> list[int]:
    """
    функция, которая принимает N целых чисел,
    и возвращает список квадратов этих чисел
    >>> power_numbers(1, 2, 5, 7)
    [1, 4, 25, 49]
    """
    return [num ** 2 for num in numbers]


# filter types
ODD = "odd"
EVEN = "even"
PRIME = "prime"


def is_prime(num: int) -> bool:
    if num < 2:
        return False
    for denominator in range(2, int(num ** 0.5) + 1):
        if num % denominator == 0:
            return False
    return True


def filter_numbers(numbers: list[int], filter_types) -> str|list[int]:
    """
    функция, которая на вход принимает список из целых чисел,
    и возвращает только чётные/нечётные/простые числа
    (выбор производится передачей дополнительного аргумента)

    >>> filter_numbers([1, 2, 3], ODD)
    [1, 3]
    >>> filter_numbers([2, 3, 4, 5], EVEN)
    [2, 4]
    """
    if filter_types == ODD:
        return [num for num in numbers if num % 2 != 0]
    elif filter_types == EVEN:
        return [num for num in numbers if num % 2 == 0]
    elif filter_types == PRIME:
        return [num for num in filter(is_prime, numbers)]
    else:
        return "Wrong filter_types"


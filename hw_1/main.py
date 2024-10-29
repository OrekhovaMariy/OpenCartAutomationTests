"""
Домашнее задание №1
Функции и структуры данных
"""


def power_numbers(*num: int) -> list[int]:
    """
    функция, которая принимает N целых чисел,
    и возвращает список квадратов этих чисел
    >>> power_numbers(1, 2, 5, 7)
    [1, 4, 25, 49]
    """
    return [i ** 2 for i in num]


# filter types
ODD = "odd"
EVEN = "even"
PRIME = "prime"


def is_prime(num: int) -> bool:
    if num < 2:
        return False
    d = 2
    while d * d <= num and num % d != 0:
        d += 1
    return d * d > num


def filter_numbers(numbers: list[int], filter_types) -> list[int]:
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

    if filter_types == EVEN:
        return [num for num in numbers if num % 2 == 0]

    if filter_types == PRIME:
        return [num for num in numbers if is_prime(num)]

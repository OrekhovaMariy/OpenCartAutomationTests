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


print(power_numbers(1, 2, 5, 7) )


# filter types
ODD = "odd"
EVEN = "even"
PRIME = "prime"

def is_prime(num: int) -> bool:
    d = 2
    while d * d <= num and num % d != 0:
        d += 1
    return d * d > num


def is_even(num: int) -> bool:
    return num % 2 == 0


def is_odd(num: int) -> bool:
    return num % 2 != 0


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
        return [num for num in numbers if is_odd(num)]

    if filter_types == EVEN:
        return [num for num in numbers if is_even(num)]

    if filter_types == PRIME:
        return [num for num in numbers if is_prime(num)]


print(filter_numbers([1, 2, 3], ODD))
print(filter_numbers([2, 1, 3, 5, 4], EVEN))
print(filter_numbers([2, 1, 13, 7, 4], PRIME))

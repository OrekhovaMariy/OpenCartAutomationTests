"""
Модуль с исключениями:
- LowFuelError
- NotEnoughFuel
- CargoOverload
"""


# Отсутствует топливо
class LowFuelError(Exception):
    def __init__(self, message) -> None:
        super().__init__(message)


# Недостаточно топлива
class NotEnoughFuel(Exception):
    def __init__(self, message) -> None:
        super().__init__(message)


# Перегруз
class CargoOverload(Exception):
    def __init__(self, message) -> None:
        super().__init__(message)


"""
класс `Plane`, наследник `Vehicle`
"""
from hw_2 import exceptions
from hw_2.base import Vehicle


class Plane(Vehicle):

    def __init__(self, weight: int, started: bool, fuel: int , fuel_consumption: int, cargo:int, max_cargo: int) -> None:
        Vehicle.__init__(self, weight, started, fuel, fuel_consumption)
        self.cargo = cargo
        self.max_cargo = max_cargo

    # Загрузка груза
    def load_cargo(self, add_cargo: int):
        # подсчет того, какой вес будет на борту после дополнительной загрузки
        try:
            temp_cargo = self.cargo + add_cargo
        except TypeError:
            print("arg must be integer")
        else:
            # проверка, что вес не превышает максимально допустимый
            if temp_cargo <= self.max_cargo:
                self.cargo = temp_cargo
            else:
                message = f"cargo overload"
                raise exceptions.CargoOverload(message)

    # Выгрузка груза
    def remove_all_cargo(self) -> int:
        result = self.cargo
        self.cargo = 0
        return result


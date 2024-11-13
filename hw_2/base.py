"""
класс `Vehicle`
"""
from hw_2 import exceptions


class Vehicle:

    def __init__(self, weight: int = 0, started: bool = False, fuel: int = 0, fuel_consumption: int = 0):
        self.weight = weight
        self.started = started
        self.fuel = fuel
        self.fuel_consumption = fuel_consumption


    # Запуск двигателя транспортного средства
    def start(self):
        # проверка, что двигатель не запущен
        if self.started == True:
            raise ValueError
        # проверка наличия топлива
        if self.fuel > 0:
            self.started = True
        else:
            message = f"no fuel into the car"
            raise exceptions.LowFuelError(message)


    # Передвижение транспортного средства
    def move(self, dist: int = 0):
        # проверка, что двигатель запущен
        if self.started == False:
            raise ValueError
        # проверка, что все аргументы нужного типа и нет деления на 0
        # подсчет расстояния, на которое можно уехать с тем количеством топлива, которое в транспортном средстве
        try:
            distance = int(self.fuel/ self.fuel_consumption * 100)
            spend_fuel = int(dist * self.fuel_consumption / 100)
        except TypeError:
            print("arg must be integer")
        except ZeroDivisionError:
            print("fuel_consumption = 0")
        else:
            # проверка, что расстояние, на которое нужно проехать, не больше расстояния, на которое можно уехать с тем количеством топлива, что есть в транспортном средстве
            if dist <= distance:
                # изменение количества топлива в транспортном средстве
                self.fuel = self.fuel - spend_fuel
            else:
                message = f"fuel is not enaught"
                raise exceptions.NotEnoughFuel(message)




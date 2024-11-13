"""
класс `Vehicle`
"""
from hw_2 import exceptions


class Vehicle:

    def __init__(self, weight: int = 0, started: bool = False, fuel: int = 0, fuel_consumption: int = 0):
        self.__weight = weight
        self.started = started
        self.__fuel = fuel
        self.__fuel_consumption = fuel_consumption


    @property
    def weight(self):
        return self.__weight


    @weight.setter
    def weight(self, value):
        self.__weight = value


    @property
    def fuel(self):
        return self.__fuel


    @fuel.setter
    def fuel(self, value):
        self.__fuel = value


    @property
    def fuel_consumption(self):
        return self.__fuel_consumption


    @fuel_consumption.setter
    def fuel_consumption(self, value):
        self.__fuel_consumption = value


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
        # проверка, что все аргументы нужного типа
        try:
            # проверка, что топливо, которое необходимо для преодоления заданного расстояния, не больше количества топлива в транспортном средстве
            if int(dist * self.fuel_consumption / 100) <= self.fuel:
                # изменение количества топлива в транспортном средстве
                self.fuel = self.fuel - int(dist * self.fuel_consumption / 100)
            else:
                message = f"fuel is not enaught"
                raise exceptions.NotEnoughFuel(message)
        except TypeError:
            print("arg must be integer")




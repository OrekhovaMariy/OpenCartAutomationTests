"""
класс `Car`, наследник `Vehicle`
"""
from hw_2.base import Vehicle
from hw_2.engine import Engine


class Car(Vehicle):
    def __init__(self, weight: int, started: bool, fuel: int,
            fuel_consumption: int, engine: Engine) -> None:
        Vehicle.__init__(self, weight, started, fuel, fuel_consumption)
        self.engine = engine

    # Добавление двигателя в машину
    def set_engine(self, engine: Engine):
        self.engine = engine
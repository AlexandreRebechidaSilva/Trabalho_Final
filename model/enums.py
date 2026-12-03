from enum import Enum

class TipoComponente(Enum):
    POWER_PLANT = "Power Plant"
    COOLER = "Cooler"
    SHIELD = "Shield"
    RADAR = "Radar"
    MOTOR_DE_DOBRA = "Motor de Dobra"


class ClasseComponente(Enum):
    CIVIL = "Civil"
    MILITAR = "Militar"
    STEALTH = "Stealth"


class Fabricante(Enum):
    ARS = (1, 2, 1, 0)
    CC = (2, 0, 1, 1)
    IF = (2, 4, 1, 1)

    def __init__(self, bonus_escudo, bonus_armas, bonus_cooler, bonus_power_plant):
        self.__bonus_escudo = bonus_escudo
        self.__bonus_armas = bonus_armas
        self.__bonus_cooler = bonus_cooler
        self.__bonus_power_plant = bonus_power_plant

    @property
    def bonus_escudo(self):
        return self.__bonus_escudo

    @property
    def bonus_armas(self):
        return self.__bonus_armas

    @property
    def bonus_cooler(self):
        return self.__bonus_cooler

    @property
    def bonus_power_plant(self):
        return self.__bonus_power_plant


class TipoArma(Enum):
    ENERGIA = "Energia"
    BALISTICA = "Balística"
    INTERDICAO = "Interdição"


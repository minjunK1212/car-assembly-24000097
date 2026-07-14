from enum import Enum


class LabeledEnum(Enum):
    """Enum whose members carry a display label alongside their selection value."""

    def __new__(cls, value, label):
        obj = object.__new__(cls)
        obj._value_ = value
        obj.label = label
        return obj


class CarType(LabeledEnum):
    SEDAN = (1, "Sedan")
    SUV = (2, "SUV")
    TRUCK = (3, "Truck")


class EngineType(LabeledEnum):
    GM = (1, "GM")
    TOYOTA = (2, "TOYOTA")
    WIA = (3, "WIA")
    BROKEN = (4, "고장난 엔진")


class BrakeType(LabeledEnum):
    MANDO = (1, "Mando")
    CONTINENTAL = (2, "Continental")
    BOSCH = (3, "Bosch")


class SteeringType(LabeledEnum):
    BOSCH = (1, "Bosch")
    MOBIS = (2, "Mobis")

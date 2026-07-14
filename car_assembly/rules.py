from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Callable

from car_assembly.models import BrakeType, CarType, EngineType, SteeringType

if TYPE_CHECKING:
    from car_assembly.car import Car


@dataclass(frozen=True)
class CompatibilityRule:
    predicate: Callable[[Car], bool]
    message: str


RULES: list[CompatibilityRule] = [
    CompatibilityRule(
        predicate=lambda car: car.car_type == CarType.SEDAN and car.brake == BrakeType.CONTINENTAL,
        message="Sedan에는 Continental제동장치 사용 불가",
    ),
    CompatibilityRule(
        predicate=lambda car: car.car_type == CarType.SUV and car.engine == EngineType.TOYOTA,
        message="SUV에는 TOYOTA엔진 사용 불가",
    ),
    CompatibilityRule(
        predicate=lambda car: car.car_type == CarType.TRUCK and car.engine == EngineType.WIA,
        message="Truck에는 WIA엔진 사용 불가",
    ),
    CompatibilityRule(
        predicate=lambda car: car.car_type == CarType.TRUCK and car.brake == BrakeType.MANDO,
        message="Truck에는 Mando제동장치 사용 불가",
    ),
    CompatibilityRule(
        predicate=lambda car: car.brake == BrakeType.BOSCH and car.steering != SteeringType.BOSCH,
        message="Bosch제동장치에는 Bosch조향장치 이외 사용 불가",
    ),
]

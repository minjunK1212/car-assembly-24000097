import pytest

from car_assembly.car import Car
from car_assembly.models import BrakeType, CarType, EngineType, SteeringType


def make_car(car_type, engine, brake, steering):
    car = Car()
    car.car_type = car_type
    car.engine = engine
    car.brake = brake
    car.steering = steering
    return car


@pytest.mark.parametrize(
    "car_type,engine,brake,steering,expected_message",
    [
        (CarType.SEDAN, EngineType.GM, BrakeType.CONTINENTAL, SteeringType.MOBIS,
         "Sedan에는 Continental제동장치 사용 불가"),
        (CarType.SUV, EngineType.TOYOTA, BrakeType.MANDO, SteeringType.MOBIS,
         "SUV에는 TOYOTA엔진 사용 불가"),
        (CarType.TRUCK, EngineType.WIA, BrakeType.CONTINENTAL, SteeringType.MOBIS,
         "Truck에는 WIA엔진 사용 불가"),
        (CarType.TRUCK, EngineType.GM, BrakeType.MANDO, SteeringType.MOBIS,
         "Truck에는 Mando제동장치 사용 불가"),
        (CarType.SEDAN, EngineType.GM, BrakeType.BOSCH, SteeringType.MOBIS,
         "Bosch제동장치에는 Bosch조향장치 이외 사용 불가"),
    ],
)
def test_violated_rule_is_reported(car_type, engine, brake, steering, expected_message):
    car = make_car(car_type, engine, brake, steering)
    assert expected_message in car.validate()


@pytest.mark.parametrize(
    "car_type,engine,brake,steering",
    [
        (CarType.SEDAN, EngineType.GM, BrakeType.MANDO, SteeringType.MOBIS),
        (CarType.SUV, EngineType.GM, BrakeType.CONTINENTAL, SteeringType.MOBIS),
        (CarType.TRUCK, EngineType.GM, BrakeType.CONTINENTAL, SteeringType.MOBIS),
        (CarType.SEDAN, EngineType.GM, BrakeType.BOSCH, SteeringType.BOSCH),
    ],
)
def test_compatible_combinations_have_no_violations(car_type, engine, brake, steering):
    car = make_car(car_type, engine, brake, steering)
    assert car.validate() == []

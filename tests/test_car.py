from car_assembly.car import Car
from car_assembly.models import BrakeType, CarType, EngineType, SteeringType


def build(car_type, engine, brake, steering):
    car = Car()
    car.select_car_type(car_type.value)
    car.select_engine(engine.value)
    car.select_brake(brake.value)
    car.select_steering(steering.value)
    return car


def test_select_car_type_message():
    car = Car()
    message = car.select_car_type(CarType.SEDAN.value)
    assert car.car_type is CarType.SEDAN
    assert message == "차량 타입으로 Sedan을 선택하셨습니다."


def test_run_reports_success_for_compatible_car():
    car = build(CarType.SEDAN, EngineType.GM, BrakeType.MANDO, SteeringType.MOBIS)
    result = car.run()
    assert "Car Type : Sedan" in result
    assert "자동차가 동작됩니다." in result


def test_run_reports_failure_for_incompatible_car():
    car = build(CarType.SEDAN, EngineType.GM, BrakeType.CONTINENTAL, SteeringType.MOBIS)
    assert car.run() == "자동차가 동작되지 않습니다"


def test_run_reports_broken_engine_when_otherwise_compatible():
    car = build(CarType.SEDAN, EngineType.BROKEN, BrakeType.MANDO, SteeringType.MOBIS)
    assert car.run() == "엔진이 고장나있습니다.\n자동차가 움직이지 않습니다."


def test_test_returns_pass_for_compatible_car():
    car = build(CarType.SEDAN, EngineType.GM, BrakeType.MANDO, SteeringType.MOBIS)
    assert car.test() == "PASS"


def test_test_returns_pass_even_with_broken_engine():
    car = build(CarType.SEDAN, EngineType.BROKEN, BrakeType.MANDO, SteeringType.MOBIS)
    assert car.test() == "PASS"


def test_test_returns_fail_with_reason_for_incompatible_car():
    car = build(CarType.TRUCK, EngineType.GM, BrakeType.MANDO, SteeringType.MOBIS)
    assert car.test() == "FAIL\nTruck에는 Mando제동장치 사용 불가"

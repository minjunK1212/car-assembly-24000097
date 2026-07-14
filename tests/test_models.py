from car_assembly.models import BrakeType, CarType, EngineType, SteeringType


def test_car_type_values_and_labels():
    assert CarType(1) is CarType.SEDAN
    assert CarType.SEDAN.label == "Sedan"
    assert CarType(2) is CarType.SUV
    assert CarType(3) is CarType.TRUCK


def test_engine_type_values_and_labels():
    assert EngineType(1) is EngineType.GM
    assert EngineType(2) is EngineType.TOYOTA
    assert EngineType(3) is EngineType.WIA
    assert EngineType(4) is EngineType.BROKEN
    assert EngineType.BROKEN.label == "고장난 엔진"


def test_brake_type_values_and_labels():
    assert BrakeType(1) is BrakeType.MANDO
    assert BrakeType(2) is BrakeType.CONTINENTAL
    assert BrakeType(3) is BrakeType.BOSCH


def test_steering_type_values_and_labels():
    assert SteeringType(1) is SteeringType.BOSCH
    assert SteeringType(2) is SteeringType.MOBIS

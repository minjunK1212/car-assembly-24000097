from car_assembly.models import BrakeType, CarType, EngineType, SteeringType
from car_assembly.rules import RULES


class Car:
    """Holds the parts selected during assembly and checks their compatibility."""

    def __init__(self):
        self.car_type: CarType | None = None
        self.engine: EngineType | None = None
        self.brake: BrakeType | None = None
        self.steering: SteeringType | None = None

    def select_car_type(self, value: int) -> str:
        self.car_type = CarType(value)
        return f"차량 타입으로 {self.car_type.label}을 선택하셨습니다."

    def select_engine(self, value: int) -> str:
        self.engine = EngineType(value)
        return f"{self.engine.label} 엔진을 선택하셨습니다."

    def select_brake(self, value: int) -> str:
        self.brake = BrakeType(value)
        return f"{self.brake.label} 제동장치를 선택하셨습니다."

    def select_steering(self, value: int) -> str:
        self.steering = SteeringType(value)
        return f"{self.steering.label} 조향장치를 선택하셨습니다."

    def validate(self) -> list[str]:
        """Return the messages of every compatibility rule this car violates."""
        return [rule.message for rule in RULES if rule.predicate(self)]

    def run(self) -> str:
        violations = self.validate()
        if violations:
            return "자동차가 동작되지 않습니다"
        if self.engine == EngineType.BROKEN:
            return "엔진이 고장나있습니다.\n자동차가 움직이지 않습니다."

        lines = [
            f"Car Type : {self.car_type.label}",
            f"Engine   : {self.engine.label}",
            f"Brake    : {self.brake.label}",
            f"Steering : {self.steering.label}",
            "자동차가 동작됩니다.",
        ]
        return "\n".join(lines)

    def test(self) -> str:
        violations = self.validate()
        if violations:
            return f"FAIL\n{violations[0]}"
        return "PASS"

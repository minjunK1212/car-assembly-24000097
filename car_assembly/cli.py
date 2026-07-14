import sys
import time
from dataclasses import dataclass
from typing import Callable

from car_assembly.car import Car
from car_assembly.models import BrakeType, CarType, EngineType, SteeringType

CLEAR_SCREEN = "\033[H\033[2J"

CAR_ASCII = """        ______________
       /|            |
  ____/_|_____________|____
 |                      O  |
 '-(@)----------------(@)--'
==============================="""


@dataclass(frozen=True)
class Step:
    name: str
    enum_cls: type
    question: str
    select: Callable[[Car, int], str]
    banner: str | None = None


STEPS = [
    Step(
        name="차량 타입",
        enum_cls=CarType,
        question="어떤 차량 타입을 선택할까요?",
        select=Car.select_car_type,
        banner=CAR_ASCII,
    ),
    Step(
        name="엔진",
        enum_cls=EngineType,
        question="어떤 엔진을 탑재할까요?",
        select=Car.select_engine,
    ),
    Step(
        name="제동장치",
        enum_cls=BrakeType,
        question="어떤 제동장치를 선택할까요?",
        select=Car.select_brake,
    ),
    Step(
        name="조향장치",
        enum_cls=SteeringType,
        question="어떤 조향장치를 선택할까요?",
        select=Car.select_steering,
    ),
]

RESULT_STEP = len(STEPS)


def delay(ms: int) -> None:
    time.sleep(ms / 1000.0)


def clear() -> None:
    sys.stdout.write(CLEAR_SCREEN)
    sys.stdout.flush()


def show_menu(step: int) -> None:
    clear()
    if step < RESULT_STEP:
        current = STEPS[step]
        if current.banner:
            print(current.banner)
        print(current.question)
        if step > 0:
            print("0. 뒤로가기")
        for member in current.enum_cls:
            print(f"{member.value}. {member.label}")
    else:
        print("멋진 차량이 완성되었습니다.")
        print("0. 처음 화면으로 돌아가기")
        print("1. RUN")
        print("2. Test")
    print("===============================")


def valid_values(step: int) -> set[int]:
    if step < RESULT_STEP:
        allowed = {member.value for member in STEPS[step].enum_cls}
    else:
        allowed = {1, 2}
    if step > 0:
        allowed.add(0)
    return allowed


def is_valid_range(step: int, ans: int) -> bool:
    if ans in valid_values(step):
        return True
    if step < RESULT_STEP:
        print(f"ERROR :: {STEPS[step].name}은 올바른 범위에서 선택 가능")
    else:
        print("ERROR :: Run 또는 Test 중 하나를 선택 필요")
    return False


def main() -> None:
    step = 0
    car = Car()
    while True:
        show_menu(step)
        buf = input("INPUT > ").strip()

        if buf == "exit":
            print("바이바이")
            break

        try:
            ans = int(buf)
        except ValueError:
            print("ERROR :: 숫자만 입력 가능")
            delay(800)
            continue

        if not is_valid_range(step, ans):
            delay(800)
            continue

        if ans == 0:
            if step == RESULT_STEP:
                step = 0
            elif step > 0:
                step -= 1
            continue

        if step < RESULT_STEP:
            print(STEPS[step].select(car, ans))
            delay(800)
            step += 1
        elif ans == 1:
            print(car.run())
            delay(2000)
        elif ans == 2:
            print("Test...")
            delay(1500)
            print(car.test())
            delay(2000)


if __name__ == "__main__":
    main()

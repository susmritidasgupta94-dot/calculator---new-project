"""Interactive CLI calculator with safe arithmetic and error handling."""

from typing import Callable


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS: dict[str, tuple[str, Callable[[float, float], float]]] = {
    "+": ("Addition", add),
    "-": ("Subtraction", subtract),
    "*": ("Multiplication", multiply),
    "/": ("Division", divide),
}


def calculate(num1: float, operator: str, num2: float) -> float:
    if operator not in OPERATIONS:
        raise ValueError(f"Unsupported operator: '{operator}'. Choose from +, -, *, /.")
    _, func = OPERATIONS[operator]
    return func(num1, num2)


def run_cli() -> None:
    print("Python Calculator (type 'q' at any prompt to quit)")
    while True:
        first_input = input("\nEnter first number: ").strip()
        if first_input.lower() == "q":
            break

        op_input = input("Enter operator (+, -, *, /): ").strip()
        if op_input.lower() == "q":
            break

        second_input = input("Enter second number: ").strip()
        if second_input.lower() == "q":
            break

        try:
            num1 = float(first_input)
            num2 = float(second_input)
            result = calculate(num1, op_input, num2)
            print(f"Result: {result:g}")
        except ValueError as exc:
            print(f"Input error: {exc}")
        except ZeroDivisionError as exc:
            print(f"Math error: {exc}")

    print("Goodbye.")


if __name__ == "__main__":
    run_cli()
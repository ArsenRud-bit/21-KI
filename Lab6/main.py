from decorator import round_result


@round_result
def divide(a: float, b: float) -> float:
    return a / b


@round_result
def circle_area(radius: float) -> float:
    return 3.14159265 * radius * radius


if __name__ == "__main__":
    print(divide(10, 3))       # 3.33
    print(circle_area(2.5))    # 19.63
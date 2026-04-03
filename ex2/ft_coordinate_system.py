import math


def calculate_distance(point1: tuple[int, int, int],
                       point2: tuple[int, int, int]) -> float:
    """
    point1(x1, y2, z3), point2(x2, y2, z3)として、
    √((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)を返す。
    三平方の定理を用いたユークリッド距離の計算。
    返り値はfloat
    """
    x = point2[0] - point1[0]
    y = point2[1] - point1[1]
    z = point2[2] - point1[2]
    return math.sqrt(x**2 + y**2 + z**2)


def parse_coordinates(coord_str: str) -> tuple[int, int, int]:
    """
    tupleの中身"x, y, z"を.splitで["x", "y", "z"]の文字列に変換。
    splitの返り値はリスト。
    """
    parse = coord_str.split(',')
    x, y, z = parse
    return (int(x), int(y), int(z))


def main() -> None:
    """
    計算用デモ関数
    """
    print("=== Game Coordinate System ===\n")

    point1 = (0, 0, 0)
    point2 = (10, 20, 5)
    ret1 = f"{calculate_distance(point1, point2):.2f}"
    print(f"Position created: {point2}")
    print(f"Distance between {point1} and {point2}: {ret1}\n")

    coord_str = "3,4,0"
    point3 = parse_coordinates(coord_str)
    ret2 = f"{calculate_distance(point1, point3):.1f}"
    print(f'Parsing coordinates: "{coord_str}"')
    print(f"Parsed position: {point3}")
    print(f"Distance between {point1} and {point3}: {ret2}\n")

    invalid_str = "abc,def,ghi"
    print(f'Parsing invalid coordinates: "{invalid_str}"')
    try:
        parse_coordinates(invalid_str)
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {type(e).__name__}, Args: {e.args}\n")

    print("Unpacking demonstration:")
    try:
        x, y, z = point3
        print(f"Player at x={x}, y={y}, z={z}")
        print(f"coordinates: X={x}, Y={y}, Z={z}")
    except ValueError as e:
        print(f'Error parsing coordinates: "{e}"')


if __name__ == "__main__":
    main()

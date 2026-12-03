from pathlib import Path

INPUT_PATH = Path(__file__).parent / 'input.txt'


def get_distance_dict() -> dict[tuple[str, str], int]:
    waypoints = 'roygbv'
    distances = {}

    for i, wi in enumerate(waypoints):
        for j, wj in enumerate(waypoints):
            distances[wi, wj] = (0 if i < j else 6) + j - i

    return distances


def parse_data(input_path: Path) -> str:
    return input_path.read_text().strip()


def part_one(input_path: Path) -> int:
    """Return the answer to part one."""
    program = parse_data(input_path)
    distances = get_distance_dict()
    total_distance = 0
    cur = 'r'
    for waypoint in program:
        total_distance += distances[cur, waypoint]
        cur = waypoint
    return total_distance


def part_two(input_path: Path) -> int:
    """Return the answer to part two."""
    program = parse_data(input_path)
    distances = get_distance_dict()

    sorted_program = sorted(program, key='rvbgyo'.find)

    total_distance = 0
    cur = 'r'
    for waypoint in sorted_program:
        total_distance += distances[cur, waypoint]
        cur = waypoint
    return total_distance
    return 0


def main() -> None:
    print(f'Part 1: {part_one(INPUT_PATH)}')
    print(f'Part 2: {part_two(INPUT_PATH)}')


if __name__ == '__main__':
    main()

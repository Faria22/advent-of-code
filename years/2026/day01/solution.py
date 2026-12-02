from collections import Counter
from math import prod
from pathlib import Path

INPUT_PATH = Path(__file__).parent / 'input.txt'


def parse_data(input_path: Path) -> list[int]:
    return [int(x) for x in input_path.read_text().strip().split('\n')]


def part_one(input_path: Path) -> int:
    """Return the answer to part one."""
    ids = parse_data(input_path)
    top_three = Counter(ids).most_common(3)
    return prod(top[0] for top in top_three)


def part_two(input_path: Path) -> int:
    """Return the answer to part two."""
    ids = parse_data(input_path)
    bottom_three = Counter(ids).most_common()[-3:]
    return prod(top[0] for top in bottom_three)


def main() -> None:
    print(f'Part 1: {part_one(INPUT_PATH)}')
    print(f'Part 2: {part_two(INPUT_PATH)}')


if __name__ == '__main__':
    main()

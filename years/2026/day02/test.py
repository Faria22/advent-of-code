# ruff: file-ignore[magic-value-comparison]
from pathlib import Path

from solution import part_one, part_two

DIR = Path(__file__).parent


def test_part_one_with_sample_input() -> None:
    assert part_one(DIR / 'sample_input1.txt') == 16
    assert part_one(DIR / 'sample_input2.txt') == 11
    assert part_one(DIR / 'sample_input3.txt') == 30
    assert part_one(DIR / 'sample_input4.txt') == 35


def test_part_two_with_sample_input() -> None:
    assert part_two(DIR / 'sample_input5.txt') == 32
    assert part_two(DIR / 'sample_input6.txt') == 33
    assert part_two(DIR / 'sample_input7.txt') == 55
    assert part_two(DIR / 'sample_input8.txt') == 103

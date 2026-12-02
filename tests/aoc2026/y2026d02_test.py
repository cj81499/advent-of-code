import pytest

import aoc_cj.aoc2026.day02 as d


@pytest.mark.parametrize(
    ("given", "expected"),
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_part_1(given: str, expected: int) -> None:
    assert d.part_1(given) == expected


@pytest.mark.parametrize(
    ("given", "expected"),
    (
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ),
)
def test_part_2(given: str, expected: int) -> None:
    assert d.part_2(given) == expected

import aoc_cj.aoc2026.day05 as d

EXAMPLE_INPUT = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def test_part_1() -> None:
    assert d.part_1(EXAMPLE_INPUT) == 4268


def test_part_2() -> None:
    assert d.part_2(EXAMPLE_INPUT) == 35332647

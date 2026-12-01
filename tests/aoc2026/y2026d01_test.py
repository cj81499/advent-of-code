import aoc_cj.aoc2026.day01 as d

EXAMPLE_INPUT = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip("\n")


def test_part_1() -> None:
    assert d.part_1(EXAMPLE_INPUT) == 186276


def test_part_2() -> None:
    assert d.part_2(EXAMPLE_INPUT) == 193050

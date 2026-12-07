import aoc_cj.aoc2026.day07 as d

EXAMPLE_INPUT = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".strip("\n")


def test_part_1() -> None:
    assert d.part_1(EXAMPLE_INPUT) == "10185,13797"

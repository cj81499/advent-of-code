import pytest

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


# === part_2 examples from https://www.reddit.com/r/adventofcode/s/DMimcirNQe ===
def test_part_2_1() -> None:
    given = """
A is at 0,0
A is between SHOVEL and X
SHOVEL is 10,10 from X
""".strip("\n")
    assert d.part_2(given) == "-5,-5"


@pytest.mark.parametrize(
    ("ch", "expected"),
    [
        ("A", "0,0"),
        ("B", "-6,0"),
        ("C", "6,0"),
        ("D", "2,0"),
        ("E", "10,0"),
    ],
)
def test_part_2_2(ch: str, expected: str) -> None:
    given = """
A is at 0,0
D is at 2,0
A is between B and C
D is between B and E
C is between D and E
""".strip("\n")
    assert d.part_2(given, pos_of=ch) == expected


def test_part_2_3() -> None:
    given = """
A is at 0,0
A is between B and F
C is +1,+1 from B
D is between C and E
E is +1,+1 from F
""".strip("\n")
    assert d.part_2(given, pos_of="D") == "1,1"

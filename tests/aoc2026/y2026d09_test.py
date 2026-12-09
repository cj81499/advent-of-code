import pytest

import aoc_cj.aoc2026.day09 as d

EXAMPLE_INPUT_1 = """
...#..
......
F...F.
L..7..
......
...#..
""".strip("\n")

EXAMPLE_INPUT_1_POST_DEDUCE = """
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
""".strip("\n")

EXAMPLE_INPUT_2 = """
F-7
|#|
L-J
""".strip("\n")

EXAMPLE_INPUT_3 = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""".strip("\n")

EXAMPLE_INPUT_3_POST_DEDUCE = """
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
""".strip("\n")


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        (EXAMPLE_INPUT_1, EXAMPLE_INPUT_1_POST_DEDUCE),
        (EXAMPLE_INPUT_3, EXAMPLE_INPUT_3_POST_DEDUCE),
    ],
)
def test_deduce_shapes(given: str, expected: str) -> None:
    deduced = d.deduce_shapes(given)
    print(deduced)
    assert deduced == expected


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        (EXAMPLE_INPUT_2, 50104),
        (EXAMPLE_INPUT_3, 1853455),
    ],
)
def test_part_1(given: str, expected: int) -> None:
    assert d.part_1(given) == expected


# def test_part_2() -> None:
#     assert d.part_2(EXAMPLE_INPUT) is None

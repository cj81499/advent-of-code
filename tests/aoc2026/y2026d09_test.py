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

EXAMPLE_INPUT_1_FULLY_REPAIRED = """
F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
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

EXAMPLE_INPUT_3_FULLY_REPAIRED = """
F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J
""".strip("\n")


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        (EXAMPLE_INPUT_1, EXAMPLE_INPUT_1_POST_DEDUCE),
        (EXAMPLE_INPUT_3, EXAMPLE_INPUT_3_POST_DEDUCE),
    ],
)
def test_deduce(given: str, expected: str) -> None:
    deduced = d.deduce(d.txt_to_grid(given))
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


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        (EXAMPLE_INPUT_1, EXAMPLE_INPUT_1_FULLY_REPAIRED),
        (EXAMPLE_INPUT_3, EXAMPLE_INPUT_3_FULLY_REPAIRED),
    ],
)
def test_fully_repair(given: str, expected: str) -> None:
    repaired = d.fully_repair(d.txt_to_grid(given))
    print(repaired)
    print("========================")
    print(expected)
    assert repaired == expected


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        (EXAMPLE_INPUT_1, 662985),
        (EXAMPLE_INPUT_3, 2663193),
    ],
)
def test_part_2(given: str, expected: int) -> None:
    assert d.part_2(given) == expected

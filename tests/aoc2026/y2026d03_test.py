import pytest

import aoc_cj.aoc2026.day03 as d

EXAMPLE_1 = """\
#...#
.....
.....
.....
#...#
""".rstrip("\n")


EXAMPLE_2 = """\
.#..#
.....
.....
.#..#
.....
""".rstrip("\n")


EXAMPLE_3 = """\
.....
.....
.##..
.##..
.....
""".rstrip("\n")


EXAMPLE_4 = """\
#.###
.##.#
##.##
.#.#.
.##.#
""".rstrip("\n")


EXAMPLE_5 = """\
#..#
.##.
.##.
#..#
""".rstrip("\n")


EXAMPLE_6 = """\
#...#
.....
..#.#
.....
#.#.#
""".rstrip("\n")


EXAMPLE_7 = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""".rstrip("\n")


EXAMPLE_8 = """\
.##..
.##.#
.....
#.##.
..##.
""".rstrip("\n")


EXAMPLE_9 = """\
#.#.#
.....
#.#.#
.....
#.#.#
""".rstrip("\n")


EXAMPLE_10 = """\
#####
#####
#####
#####
#####
""".rstrip("\n")


@pytest.mark.parametrize(
    ("given", "expected"),
    (
        (EXAMPLE_1, 1),
        (EXAMPLE_2, 1),
        (EXAMPLE_3, 1),
        (EXAMPLE_4, 1),
        (EXAMPLE_5, 2),
        (EXAMPLE_6, 2),
        (EXAMPLE_7, 2),
        (EXAMPLE_8, 2),
        (EXAMPLE_9, 5),
        (EXAMPLE_10, 30),
    ),
)
def test_part_1(given: str, expected: int) -> None:
    assert d.part_1(given) == expected


EXAMPLE_11 = """\
#...#
.....
.....
.....
#...#
""".rstrip("\n")


EXAMPLE_12 = """\
.#...
....#
.....
#....
...#.
""".rstrip("\n")


EXAMPLE_13 = """\
..#..
.....
#...#
.....
..#..
""".rstrip("\n")


EXAMPLE_14 = """\
....#..
.......
#......
.......
......#
.......
..#....
""".rstrip("\n")


EXAMPLE_15 = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""".rstrip("\n")


EXAMPLE_16 = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""".rstrip("\n")


EXAMPLE_17 = """\
#.###
.##.#
##.##
.#.#.
.##.#
""".rstrip("\n")


EXAMPLE_18 = """\
#######
#######
#######
#######
#######
#######
#######
""".rstrip("\n")


@pytest.mark.parametrize(
    ("given", "expected"),
    (
        (EXAMPLE_11, 1),
        (EXAMPLE_12, 1),
        (EXAMPLE_13, 1),
        (EXAMPLE_14, 1),
        (EXAMPLE_15, 6),
        (EXAMPLE_16, 6),
        (EXAMPLE_17, 5),
        (EXAMPLE_18, 196),
    ),
)
def test_part_2(given: str, expected: int) -> None:
    assert d.part_2(given) == expected

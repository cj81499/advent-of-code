import aoc_cj.aoc2026.day06 as d

EXAMPLE_INPUT = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip("\n")


def test_part_1() -> None:
    assert d.part_1(EXAMPLE_INPUT) == 6


def test_part_2() -> None:
    assert (
        d.part_2(
            EXAMPLE_INPUT,
            required_coords={1: (11, 20), 2: (10, 22), 3: (12, 20)},
            target=7,
        )
        == "12,22"
    )

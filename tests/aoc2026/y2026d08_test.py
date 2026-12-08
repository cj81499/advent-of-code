import pytest

import aoc_cj.aoc2026.day08 as d

EXAMPLE_INPUT = """
Seed: abcde
Password start: 60
Password length: 8
""".strip("\n")


def test_part_1() -> None:
    assert d.part_1(EXAMPLE_INPUT) == "dceacbed"


@pytest.mark.xfail(reason="not implemented")
def test_part_2() -> None:
    assert d.part_2(EXAMPLE_INPUT) == "edebcaac"

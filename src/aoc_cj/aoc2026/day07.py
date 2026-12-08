from collections import defaultdict
from collections.abc import Mapping
from collections.abc import Set as AbstractSet
from typing import Literal, Self, assert_never

import z3  # type: ignore[import-untyped]

from aoc_cj import util

type Point = tuple[int, int]

type LocationInstruction = AtLocation | BetweenLocation | RelativeLocation
type AtLocation = tuple[Literal["at"], Point]
type BetweenLocation = tuple[Literal["between"], str, str]
type RelativeLocation = tuple[Literal["relative"], Point, str]


class LocationFinder:
    def __init__(self, location_instructions: Mapping[str, AbstractSet[LocationInstruction]]) -> None:
        self._location_instructions = {k: frozenset(v) for k, v in location_instructions.items()}

    @classmethod
    def parse(cls, txt: str) -> Self:
        location_instructions = defaultdict[str, set[LocationInstruction]](set)
        for line in txt.splitlines():
            name, _sep, description = line.partition(" is ")
            if description.startswith("at "):
                x, y = util.ints(description.removeprefix("at "))
                location_instructions[name].add(("at", (x, y)))
            elif description.startswith("between "):
                first, _sep, second = description.removeprefix("between ").partition(" and ")
                location_instructions[name].add(("between", first, second))
            else:
                first, _sep, second = description.partition(" from ")
                x, y = util.ints(first)
                location_instructions[name].add(("relative", (x, y), second))
        return cls(location_instructions)

    def find(self, key: str) -> Point:
        instructions = self._location_instructions[key]
        for ins in instructions:
            match ins:
                case ("at", p):
                    return p
                case ("relative", delta, other):
                    x, y = self.find(other)
                    dx, dy = delta
                    return x + dx, y + dy
                case ("between", first, second):
                    x1, y1 = self.find(first)
                    x2, y2 = self.find(second)
                    return (x1 + x2) // 2, (y1 + y2) // 2
            assert_never(instructions)
        assert False, "unreachable"


def part_1(txt: str) -> str:
    lf = LocationFinder.parse(txt)
    x, y = lf.find("SHOVEL")
    return f"{x},{y}"


type Z3Point = tuple[z3.Real, z3.Real]  # type: ignore[no-any-unimported]


def part_2(txt: str, *, pos_of: str = "X") -> str:
    s = z3.Solver()
    points: dict[str, Z3Point] = {}

    def get_point(name: str) -> Z3Point:
        return points.setdefault(name, (z3.Real(f"{name}_x"), z3.Real(f"{name}_y")))

    for line in txt.splitlines():
        name, _sep, description = line.partition(" is ")
        point = get_point(name)
        if description.startswith("at "):
            x, y = util.ints(description.removeprefix("at "))
            s.add(
                point[0] == x,
                point[1] == y,
            )
        elif description.startswith("between "):
            first, _sep, second = description.removeprefix("between ").partition(" and ")
            first_point = get_point(first)
            second_point = get_point(second)
            s.add(
                second_point[0] - point[0] == point[0] - first_point[0],
                second_point[1] - point[1] == point[1] - first_point[1],
            )
        else:
            delta, _sep, other = description.partition(" from ")
            dx, dy = util.ints(delta)
            other_point = get_point(other)
            s.add(
                point[0] == other_point[0] + dx,
                point[1] == other_point[1] + dy,
            )

    assert s.check() == z3.sat
    model = s.model()

    soln = get_point(pos_of)
    x = model[soln[0]]
    y = model[soln[1]]
    return f"{x},{y}"


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

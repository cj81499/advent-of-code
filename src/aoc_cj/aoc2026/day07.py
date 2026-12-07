from collections import defaultdict
from collections.abc import Mapping
from collections.abc import Set as AbstractSet
from typing import Literal, Self, assert_never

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
                # location_instructions[second].add(("relative", (-x, -y), name))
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


def part_2(txt: str) -> str:
    raise NotImplementedError()
    # NOTE: sometimes we need to solve "backwards". eg:
    # we need to find position C. all we know about C is that A is between B and C.
    # if we know where A and B are, we can find C.
    # the "delta" between A and B must be the same as the "delta" between A and C.
    # similar applies to "relative" location instructions
    # NOTE: for part 1, we could solve by "working back" from SHOVEL.
    # that doesn't seem to work here. Maybe we need to solve "forwards" (from
    # what we know until X is solved), rather than trying to work backwards.
    lf = LocationFinder.parse(txt)
    x, y = lf.find("X")
    return f"{x},{y}"


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

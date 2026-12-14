import contextlib
import enum
from collections.abc import Mapping

import more_itertools as mi

type Grid = Mapping[complex, Tile]


class Tile(enum.StrEnum):
    OBSTRUCTION = "#"
    DAMAGED = "."
    VERTICAL = "|"
    HORIZONTAL = "-"
    CORNER_BELOW_RIGHT = "F"
    CORNER_BELOW_LEFT = "7"
    CORNER_ABOVE_RIGHT = "L"
    CORNER_ABOVE_LEFT = "J"

    def must_connect_to_tile_above(self) -> bool:
        return self in (Tile.VERTICAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_ABOVE_RIGHT)

    def must_connect_to_tile_below(self) -> bool:
        return self in (Tile.VERTICAL, Tile.CORNER_BELOW_LEFT, Tile.CORNER_BELOW_RIGHT)

    def must_connect_to_tile_left(self) -> bool:
        return self in (Tile.HORIZONTAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_BELOW_LEFT)

    def must_connect_to_tile_right(self) -> bool:
        return self in (Tile.HORIZONTAL, Tile.CORNER_ABOVE_RIGHT, Tile.CORNER_BELOW_RIGHT)

    def may_connect_with_tile_above(self) -> bool:
        return self == Tile.DAMAGED or self.must_connect_to_tile_above()

    def may_connect_with_tile_below(self) -> bool:
        return self == Tile.DAMAGED or self.must_connect_to_tile_below()

    def may_connect_with_tile_left(self) -> bool:
        return self == Tile.DAMAGED or self.must_connect_to_tile_left()

    def may_connect_with_tile_right(self) -> bool:
        return self == Tile.DAMAGED or self.must_connect_to_tile_right()


def deduce(grid: Grid) -> str:
    max_p = max(grid, key=lambda p: (p.real, p.imag))
    changes = {
        complex(0, 0): Tile.CORNER_BELOW_RIGHT,
        complex(max_p.real, 0): Tile.CORNER_BELOW_LEFT,
        complex(0, max_p.imag): Tile.CORNER_ABOVE_RIGHT,
        max_p: Tile.CORNER_ABOVE_LEFT,
    }

    grid = dict(grid)
    while changes:
        # apply the changes
        for p, t in changes.items():
            grid[p] = t

        # get next batch of changes
        new_changes = dict[complex, Tile]()
        for p in grid:
            if grid[p] == Tile.DAMAGED:
                possible_tiles = get_possible_tiles(grid, p)
                if len(possible_tiles) == 1:
                    new_changes[p] = mi.one(possible_tiles)

        changes = new_changes

    return grid_to_str(grid)


def grid_to_str(grid: Grid) -> str:
    max_p = max(grid, key=lambda p: (p.real, p.imag))
    return "\n".join(
        "".join(grid[complex(x, y)] for x in range(int(max_p.real) + 1)) for y in range(int(max_p.imag) + 1)
    )


def txt_to_grid(txt: str) -> Grid:
    return {complex(x, y): Tile(c) for y, line in enumerate(txt.splitlines()) for x, c in enumerate(line)}


def part_1(txt: str) -> int:
    return calculate_print_time(deduce(txt_to_grid(txt)))


def calculate_print_time(deduced: str) -> int:
    timing = {
        Tile.VERTICAL: 2,
        Tile.HORIZONTAL: 3,
        Tile.CORNER_BELOW_RIGHT: 5,
        Tile.CORNER_BELOW_LEFT: 7,
        Tile.CORNER_ABOVE_RIGHT: 11,
        Tile.CORNER_ABOVE_LEFT: 13,
    }
    print_time = 0
    for y, line in enumerate(deduced.splitlines()):
        for x, c in enumerate(line):
            t = Tile(c)
            pos_factor = 1 + y + (1000 * x)
            print_time += timing.get(t, 0) * pos_factor
    return print_time


class CouldNotRepairError(ValueError):
    pass


def fully_repair(grid: Grid) -> str:
    # raise NotImplementedError()
    # FIXME: I FULLY forgot about the "single loop" part of the problem while working on this impl.
    # oof.
    # IDEA: add a loop check after calling deduce. If we detect a loop, and the loop does not cover every
    # non-obstruction tile, raise a CouldNotRepairError
    # IDEA2: throw this whole thing away and try again somehow
    deduced = deduce(grid)

    # find the first damaged tile.
    p = next((p for p, t in grid.items() if t == Tile.DAMAGED), None)

    # no damaged tiles remain. fully repaired!
    if p is None:
        return deduced

    grid = dict(grid)
    # for each possible value that could be there, set it to that value and attempt to fully repair
    for t in get_possible_tiles(grid, p):
        grid[p] = t
        with contextlib.suppress(CouldNotRepairError):
            # if we found a working repair, return it
            return fully_repair(grid)

    # none of the repairs we tried worked
    raise CouldNotRepairError


def get_possible_tiles(grid: Grid, p: complex) -> set[Tile]:
    above = grid.get(p - 1j, Tile.OBSTRUCTION)
    below = grid.get(p + 1j, Tile.OBSTRUCTION)
    left = grid.get(p - 1, Tile.OBSTRUCTION)
    right = grid.get(p + 1, Tile.OBSTRUCTION)

    must_not_be = {Tile.OBSTRUCTION, Tile.DAMAGED}
    if above.must_connect_to_tile_below():
        must_not_be |= {Tile.HORIZONTAL, Tile.CORNER_BELOW_LEFT, Tile.CORNER_BELOW_RIGHT}
    if below.must_connect_to_tile_above():
        must_not_be |= {Tile.HORIZONTAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_ABOVE_RIGHT}
    if left.must_connect_to_tile_right():
        must_not_be |= {Tile.VERTICAL, Tile.CORNER_ABOVE_RIGHT, Tile.CORNER_BELOW_RIGHT}
    if right.must_connect_to_tile_left():
        must_not_be |= {Tile.VERTICAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_BELOW_LEFT}

    if not above.may_connect_with_tile_below():
        must_not_be |= {Tile.VERTICAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_ABOVE_RIGHT}
    if not below.may_connect_with_tile_above():
        must_not_be |= {Tile.VERTICAL, Tile.CORNER_BELOW_LEFT, Tile.CORNER_BELOW_RIGHT}
    if not left.may_connect_with_tile_right():
        must_not_be |= {Tile.HORIZONTAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_BELOW_LEFT}
    if not right.may_connect_with_tile_left():
        must_not_be |= {Tile.HORIZONTAL, Tile.CORNER_ABOVE_RIGHT, Tile.CORNER_BELOW_RIGHT}

    return set(Tile) - must_not_be


def part_2(txt: str) -> int:
    return calculate_print_time(fully_repair(txt_to_grid(txt)))


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

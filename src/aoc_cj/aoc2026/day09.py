import enum


class Tile(enum.StrEnum):
    OBSTRUCTION = "#"
    DAMAGED = "."
    VERTICAL = "|"
    HORIZONTAL = "-"
    CORNER_BELOW_RIGHT = "F"
    CORNER_BELOW_LEFT = "7"
    CORNER_ABOVE_RIGHT = "L"
    CORNER_ABOVE_LEFT = "J"

    def can_connect_to_tile_above(self) -> bool:
        return self in (Tile.DAMAGED, Tile.VERTICAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_ABOVE_RIGHT)

    def can_connect_to_tile_below(self) -> bool:
        return self in (Tile.DAMAGED, Tile.VERTICAL, Tile.CORNER_BELOW_LEFT, Tile.CORNER_BELOW_RIGHT)

    def can_connect_to_tile_left(self) -> bool:
        return self in (Tile.DAMAGED, Tile.HORIZONTAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_BELOW_LEFT)

    def can_connect_to_tile_right(self) -> bool:
        return self in (Tile.DAMAGED, Tile.HORIZONTAL, Tile.CORNER_ABOVE_RIGHT, Tile.CORNER_BELOW_RIGHT)


def deduce_shapes(txt: str) -> str:
    grid = {complex(x, y): Tile(c) for y, line in enumerate(txt.splitlines()) for x, c in enumerate(line)}
    max_p = max(grid, key=lambda p: (p.real, p.imag))
    changes = {
        complex(0, 0): Tile.CORNER_BELOW_RIGHT,
        complex(max_p.real, 0): Tile.CORNER_BELOW_LEFT,
        complex(0, max_p.imag): Tile.CORNER_ABOVE_RIGHT,
        max_p: Tile.CORNER_ABOVE_LEFT,
    }

    while changes:
        # apply the changes
        for p, t in changes.items():
            # print(p, t)
            grid[p] = t

        # get next batch of changes
        new_changes = dict[complex, Tile]()
        for p in grid:
            val = grid[p]
            if val == Tile.DAMAGED:
                above = grid.get(p - 1j, Tile.OBSTRUCTION)
                below = grid.get(p + 1j, Tile.OBSTRUCTION)
                left = grid.get(p - 1, Tile.OBSTRUCTION)
                right = grid.get(p + 1, Tile.OBSTRUCTION)

                must_connect_to_above = above in (Tile.VERTICAL, Tile.CORNER_BELOW_LEFT, Tile.CORNER_BELOW_RIGHT)
                must_connect_to_below = below in (Tile.VERTICAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_ABOVE_RIGHT)
                must_connect_to_left = left in (Tile.HORIZONTAL, Tile.CORNER_ABOVE_RIGHT, Tile.CORNER_BELOW_RIGHT)
                must_connect_to_right = right in (Tile.HORIZONTAL, Tile.CORNER_ABOVE_LEFT, Tile.CORNER_BELOW_LEFT)

                must_connect_to = (
                    must_connect_to_above,
                    must_connect_to_below,
                    must_connect_to_left,
                    must_connect_to_right,
                )
                new_tile = {
                    (True, True, False, False): Tile.VERTICAL,
                    (True, False, True, False): Tile.CORNER_ABOVE_LEFT,
                    (True, False, False, True): Tile.CORNER_ABOVE_RIGHT,
                    (False, True, True, False): Tile.CORNER_BELOW_LEFT,
                    (False, True, False, True): Tile.CORNER_BELOW_RIGHT,
                    (False, False, True, True): Tile.HORIZONTAL,
                }.get(must_connect_to)
                if new_tile:
                    # print(p, above, below, left, right, new_tile)
                    new_changes[p] = new_tile
                else:
                    cannot_connect_to_above = above in (
                        Tile.OBSTRUCTION,
                        Tile.HORIZONTAL,
                        Tile.CORNER_ABOVE_LEFT,
                        Tile.CORNER_ABOVE_RIGHT,
                    )
                    cannot_connect_to_below = below in (
                        Tile.OBSTRUCTION,
                        Tile.HORIZONTAL,
                        Tile.CORNER_BELOW_LEFT,
                        Tile.CORNER_BELOW_RIGHT,
                    )

                    cannot_connect_to_left = left in (
                        Tile.OBSTRUCTION,
                        Tile.VERTICAL,
                        Tile.CORNER_ABOVE_LEFT,
                        Tile.CORNER_BELOW_LEFT,
                    )
                    cannot_connect_to_right = right in (
                        Tile.OBSTRUCTION,
                        Tile.VERTICAL,
                        Tile.CORNER_ABOVE_RIGHT,
                        Tile.CORNER_BELOW_RIGHT,
                    )

                    cannot_connect_to = (
                        cannot_connect_to_above,
                        cannot_connect_to_below,
                        cannot_connect_to_left,
                        cannot_connect_to_right,
                    )
                    new_tile = {
                        (True, True, False, False): Tile.HORIZONTAL,
                        (True, False, True, False): Tile.CORNER_BELOW_RIGHT,
                        (True, False, False, True): Tile.CORNER_BELOW_LEFT,
                        (False, True, True, False): Tile.CORNER_ABOVE_RIGHT,
                        (False, True, False, True): Tile.CORNER_ABOVE_LEFT,
                        (False, False, True, True): Tile.VERTICAL,
                    }.get(cannot_connect_to)
                    if new_tile:
                        new_changes[p] = new_tile

        changes = new_changes

    rows = []
    for y in range(int(max_p.imag) + 1):
        row = []
        for x in range(int(max_p.real) + 1):
            row.append(grid[complex(x, y)])
        rows.append("".join(row))
    return "\n".join(rows)


def part_1(txt: str) -> int:
    deduced = deduce_shapes(txt)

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


def part_2(txt: str) -> int:
    raise NotImplementedError()


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

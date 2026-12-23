import enum
import math

from aoc_cj import util


class Tile(enum.StrEnum):
    PATH = "."
    CRYSTAL = "#"
    ROBOT = "@"
    SHELTER = "S"


def bfs(grid: dict[complex, Tile], start: complex) -> dict[complex, int]:
    d = {start: 0}
    q = util.PriorityQueue[complex]()
    q.push(0, start)
    while q:
        p, dist = q.pop_with_priority()
        new_dist = dist + 1
        for adj_p in util.adj_4(p):
            if adj_p not in d and grid.get(adj_p, Tile.CRYSTAL) != Tile.CRYSTAL:
                d.setdefault(adj_p, new_dist)
                q.push(new_dist, adj_p)
    return d


def instructions_required_to_place_robots_in_shelters(region: str) -> int:
    g = {complex(x, y): Tile(c) for y, line in enumerate(region.splitlines()) for x, c in enumerate(line)}

    shelters = {p for p, c in g.items() if c == Tile.SHELTER}
    robots = {p for p, c in g.items() if c == Tile.ROBOT}

    s = 0
    for r in robots:
        distances = bfs(g, r)
        s += min(d for s in shelters if (d := distances.get(s)) is not None)
    return s


def part_1(txt: str) -> int:
    regions = txt.split("\n\n")
    return math.prod(instructions_required_to_place_robots_in_shelters(r) for r in regions)


def part_2(txt: str) -> int:
    raise NotImplementedError()


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

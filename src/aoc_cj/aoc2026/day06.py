import itertools
from collections import defaultdict
from collections.abc import Mapping

import more_itertools as mi
import numpy as np

type Connections = Mapping[int, set[int]]
type Point = tuple[int, int]


def parse(txt: str) -> Connections:
    connections = defaultdict[int, set[int]](set)
    for line in txt.splitlines():
        light, _sep, wires = line.partition("-")
        light = int(light)
        for w in wires.split(","):
            w = int(w)
            connections[light].add(w)
            connections[w].add(light)
    return connections


def build_grid(connections: Connections) -> Mapping[Point, int]:
    # algorithm idea:
    # - start with a corner ("A" in the diagram). corners have only 2 edges
    # - fill outwards from there
    #
    # ABDF
    # BCEG
    # DEG
    # FG
    corner = mi.first(k for k, v in connections.items() if len(v) == 2)
    grid = {(0, 0): corner}
    unplaced = set(connections) - {corner}

    def try_find_value_at_p(p: Point) -> int | None:
        x, y = p
        left = grid.get((x - 1, y))
        below = grid.get((x, y - 1))
        required_match = 1 if x == 0 or y == 0 else 2
        for light in unplaced:
            conns = connections[light]
            match = 0
            if left in conns:
                match += 1
            if below in conns:
                match += 1
            if match == required_match:
                return light
        return None

    for i in itertools.count():
        if len(grid) == len(connections):
            break
        positions = itertools.chain(
            ((x, i - x) for x in range(1, i)),
            ((0, i), (i, 0)),
        )
        # refactor idea: for each unplaced light, find all positions where it could be placed
        # if a light has exactly one place where it could go, place it there
        for p in positions:
            val = try_find_value_at_p(p)
            if val is not None:
                grid[p] = val
                unplaced.remove(val)
    return grid


def part_1(txt: str) -> int:
    connections = parse(txt)
    grid = build_grid(connections)
    max_d = max(max(x, y) for x, y in grid)
    middle = (max_d // 2, max_d // 2)
    return grid[middle]


def part_2(
    txt: str,
    *,
    required_coords: Mapping[int, Point] = {1: (47, 30), 2: (29, 59), 3: (56, 35)},
    target: int = 2026,
) -> str:
    connections = parse(txt)
    positions_to_lights = build_grid(connections)

    lights_to_positions = {v: k for k, v in positions_to_lights.items()}
    pos_of_required = {k: (lights_to_positions[k], v) for k, v in required_coords.items()}

    # set up a system of equations and solve
    first, second, third = mi.take(3, pos_of_required.items())

    # for solving x values
    a = np.array(
        [
            [1, first[1][0][0], first[1][0][1]],
            [1, second[1][0][0], second[1][0][1]],
            [1, third[1][0][0], third[1][0][1]],
        ]
    )
    b = np.array([first[1][1][0], second[1][1][0], third[1][1][0]])
    soln_x = np.linalg.solve(a, b)
    assert np.allclose(np.dot(a, soln_x), b)

    # for solving y values
    a = np.array(
        [
            [1, first[1][0][0], first[1][0][1]],
            [1, second[1][0][0], second[1][0][1]],
            [1, third[1][0][0], third[1][0][1]],
        ]
    )
    b = np.array([first[1][1][1], second[1][1][1], third[1][1][1]])
    soln_y = np.linalg.solve(a, b)
    assert np.allclose(np.dot(a, soln_y), b)

    real_pos_of_target = lights_to_positions[target]
    x = int(np.linalg.matmul(soln_x, [1, real_pos_of_target[0], real_pos_of_target[1]]))
    y = int(np.linalg.matmul(soln_y, [1, real_pos_of_target[0], real_pos_of_target[1]]))
    return f"{x},{y}"


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

import itertools

Point = tuple[int, int]


def part_1(txt: str) -> int:
    trees = {(x, y) for y, line in enumerate(txt.splitlines()) for x, c in enumerate(line) if c == "#"}

    max_x = max(x for x, _y in trees)

    found = 0
    for t1 in trees:
        x1, y1 = t1
        for x2 in range(x1 + 1, max_x + 1):
            if (x2, y1) in trees:
                y2 = y1 + (x2 - x1)
                if (x1, y2) in trees and (x2, y2) in trees:
                    found += 1
    return found


def part_2(txt: str) -> int:
    trees = {(x, y) for y, line in enumerate(txt.splitlines()) for x, c in enumerate(line) if c == "#"}

    found = set[tuple[Point, ...]]()
    for t1, t2 in itertools.combinations(trees, 2):
        x1, y1 = t1
        x2, y2 = t2

        dx = x2 - x1
        dy = y2 - y1

        t3 = x2 - dy, y2 + dx
        t4 = x1 - dy, y1 + dx

        if t3 in trees and t4 in trees:
            found.add(tuple(sorted((t1, t2, t3, t4))))

    return len(found)


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

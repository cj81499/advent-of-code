import collections
import heapq
import math


def part_1(txt: str) -> int:
    c = collections.Counter(map(int, txt.splitlines()))
    return math.prod(n for n, _qty in c.most_common(3))


def part_2(txt: str) -> int:
    c = collections.Counter(map(int, txt.splitlines()))
    return math.prod(heapq.nsmallest(3, c, key=lambda k: c[k]))


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

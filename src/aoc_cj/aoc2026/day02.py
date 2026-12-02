import collections

WAYPOINT_PATTERN = "roygbv"


def distance(start_pos: int, end_at: str) -> int:
    i = start_pos % len(WAYPOINT_PATTERN)
    j = WAYPOINT_PATTERN.index(end_at)
    if j > i:
        return j - i
    return len(WAYPOINT_PATTERN) - i + j


def part_1(txt: str) -> int:
    pos = 0
    for c in txt:
        pos += distance(pos, c)
    return pos


def part_2(txt: str) -> int:
    counts = collections.Counter(txt)
    pos = 0
    while counts:
        delta, chosen_waypoint = max((distance(pos, k), k) for k in counts)
        # Waypoints of the same color are always consecutive in a rearranged
        # program. Rather than calculate each step, we can "consume" all
        # waypoints of a color at once.
        # Move distance of `delta` once (from previous color to selected color).
        # Then, move from <COLOR> to <COLOR> (always a distance of 6) for each
        # remaining <COLOR> waypoint.
        remaining_waypoints_of_color = counts.pop(chosen_waypoint) - 1
        pos += delta + 6 * remaining_waypoints_of_color
    return pos


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

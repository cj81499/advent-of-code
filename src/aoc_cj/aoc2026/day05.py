from collections.abc import Generator


def press(value: int, button: str) -> int:
    assert button[0] == "["
    assert button[-1] == "]"
    middle = button[1:-1]

    if middle == "oct":
        return int(format(value, "o"))
    if middle == "bksp":
        return value // 10
    if middle.startswith("*"):
        return value * int(middle[1:])
    if middle.startswith("/"):
        return value // int(middle[1:])
    if middle[1:3] == "->":
        return int(str(value).replace(middle[0], middle[3]))
    if len(middle) == 1:
        return value * 10 + int(middle)

    assert False, f"unhandled {middle=}"


def explore(seen: set[int], buttons: list[str]) -> Generator[int]:
    for display in seen:
        for button in buttons:
            yield press(display, button)


def part_1(txt: str) -> int:
    buttons = txt.split(" ")
    seen = {0}
    for _ in range(3):  # stop after 3 button presses
        new = set(explore(seen, buttons))
        seen |= new
    return sum(seen)


def part_2(txt: str) -> int:
    buttons = txt.split(" ")
    seen = {0}
    growing = True
    while growing:  # stop when the list of values we can reach stops growing
        new = set(d for d in explore(seen, buttons) if d <= 9999)
        prev_len = len(seen)
        seen |= new
        growing = len(seen) > prev_len
    return sum(seen)


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

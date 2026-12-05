import itertools


def press(value: int, button: str) -> int:
    assert button[0] == "["
    assert button[-1] == "]"
    middle = button[1:-1]

    if middle == "oct":
        return int(format(value, "o"))
    elif middle == "bksp":
        return value // 10
    elif middle.startswith("*"):
        return value * int(middle[1:])
    elif middle.startswith("/"):
        return value // int(middle[1:])
    elif middle[1:3] == "->":
        return int(str(value).replace(middle[0], middle[3]))
    elif len(middle) == 1:
        return value * 10 + int(middle)

    assert False, f"unhandled {middle=}"


def part_1(txt: str) -> int:

    buttons = txt.split(" ")
    seen = {0}
    for button_presses in itertools.product(*itertools.repeat(buttons, 3)):
        d = 0
        for button in button_presses:
            d = press(d, button)
            seen.add(d)
    return sum(seen)


def part_2(txt: str) -> int:
    buttons = txt.split(" ")
    seen = {0}
    new = {0}
    while new:
        new_new = set[int]()
        for display in new:
            for b in buttons:
                display_after_press = press(display, b)
                if display_after_press <= 9999 and display_after_press not in seen:
                    new_new.add(display_after_press)
        new = new_new
        seen |= new
    return sum(seen)


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

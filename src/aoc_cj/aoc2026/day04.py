import itertools

COLORS = "roygbv"


def match(barcode: str, instructions: tuple[str, ...]) -> bool:
    for i, c in enumerate(barcode):
        if c != "?":
            if c != instructions[i % len(instructions)]:
                return False
    return True


def part_1(txt: str) -> int:
    res = 0
    for barcode in txt.splitlines():
        val = get_min_instructions(barcode)
        res += val
    return res


def get_min_instructions(barcode: str) -> int:
    for length in range(1, len(barcode)):
        for instructions in itertools.product(*itertools.repeat(COLORS, length)):
            m = match(barcode, instructions)
            if m:
                return len(instructions)
    return len(barcode)


def part_2(txt: str) -> int:
    barcode = txt.replace("\n", "")
    for l in range(1, len(txt)):
        if build_l(barcode, l):
            return l
    return len(txt)


def build_l(barcode: str, l: int) -> str | None:
    instructions = ["?"] * l
    for i, c in enumerate(barcode):
        if c != "?":
            idx = i % len(instructions)
            if instructions[idx] == "?":
                instructions[idx] = c
            if instructions[idx] != c:
                return None
    return "".join(instructions)


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

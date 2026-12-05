import more_itertools

COLORS = "roygbv"


def part_1(txt: str) -> int:
    return sum(get_min_instructions(barcode) for barcode in txt.splitlines())


def part_2(txt: str) -> int:
    return get_min_instructions(txt.replace("\n", ""))


def get_min_instructions(barcode: str) -> int:
    max_l = len(barcode) + 1
    return more_itertools.first(l for l in range(1, max_l) if can_generate_instructions_of_length(barcode, l))


def can_generate_instructions_of_length(barcode: str, length: int) -> bool:
    instructions = ["?"] * length
    for i, ch in enumerate(barcode):
        # if the character within the barcode can be anything, we don't need to check anything else
        if ch != "?":
            idx = i % len(instructions)
            # if the instruction is unset, set it to the required character
            if instructions[idx] == "?":
                instructions[idx] = ch
            # if the instruction doesn't match the character, we failed to generate instructions
            if instructions[idx] != ch:
                return False
    # we made it all the way through the barcode without failing!
    return True


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

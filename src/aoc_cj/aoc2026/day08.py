def part_1(txt: str) -> str:
    seed, start, length = txt.splitlines()
    seed = seed.removeprefix("Seed: ")
    start = int(start.removeprefix("Password start: "))
    length = int(length.removeprefix("Password length: "))

    i = 0
    while len(seed) < start + length:
        sub = seed[i : 2 * i + 1][::-1]
        seed += sub
        i += 1
        print(sub, seed)

    return seed[start - 1 : start + length - 1]


def part_2(txt: str) -> str:
    raise NotImplementedError()


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

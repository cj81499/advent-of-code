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

    return seed[start - 1 : start + length - 1]


def part_2(txt: str) -> str:
    seed, start, length = txt.splitlines()
    seed = seed.removeprefix("Seed: ")
    start = int(start.removeprefix("Password start: "))
    length = int(length.removeprefix("Password length: "))

    start += 100000000000000

    def char_at(idx: int) -> str:
        while idx > len(seed):
            idx -= len(seed)
            c = round((2 * idx) ** 0.5)
            idx = c * (c + 1) // 2 - idx + c
        return seed[idx - 1]

    return "".join(char_at(start + n) for n in range(length))


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

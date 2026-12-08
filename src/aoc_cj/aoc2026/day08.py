import contextlib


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
    seed, start, length = txt.splitlines()
    seed = seed.removeprefix("Seed: ")
    start = int(start.removeprefix("Password start: "))
    length = int(length.removeprefix("Password length: "))
    start += 100000000000000

    # goal: find character at start, start + 1, start + 2, ..., start + length
    def char_at(idx: int) -> str:
        with contextlib.suppress(IndexError):
            return seed[idx]
        total_length = len(seed)
        chunk_size = 1
        while total_length - 1 + chunk_size < idx:
            total_length += chunk_size
            chunk_size += 1
        idx_within_chunk = idx - total_length

        N = chunk_size - 1

        return char_at(2 * N - idx_within_chunk)

    chars = [char_at(n) for n in range(start - 1, start - 1 + length)]

    return "".join(chars)


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

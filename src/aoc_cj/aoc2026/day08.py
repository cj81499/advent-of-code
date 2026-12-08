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

    return seed[start - 1 : start + length - 1]


def part_2(txt: str) -> str:
    seed, start, length = txt.splitlines()
    seed = seed.removeprefix("Seed: ")
    start = int(start.removeprefix("Password start: "))
    length = int(length.removeprefix("Password length: "))

    start += 100000000000000

    def char_at(idx: int) -> str:
        with contextlib.suppress(IndexError):
            return seed[idx]

        total_length = len(seed)
        chunk_size = 1
        while total_length + chunk_size <= idx:
            total_length += chunk_size
            chunk_size += 1

        # chunk 1's values are @ indices: (0)
        # chunk 2's values are @ indices (2, 1)
        # chunk 3's values are @ indices (6, 5, 6, 3)
        # chunk 4's values are @ indices (8, 7, 6, 5, 4)
        # ...
        # chunk N's values are @ indices (2*N, 2*N - 1, ..., N+1, N)
        idx_within_chunk = idx - total_length
        end_of_chunk_idx = 2 * (chunk_size - 1)
        return char_at(end_of_chunk_idx - idx_within_chunk)

    return "".join(char_at(n) for n in range(start - 1, start - 1 + length))


if __name__ == "__main__":
    import aocd

    print(f"part_1: {part_1(aocd.data)}")
    print(f"part_2: {part_2(aocd.data)}")

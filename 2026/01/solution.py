from collections import Counter
import math

def part1(data: str) -> int:
    lines = data.strip().split("\n")
    counts = Counter([int(line) for line in lines])
    return math.prod(count[0] for count in counts.most_common(3))


def part2(data: str) -> int:
    lines = data.strip().split("\n")
    counts = Counter([int(line) for line in lines]).most_common()[::-1]
    return math.prod(count[0] for count in counts[0:3])


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

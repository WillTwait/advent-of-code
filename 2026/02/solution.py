path_prim = 'roygbv'

def part1(data: str) -> int:
    steps = 0
    path = path_prim * len(data)

    for ins in data:
        next_i = path.find(ins, steps + 1)
        steps += next_i - steps  

    return steps

def get_ideal_path(ins: str) -> str:
    ideal_ins = ''
    for letter in path_prim[0] + path_prim[:0:-1]:
        count = ins.count(letter)
        if count > 0:
            ideal_ins += letter * count
    return ideal_ins

def part2(data: str) -> int:
    return part1(get_ideal_path(data))


if __name__ == "__main__":
    with open("input.txt") as f:
        data = f.read()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

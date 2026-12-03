import time

from lib import load_input


def solve(data):
    # return part_one(data.splitlines())
    return part_two(data.splitlines())


def part_one(data):
    return sum(
        data[y][x] == '#' and
        data[y + i][x] == '#' and
        data[y][x + i] == '#' and
        data[y + i][x + i] == '#'
        for x in range(len(data[0]) - 1)
        for y in range(len(data) - 1)
        for i in range(1, min(len(data[0]) - x, len(data) - y))
    )


def part_two(data):
    return sum(
        data[y][x] == '#' and
        data[y + dy][x + dx] == '#' and
        data[y + dx + dy][x + dx - dy] == '#' and
        data[y + dx][x - dy] == '#'
        for x in range(len(data[0]) - 1)
        for y in range(len(data) - 1)
        for dy in range(min(len(data) - y, x + 1))
        for dx in range(1, min(len(data[0]) - x, len(data) - y - dy))
    )


if __name__ == '__main__':
    print(solve(load_input('small3')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

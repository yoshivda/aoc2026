from collections import Counter
import math
import time

from lib import load_input


def solve(data):
    # return part_one(int(x) for x in data.splitlines())
    return part_two(int(x) for x in data.splitlines())


def part_one(data):
    return math.prod([t[0] for t in Counter(data).most_common(3)])


def part_two(data):
    return math.prod([t[0] for t in sorted(Counter(data).items(), key=lambda t: t[1])[:3]])


if __name__ == '__main__':
    print(solve(load_input('small')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

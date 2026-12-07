import time
from collections import defaultdict

from lib import load_input


def solve(data):
    return part_one(data.splitlines())
    # return part_two(data.splitlines())


def part_one(data):
    neighbours = defaultdict(set)
    for line in data:
        a = int(line.split('-')[0])
        rest = map(int, line.split('-')[1].split(','))
        for r in rest:
            neighbours[r].add(a)
            neighbours[a].add(r)

    found = {k for k, v in neighbours.items() if len(v) == 2}
    todo = found.copy()
    while len(found) < len(neighbours.keys()) - 1:
        new_found = set()
        for t in todo:
            new_found |= neighbours[t]
        todo = new_found - found
        found |= new_found
    return next(iter(set(neighbours.keys()) - found))


def part_two(data):
    pass


if __name__ == '__main__':
    # print(solve(load_input('small')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

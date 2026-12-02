import time
from collections import Counter

from lib import load_input


pattern = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'

def solve(data):
    # return '\n'.join(line[:10] + ': ' + str(part_one(line)) for line in data.splitlines())
    return '\n'.join(line[:10] + ': ' + str(part_two(line)) for line in data.splitlines())


def part_one(data):
    i = 0
    dist = 0
    for c in data:
        while True:
            i = (i + 1) % len(pattern)
            dist += 1
            if pattern[i] == c:
                break
    return dist


def part_two(data):
    i = 0
    dist = 0
    options = Counter(data)
    for _ in range(len(data)):
        seen = set()
        while len(seen) < len(options.keys()):
            i = (i + 1) % len(pattern)
            dist += 1
            if pattern[i] in options.keys():
                seen.add(pattern[i])
        options[pattern[i]] -= 1
        if options[pattern[i]] == 0:
            options.pop(pattern[i])
    return dist


if __name__ == '__main__':
    # print(solve(load_input('small')))
    print(solve(load_input('small_pt2')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

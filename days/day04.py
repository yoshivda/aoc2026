import time

from lib import load_input


def solve(data):
    # return part_one(data.splitlines())
    return part_two(data.replace('\n', ''))


def part_one(data):
    res = 0
    for line in data:
        for i in range(1, len(line) + 1):
            if all(len(set(''.join(line[j::i]).replace('?', ''))) <= 1 for j in range(i)):
                res += i
                break
    return res


def part_two(line):
    for i in range(1, len(line) + 1):
        if all(len(set(''.join(line[j::i]).replace('?', ''))) <= 1 for j in range(i)):
            return i


if __name__ == '__main__':
    # print(solve(load_input('small')))
    print(solve(load_input('small2')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

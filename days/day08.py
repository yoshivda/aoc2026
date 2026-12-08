import time

from lib import load_input


def solve(data):
    # return part_one(data.splitlines())
    return part_two(data.splitlines())


def part_one(data):
    pwd = data[0].split()[1]
    start = int(data[1].split()[2])
    length = int(data[2].split()[2])

    i = 0
    while len(pwd) < start + length:
        i += 1
        pwd = pwd + pwd[2 * i - 2 : None if i == 1 else i - 2 : -1]
    return pwd[start - 1 : start - 1 + length]


def part_two(data):
    seed = data[0].split()[1]
    start = int(data[1].split()[2]) + 100000000000000
    length = int(data[2].split()[2])

    ind = dict()
    cur = 0
    add_len = 0
    while len(seed) + add_len < start + length:
        cur += 1
        ind[(len(seed) + add_len + 1, len(seed) + add_len + cur)] = (2 * cur - 1, cur)
        add_len += cur

    def find_letter(n):
        target, origin = next((k, v) for k, v in ind.items() if k[0] <= n <= k[1])
        diff = n - target[0]
        origin_place = origin[0] - diff
        if origin_place <= len(seed):
            return seed[origin_place - 1]
        return find_letter(origin_place)

    return ''.join(find_letter(i) for i in range(start, start + length))


if __name__ == '__main__':
    print(solve(load_input('small')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

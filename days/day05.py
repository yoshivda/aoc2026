import re
import time
from functools import cache

from lib import load_input


def solve(data):
    # return part_one(data)
    return part_two(data)


def part_one(data):
    actions = data.strip().replace('[', '').replace(']', '').split(' ')

    def get_next_opts(v):
        res = set()
        for action in actions:
            if re.match(r'^\d+$', action):
                res.add(int(str(v) + action))
            elif m := re.match(r'\*(\d+)', action):
                res.add(v * int(m.group(1)))
            elif m := re.match(r'/(\d+)', action):
                res.add(v // int(m.group(1)))
            elif m := re.match(r'(\d+)->(\d+)', action):
                res.add(int(str(v).replace(m.group(1), m.group(2))))
            elif action == 'oct':
                res.add(int(oct(v)[2:]))
            elif action == 'bksp':
                res.add(v // 10)
        return res

    res = {0}
    for _ in range(3):
        new_res = set()
        for r in res:
            new_res |= get_next_opts(r)
        res |= new_res
    return sum(res)



def part_two(data):
    actions = data.strip().replace('[', '').replace(']', '').split(' ')

    def get_next_opts(v):
        res = set()
        for action in actions:
            if re.match(r'^\d+$', action):
                res.add(int(str(v) + action))
            elif m := re.match(r'\*(\d+)', action):
                res.add(v * int(m.group(1)))
            elif m := re.match(r'/(\d+)', action):
                res.add(v // int(m.group(1)))
            elif m := re.match(r'(\d+)->(\d+)', action):
                res.add(int(str(v).replace(m.group(1), m.group(2))))
            elif action == 'oct':
                res.add(int(oct(v)[2:]))
            elif action == 'bksp':
                res.add(v // 10)
        return set(filter(lambda x: x <= 9999, res))

    res = {0}
    while True:
        old_size = len(res)
        new_res = set()
        for r in res:
            new_res |= get_next_opts(r)
        res |= new_res
        if len(res) == old_size:
            return sum(res)


if __name__ == '__main__':
    print(solve(load_input('small')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

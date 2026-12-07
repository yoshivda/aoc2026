import re
import time

import numpy as np

from lib import load_input


def solve(data):
    # return part_one(data.splitlines())
    return part_two(data.splitlines())

def part_one(data):
    rules = dict()
    known = dict()
    for line in data:
        if m := re.match(r'([A-Z]+) is at (\d+),(\d+)', line):
            known[m.group(1)] = (int(m.group(2)), int(m.group(3)))
        elif m := re.match(r'([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)', line):
            rules[m.group(1)] = ('diff', m.group(4), int(m.group(2)), int(m.group(3)))
        elif m := re.match(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line):
            rules[m.group(1)] = ('between', m.group(2), m.group(3))

    todo = ['SHOVEL']
    while todo:
        n = todo[-1]
        if n in known:
            todo.pop()
        else:
            if rules[n][0] == 'diff':
                if rules[n][1] in known:
                    x, y = known[rules[n][1]]
                    known[n] = (x + rules[n][2], y + rules[n][3])
                    todo.pop()
                else:
                    todo.append(rules[n][1])
            elif rules[n][0] == 'between':
                if rules[n][1] in known and rules[n][2] in known:
                    known[n] = ((known[rules[n][1]][0] + known[rules[n][2]][0]) // 2), (known[rules[n][1]][1] + known[rules[n][2]][1]) // 2
                else:
                    todo.append(rules[n][1])
                    todo.append(rules[n][2])

    return f'{known["SHOVEL"][0]},{known["SHOVEL"][1]}'




def part_two(data):
    points = set()
    for line in data:
        if m := re.match(r'([A-Z]+) is at (\d+),(\d+)', line):
            points.add(m.group(1))
        elif m := re.match(r'([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)', line):
            points.add(m.group(1))
            points.add(m.group(4))
        elif m := re.match(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line):
            points.add(m.group(1))
            points.add(m.group(2))
            points.add(m.group(3))

    points_list = list(points)
    points_index = {p: i * 2 for i, p in enumerate(points_list)}
    n = len(points) * 2
    a = list()
    b = list()
    for line in data:
        if m := re.match(r'([A-Z]+) is at (\d+),(\d+)', line):
            tmp_x = np.zeros(n)
            tmp_x[points_index[m.group(1)]] = 1
            a.append(tmp_x)
            b.append(int(m.group(2)))

            tmp_y = np.zeros(n)
            tmp_y[points_index[m.group(1)] + 1] = 1
            a.append(tmp_y)
            b.append(int(m.group(3)))
        elif m := re.match(r'([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)', line):
            tmp_x = np.zeros(n)
            tmp_x[points_index[m.group(4)]] = -1
            tmp_x[points_index[m.group(1)]] = 1
            a.append(tmp_x)
            b.append(int(m.group(2)))

            tmp_y = np.zeros(n)
            tmp_y[points_index[m.group(4)] + 1] = -1
            tmp_y[points_index[m.group(1)] + 1] = 1
            a.append(tmp_y)
            b.append(int(m.group(3)))
        elif m := re.match(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line):
            tmp_x = np.zeros(n)
            tmp_x[points_index[m.group(1)]] = 2
            tmp_x[points_index[m.group(2)]] = -1
            tmp_x[points_index[m.group(3)]] = -1
            a.append(tmp_x)
            b.append(0)

            tmp_y = np.zeros(n)
            tmp_y[points_index[m.group(1)] + 1] = 2
            tmp_y[points_index[m.group(2)] + 1] = -1
            tmp_y[points_index[m.group(3)] + 1] = -1
            a.append(tmp_y)
            b.append(0)

    sol = np.linalg.lstsq(np.array(a), np.array(b))[0]
    return f'{round(sol[points_index["X"]])},{round(sol[points_index["X"] + 1])}'

if __name__ == '__main__':
    # print(solve(load_input('small')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

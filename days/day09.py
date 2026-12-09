import time

from lib import load_input


def solve(data):
    return part_one(data.splitlines())
    # return part_two(data.splitlines())


def part_one(data):
    grid = {(x, y): c for y in range(len(data)) for x, c in enumerate(data[y])}

    changed = True
    while changed:
        print('Iter')
        changed = False
        for y in range(len(data)):
            for x in range(len(data[0])):
                print(grid[(x, y)], end='')
            print()
        for y in range(len(data)):
            for x in range(len(data[0])):
                if grid[(x, y)] != '.':
                    continue
                print(x, y)
                up = y > 0 and grid[(x, y - 1)] in '|F7'
                down = y < len(data) - 1 and grid[(x, y + 1)] in '|LJ'
                left = x > 0 and grid[(x - 1, y)] in '-LF'
                right = x < len(data[0]) - 1 and grid[(x + 1, y)] in '-7J'
                if sum([up, down, left, right]) < 2:
                    up = y > 0 and grid[(x, y - 1)] in '.|F7'
                    down = y < len(data) - 1 and grid[(x, y + 1)] in '.|LJ'
                    left = x > 0 and grid[(x - 1, y)] in '.-FL'
                    right = x < len(data[0]) - 1 and grid[(x + 1, y)] in '.-J7'
                if sum([up, down, left, right]) == 2:
                    changed = True
                    if up and down:
                        print('|')
                        grid[(x, y)] = '|'
                    elif left and right:
                        print('-')
                        grid[(x, y)] = '-'
                    if left and up:
                        print('J')
                        grid[(x, y)] = 'J'
                    elif up and right:
                        print('L')
                        grid[(x, y)] = 'L'
                    elif right and down:
                        print('F')
                        grid[(x, y)] = 'F'
                    elif down and left:
                        print('7')
                        grid[(x, y)] = '7'

    costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    res = 0
    for (x, y), c in grid.items():
        res += costs[c] * (1 + x * 1000 + y) if c not in '.#' else 0
    return res


def part_two(data):
    pass


if __name__ == '__main__':
    # print(solve(load_input('small')))
    # print(solve(load_input('med')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

import heapq
import time
from collections import deque

from lib import load_input


def solve(data):
    # return part_one(data.split('\n\n'))
    return part_two(data.split('\n\n'))


def part_one(data):
    total = 1

    def find_shelter_from(grid, x, y):
        seen = set()
        q = deque([(x, y, 0)])
        while q:
            x, y, d = q.popleft()
            seen.add((x, y))
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if 0 <= x + dx < len(grid[0]) and 0 <= y + dy < len(grid) and (x + dx, y + dy) not in seen and grid[y + dy][x + dx] != '#':
                    if grid[y + dy][x + dx] == 'S':
                        return d + 1
                    q.append((x + dx, y + dy, d + 1))
        return -1

    for chunk in data:
        grid = chunk.splitlines()
        res = 0
        robots = [(x, y) for x in range(len(grid[0])) for y in range(len(grid)) if grid[y][x] == '@']
        for robot in robots:
            res += find_shelter_from(grid, *robot)
        total *= res
    return total


def part_two(data):

    def find_robot_from(grid, x, y):
        seen = dict()
        q = deque([(x, y, 0)])
        while q:
            x, y, d = q.popleft()
            seen[(x, y)] = d
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if 0 <= x + dx < len(grid[0]) and 0 <= y + dy < len(grid) and (x + dx, y + dy) not in seen and grid[y + dy][x + dx] != '#':
                    q.append((x + dx, y + dy, d + 1))
        return seen

    total = 1
    for chunk in data:
        grid = chunk.splitlines()
        robots = [(x, y) for x in range(len(grid[0])) for y in range(len(grid)) if grid[y][x] == '@']
        shelters = [(x, y) for x in range(len(grid[0])) for y in range(len(grid)) if grid[y][x] == 'S']
        dist_to_end = dict()
        for shelter in shelters:
            dist_to_end |= find_robot_from(grid, *shelter)

        pq = [(max(dist_to_end[robot] for robot in robots), 0, [robot for robot in robots])]
        seen = set()
        open = dict()

        while pq:
            _, d, cur_robots = heapq.heappop(pq)
            if all(grid[robot[1]][robot[0]] == 'S' for robot in cur_robots):
                total *= d
                break
            seen.add(tuple(cur_robots))
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                new_robots = [(x + dx, y + dy) if (x + dx, y + dy) in dist_to_end else (x, y) for x, y in cur_robots]
                if tuple(new_robots) not in seen and (tuple(new_robots) not in open or open[tuple(new_robots)] > d + 1):
                    open[tuple(new_robots)] = d + 1
                    heapq.heappush(pq, (d + 1 + max(dist_to_end[robot] for robot in new_robots), d + 1, new_robots))

    return total


if __name__ == '__main__':
    print(solve(load_input('small')))
    start = time.time()
    print(solve(load_input()))
    print(time.time() - start)

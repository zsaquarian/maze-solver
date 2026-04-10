from abc import ABC, abstractmethod
from enum import Enum
from typing import List

from cell import Cell
from numpy import inf, random, sqrt


class Algorithms(Enum):
    BFS = 0
    EUCLIDEAN_DISTANCE = 1
    LEFT_WALL_FOLLOW = 2
    MANHATTAN_DISTANCE = 3
    NONE = 4
    RANDOM = 5
    RIGHT_WALL_FOLLOW = 6


class Algorithm(ABC):
    @abstractmethod
    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        pass


class NoneAlgorithm(Algorithm):
    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        return me


class RandomAlgorithm(Algorithm):
    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        return neighbors[random.randint(0, len(neighbors))]


class ManhattanAlgorithm(Algorithm):
    def calculate_manhattan(self, cell1: Cell, cell2: Cell):
        return (cell2.i - cell1.i) + (cell2.j - cell1.j)

    def index_with_randomness(self, list: List, val):
        if list.count(val) == 1:
            return list.index(val)
        else:
            potential_indexes = [i for i, x in enumerate(list) if x == val]
            return potential_indexes[random.randint(0, len(potential_indexes))]

    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        distances = []
        grid_len = len(grid)

        for neighbor in neighbors:
            distances.append(
                self.calculate_manhattan(neighbor, grid[grid_len - 1][grid_len - 1])
            )

        return neighbors[self.index_with_randomness(distances, min(distances))]


class EuclideanAlgorithm(Algorithm):
    def calculate_euclidean(self, cell1: Cell, cell2: Cell):
        return sqrt((cell2.i - cell1.i) ** 2 + (cell2.j - cell1.j) ** 2)

    def index_with_randomness(self, list: List, val):
        if list.count(val) == 1:
            return list.index(val)
        else:
            potential_indexes = [i for i, x in enumerate(list) if x == val]
            return potential_indexes[random.randint(0, len(potential_indexes))]

    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        distances = []
        grid_len = len(grid)

        for neighbor in neighbors:
            distances.append(
                self.calculate_euclidean(neighbor, grid[grid_len - 1][grid_len - 1])
            )

        return neighbors[self.index_with_randomness(distances, min(distances))]


class LeftWallFollow(Algorithm):
    def __init__(self):
        self.rotation = 3  # 0 - right, 1 - up, 2 - left, 3 - down

    def forward(self, i, j):
        if self.rotation == 0:
            return i + 1, j
        elif self.rotation == 1:
            return i, j - 1
        elif self.rotation == 2:
            return i - 1, j
        elif self.rotation == 3:
            return i, j + 1
        else:
            return i, j

    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        is_left_wall = False
        is_front_wall = False

        if self.rotation == 0:
            is_left_wall = me.j == 0 or grid[me.i][me.j - 1].lines[0]
            is_front_wall = me.i == len(grid) - 1 or me.lines[1]
        elif self.rotation == 1:
            is_left_wall = me.i == 0 or grid[me.i - 1][me.j].lines[1]
            is_front_wall = me.j == 0 or grid[me.i][me.j - 1].lines[0]
        elif self.rotation == 2:
            is_left_wall = me.j == len(grid) - 1 or me.lines[0]
            is_front_wall = me.i == 0 or grid[me.i - 1][me.j].lines[1]
        elif self.rotation == 3:
            is_left_wall = me.i == len(grid) - 1 or me.lines[1]
            is_front_wall = me.j == len(grid) - 1 or me.lines[0]

        if not is_left_wall:
            self.rotation = (self.rotation + 1) % 4

        if is_left_wall and is_front_wall:
            self.rotation = (self.rotation - 1) % 4
            return me

        forward = self.forward(me.i, me.j)

        return grid[forward[0]][forward[1]]


class RightWallFollow(Algorithm):
    def __init__(self):
        self.rotation = 3  # 0 - right, 1 - up, 2 - left, 3 - down

    def forward(self, i, j):
        if self.rotation == 0:
            return i + 1, j
        elif self.rotation == 1:
            return i, j - 1
        elif self.rotation == 2:
            return i - 1, j
        elif self.rotation == 3:
            return i, j + 1
        else:
            return i, j

    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        is_right_wall = False
        is_front_wall = False

        if self.rotation == 0:
            is_right_wall = me.j == len(grid) - 1 or me.lines[0]
            is_front_wall = me.i == len(grid) - 1 or me.lines[1]
        elif self.rotation == 1:
            is_right_wall = me.i == len(grid) - 1 or me.lines[1]
            is_front_wall = me.j == 0 or grid[me.i][me.j - 1].lines[0]
        elif self.rotation == 2:
            is_right_wall = me.j == 0 or grid[me.i][me.j - 1].lines[0]
            is_front_wall = me.i == 0 or grid[me.i - 1][me.j].lines[1]
        elif self.rotation == 3:
            is_right_wall = me.i == 0 or grid[me.i - 1][me.j].lines[1]
            is_front_wall = me.j == len(grid) - 1 or me.lines[0]

        if not is_right_wall:
            self.rotation = (self.rotation - 1) % 4

        if is_right_wall and is_front_wall:
            self.rotation = (self.rotation + 1) % 4
            return me

        forward = self.forward(me.i, me.j)

        return grid[forward[0]][forward[1]]


class BFS(Algorithm):
    def __init__(self, grid, get_open_neighbors):
        self.finished_setup = False
        self.current = 1

    def setup(self, grid):
        self.grid = grid
        self.dist = []
        self.grid_len = len(grid)

        for i in range(self.grid_len):
            self.dist.append([inf for _ in range(self.grid_len)])

        self.dist[0][0] = 1

        self.make_step(1)

    def get_neighbors(self, cell_i, cell_j):
        neighbors = []
        for i in range(-1, 2):
            for j in range(-1, 2):
                act_i = cell_i + i
                act_j = cell_j + j
                if not i == 0 and not j == 0:
                    continue
                if (
                    0 <= act_i < len(self.grid)
                    and 0 <= act_j < len(self.grid[act_i])
                    and not self.grid[act_i][act_j] == self.grid[cell_i][cell_j]
                ):
                    neighbors.append(self.grid[act_i][act_j])
        return neighbors

    def get_open_neighbors(self, me):
        neighbors = self.get_neighbors(me.i, me.j)

        available = []
        left = [x for x in neighbors if x.i < me.i and x.j == me.j and not x.lines[1]]
        right = [x for x in neighbors if x.i > me.i and x.j == me.j and not me.lines[1]]
        up = [x for x in neighbors if x.i == me.i and x.j < me.j and not x.lines[0]]
        down = [x for x in neighbors if x.i == me.i and x.j > me.j and not me.lines[0]]

        if left:
            available.append(*left)
            # print('left')
        if right:
            available.append(*right)
            # print('right')
        if up:
            available.append(*up)
            # print('up')
        if down:
            available.append(*down)
            # print('down')

        return available

    def make_step(self, step_no):
        print(step_no)
        for i in range(self.grid_len):
            for j in range(self.grid_len):
                if self.dist[i][j] == step_no:
                    neighbors = self.get_open_neighbors(self.grid[i][j])
                    print(neighbors)

                    for neighbor in neighbors:
                        old_dist = self.dist[neighbor.i][neighbor.j]
                        new_dist = self.dist[i][j] + 1

                        self.dist[neighbor.i][neighbor.j] = min(old_dist, new_dist)
                        print(self.dist[neighbor.i][neighbor.j])

                    self.make_step(step_no + 1)
                    break
            break

    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        if not self.finished_setup:
            self.setup(grid)
            self.finished_setup = True
        print("\n".join(["\t".join([str(cell) for cell in row]) for row in self.dist]))
        for cell in neighbors:
            if self.dist[cell.i][cell.j] == self.current + 1:
                return cell

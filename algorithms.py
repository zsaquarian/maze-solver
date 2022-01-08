from abc import ABC, abstractmethod
from enum import Enum
from typing import List

from cell import Cell
from numpy import random, sqrt

class Algorithms(Enum):
    NONE = 0
    RANDOM = 1
    EUCLIDEAN_DISTANCE = 2
    MANHATTAN_DISTANCE = 3

class Algorithm(ABC):
    @abstractmethod
    def move(self, grid: List[List[Cell]], me: Cell, neighbors: List[Cell]):
        pass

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
            distances.append(self.calculate_manhattan(neighbor, grid[grid_len - 1][grid_len - 1]))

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
            distances.append(self.calculate_euclidean(neighbor, grid[grid_len - 1][grid_len - 1]))

        return neighbors[self.index_with_randomness(distances, min(distances))]



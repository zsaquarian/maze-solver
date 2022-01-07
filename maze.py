from cell import Cell
from numpy import random
import pygame

class Maze:
    def __init__(self, w, size):
        self.a = "a"
        self.w = w
        self.size = size

        self.setup()

    def setup(self):
        self.grid = [[Cell(j, i, self.w) for i in range(self.size)] for j in range(self.size)]
        self.visited = []
        self.current_cell = self.grid[0][0]
        self.current_cell.visited = True
        self.unvisited_cells = [row[:] for row in self.grid]
        self.unvisited_cells[self.current_cell.i].remove(self.current_cell)
        self.visited.append(self.current_cell)
        self.current_cell.current = True
        for c in self.unvisited_cells[self.current_cell.i]:
            self.unvisited_cells[self.current_cell.i].remove(c)
        self.maze_made = False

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

    def tick(self):
        if not self.maze_made:
            neighbors = self.get_neighbors(self.current_cell.i, self.current_cell.j)
            unvisited_neighbors = list(filter(lambda cell: not cell.visited, neighbors))
            if len(unvisited_neighbors) > 0:
                next_cell = unvisited_neighbors[random.randint(len(unvisited_neighbors))]
                if next_cell.i > self.current_cell.i:
                    self.current_cell.lines[1] = False
                elif next_cell.i < self.current_cell.i:
                    next_cell.lines[1] = False
                elif next_cell.j > self.current_cell.j:
                    self.current_cell.lines[0] = False
                elif next_cell.j < self.current_cell.j:
                    next_cell.lines[0] = False
                self.current_cell.current = False
                self.current_cell = next_cell
                self.current_cell.visited = True
                self.current_cell.current = True
                self.visited.append(self.current_cell)
                unvisited_neighbors.remove(self.current_cell)
            elif len(self.visited) > 0:
                self.current_cell.current = False
                self.current_cell = self.visited.pop()
                self.current_cell.current = True
            if self.current_cell == self.grid[0][0]:
                self.grid[self.size - 1][self.size - 1].lines[0] = False
                self.current_cell.current = False
                self.maze_made = True
                print("maze made")

    def draw(self):
        for arr in self.grid:
            for c in arr:
                c.draw(pygame.display.get_surface())

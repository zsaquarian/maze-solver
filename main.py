import pygame
from pygame.time import Clock
from cell import Cell
from button import Button
from prettytable import PrettyTable
from numpy import random

pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((700, 500))
pygame.display.set_caption("Maze Generator")
clock = Clock()
clock.tick(2)

size = 10
width, height = pygame.display.get_surface().get_size()
w = height / size
grid = [[Cell(j, i, w) for i in range(size)] for j in range(size)]

table = PrettyTable()
table.field_names = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

# for arr in grid:
#    arr2 = []
#    for c in arr:
#        arr2.append(c.num_str())
#    table.add_row(arr2)
# print(table)

visited = []
current_cell = grid[0][0]
current_cell.visited = True
unvisited_cells = [row[:] for row in grid]
unvisited_cells[current_cell.i].remove(current_cell)
visited.append(current_cell)
current_cell.current = True
for c in unvisited_cells[current_cell.i]:
    unvisited_cells[current_cell.i].remove(c)
maze_made = False

solving_alg = "No"
button = Button(550, 50, 100, 50, lambda: print("maze Made"))

def get_neighbors(cell_i, cell_j):
    neighbors = []
    for i in range(-1, 2):
        for j in range(-1, 2):
            act_i = cell_i + i
            act_j = cell_j + j
            if not i == 0 and not j == 0:
                continue
            if (
                0 <= act_i < len(grid)
                and 0 <= act_j < len(grid[act_i])
                and not grid[act_i][act_j] == grid[cell_i][cell_j]
            ):
                neighbors.append(grid[act_i][act_j])
    return neighbors


while True:
    for event in pygame.event.get():
        if maze_made:
            button.event_handler(event)
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        # if event.type == pygame.KEYDOWN:
        #     if event.key == pygame.K_RETURN:
        #         reset_board()

    if not maze_made:
        neighbors = get_neighbors(current_cell.i, current_cell.j)
        unvisited_neighbors = list(filter(lambda cell: not cell.visited, neighbors))
        # print(unvisitedNeighbors)
        if len(unvisited_neighbors) > 0:
            next_cell = unvisited_neighbors[random.randint(len(unvisited_neighbors))]
            if next_cell.i > current_cell.i:
                current_cell.lines[1] = False
            elif next_cell.i < current_cell.i:
                next_cell.lines[1] = False
            elif next_cell.j > current_cell.j:
                current_cell.lines[0] = False
            elif next_cell.j < current_cell.j:
                next_cell.lines[0] = False
            current_cell.current = False
            current_cell = next_cell
            current_cell.visited = True
            current_cell.current = True
            visited.append(current_cell)
            unvisited_neighbors.remove(current_cell)
        elif len(visited) > 0:
            current_cell.current = False
            current_cell = visited.pop()
            current_cell.current = True
        if current_cell == grid[0][0]:
            grid[size - 1][size - 1].lines[0] = False
            maze_made = True
            print("maze made")

    pygame.draw.line(pygame.display.get_surface(), (0, 0, 0), (0, 0), (width, 0), 2)
    pygame.draw.line(pygame.display.get_surface(), (0, 0, 0), (0, 0), (0, height), 2)
    pygame.draw.line(
        pygame.display.get_surface(), (0, 0, 0), (width, 0), (width, height), 2
    )
    pygame.draw.line(
        pygame.display.get_surface(), (0, 0, 0), (0, height), (width, height), 2
    )
    button.draw(pygame.display.get_surface())

    for arr in grid:
        for c in arr:
            c.draw(pygame.display.get_surface(), screen)
    pygame.display.update()
    pygame.time.delay(10)

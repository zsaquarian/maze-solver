import pygame
from constants import COLOR_CURRENT_CELL, COLOR_INACTIVE_CELL

class Cell:
    def __init__(self, i, j, w):
        self.i = i
        self.j = j
        self.w = w
        font = pygame.font.SysFont("Helvetica", 27)
        self.text = font.render(f"{self.i}, {self.j}", False, (0, 0, 0))
        self.color = (0, 0, 0)
        self.visited = False
        self.current = False
        self.lines = [True, True]  # 0 - down, 1 - right

    def draw(self, surface):
        x = self.i * self.w
        y = self.j * self.w

        if self.visited:
            self.color = COLOR_INACTIVE_CELL
        if self.current:
            self.color = COLOR_CURRENT_CELL
        pygame.draw.rect(surface, self.color, pygame.Rect(x, y, self.w, self.w))
        if self.lines[0]:
            pygame.draw.line(
                surface,
                (255, 255, 255),
                (x, y + self.w - 1),
                (x + self.w, y + self.w - 1),
                4,
            )
        if self.lines[1]:
            pygame.draw.line(
                surface,
                (255, 255, 255),
                (x + self.w - 1, y),
                (x + self.w - 1, y + self.w),
                4,
            )
        # screen.blit(self.text, (x, y))

    def __str__(self):
        return f"Cell: i: {self.i} j: {self.j}"

    def num_str(self):
        return f"{self.i}, {self.j}"

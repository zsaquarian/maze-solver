from maze import Maze
from constants import COLOR_BACKGROUND
from algorithms import Algorithms
import pygame

class Game:
    def __init__(self) -> None:
        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode((700, 500))
        pygame.display.set_caption("Maze Generator")

        self.size = 10
        self.width, self.height = pygame.display.get_surface().get_size()
        self.w = self.height / self.size
        self.maze = Maze(self.w, self.size, Algorithms.EUCLIDEAN_DISTANCE)

    def run(self):
        while True:
            for event in pygame.event.get():
                # if self.maze_made:
                    # button.event_handler(event)
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                # if event.type == pygame.KEYDOWN:
                #     if event.key == pygame.K_RETURN:
                #         reset_board()


            self.maze.tick()
            self.maze.draw()
            pygame.draw.line(pygame.display.get_surface(), COLOR_BACKGROUND, (0, 0), (self.width, 0), 2)
            pygame.draw.line(pygame.display.get_surface(), COLOR_BACKGROUND, (0, 0), (0, self.height), 2)
            pygame.draw.line(
                pygame.display.get_surface(), COLOR_BACKGROUND, (self.width, 0), (self.width, self.height), 2
            )
            pygame.draw.line(
                pygame.display.get_surface(), COLOR_BACKGROUND, (0, self.height), (self.width, self.height), 2
            )
            # self.button.draw(pygame.display.get_surface())

            pygame.display.update()
            pygame.time.delay(10)

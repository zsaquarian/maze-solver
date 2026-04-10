from maze import Maze
from constants import COLOR_BACKGROUND
from algorithms import Algorithms
from simple_term_menu import TerminalMenu
import pygame

class Game:
    def __init__(self) -> None:
        algorithms = [name for name in dir(Algorithms) if not name.startswith('_')]
        term_menu = TerminalMenu(algorithms, title="Which algorithm?")
        algorithm_to_use = term_menu.show()

        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode((700, 700))
        pygame.display.set_caption("Maze Generator")

        self.size = 7
        self._width, self._height = pygame.display.get_surface().get_size()
        self.w = self._height / self.size
        self.maze = Maze(self.w, self.size, Algorithms( algorithm_to_use ))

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
            pygame.draw.line(pygame.display.get_surface(), COLOR_BACKGROUND, (0, 0), (self._width, 0), 2)
            pygame.draw.line(pygame.display.get_surface(), COLOR_BACKGROUND, (0, 0), (0, self._height), 2)
            pygame.draw.line(
                pygame.display.get_surface(), COLOR_BACKGROUND, (self._width, 0), (self._width, self._height), 2
            )
            pygame.draw.line(
                pygame.display.get_surface(), COLOR_BACKGROUND, (0, self._height), (self._width, self._height), 2
            )
            # self.button.draw(pygame.display.get_surface())

            pygame.display.update()
            if self.maze.maze_made:
                pygame.time.delay(100)
            else:
                pygame.time.delay(10)

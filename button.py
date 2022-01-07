import pygame


class Button:
    def __init__(self, x, y, w, h, function):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.function = function
        self.color = (128, 128, 128)
        self.mouseOver = False
        self.click = False

    def point_in_rect(self, pX, pY, x1, y1, x2, y2):
        return x1 <= pX <= x2 and y1 <= pY <= y2

    def event_handler(self, event):
        mouse = pygame.mouse.get_pos()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.point_in_rect(
                mouse[0], mouse[1], self.x, self.y, self.x + self.w, self.y + self.h
            ):
                self.function()
                self.click = True
            elif not pygame.mouse.get_pressed():
                self.click = False

    def draw(self, surface):
        if self.mouseOver:
            self.color = (51, 51, 51)
        elif self.click:
            self.color = (256, 256, 256)
            print("Hello")
        else:
            self.color = (128, 128, 128)

        mouse = pygame.mouse.get_pos()

        if self.point_in_rect(
            mouse[0], mouse[1], self.x, self.y, self.x + self.w, self.y + self.h
        ):
            self.mouseOver = True
        else:
            self.click = False
            self.mouseOver = False

        pygame.draw.rect(
            surface, self.color, pygame.Rect(self.x, self.y, self.w, self.h)
        )

import pygame

# Rozdzielczosc, pod ktora byla projektowana gra
BASE_WIDTH = 1920
BASE_HEIGHT = 1080


class ScreenScaler:
    """Przelicza piksele z 1920x1080 na aktualna rozdzielczosc ekranu."""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.scale_x = width / BASE_WIDTH
        self.scale_y = height / BASE_HEIGHT
        self.scale_min = min(self.scale_x, self.scale_y)

    def x(self, value):
        return round(value * self.scale_x)

    def y(self, value):
        return round(value * self.scale_y)

    def size(self, value):
        # czcionki, kwadraty i kola - jedna skala, zeby nie byly rozciagniete
        return max(1, round(value * self.scale_min))

    def image(self, img):
        # obrazek w oryginalnym rozmiarze -> rozmiar na aktualnym ekranie
        if self.scale_x == 1 and self.scale_y == 1:
            return img
        return pygame.transform.scale(img, (self.x(img.get_width()), self.y(img.get_height())))


class VirtualScreen:
    """Ekran 1920x1080, ktory przy update() jest dopasowany do okna (z czarnymi pasami, jesli proporcje sa inne)."""

    def __init__(self, window):
        self.window = window
        self.surface = pygame.Surface((BASE_WIDTH, BASE_HEIGHT)).convert()
        window_width, window_height = window.get_size()
        scale = min(window_width / BASE_WIDTH, window_height / BASE_HEIGHT)
        self.size = (round(BASE_WIDTH * scale), round(BASE_HEIGHT * scale))
        self.pos = ((window_width - self.size[0]) // 2, (window_height - self.size[1]) // 2)

    def update(self):
        self.window.fill((0, 0, 0))
        if self.size == (BASE_WIDTH, BASE_HEIGHT):
            self.window.blit(self.surface, self.pos)
        else:
            self.window.blit(pygame.transform.scale(self.surface, self.size), self.pos)
        pygame.display.update()

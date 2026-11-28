import pygame


# Шрифт
FONT_NAME = "Arial"

# Цвета
BG = (20, 22, 28)
CELL = (38, 42, 54)
WHITE = (232, 232, 236)
GRAY = (138, 143, 160)
GOLD = (224, 160, 48)


class GameRenderer:
    def __init__(self, window):
        self.screen = window
        self.width, self.height = window.get_size()

        # Размеры, которые пересчитываются под окно (см. update_layout)
        self.u = 1.0          # во сколько раз окно больше, чем 800x600

        # Уже созданные шрифты (чтобы не создавать их каждый кадр)
        self.fonts = {}

    def update_layout(self):
        """Считает размеры под текущий размер окна."""
        self.screen = pygame.display.get_surface()
        self.width, self.height = self.screen.get_size()

        self.u = max(0.5, min(self.width / 800, self.height / 600))

    def px(self, value):
        """Размер, подогнанный под окно (в окне 800x600 равен value)."""
        return int(value * self.u)

    def get_font(self, size, bold=False):
        size = max(8, int(size))
        key = (size, bold)
        if key not in self.fonts:
            self.fonts[key] = pygame.font.SysFont(FONT_NAME, size, bold=bold)
        return self.fonts[key]

    def draw_text(self, text, font, color, x, y, align="center"):
        """Рисует текст. align: center, left или right (x, y - опорная точка)."""
        picture = font.render(text, True, color)
        rect = picture.get_rect()
        if align == "left":
            rect.midleft = (x, y)
        elif align == "right":
            rect.midright = (x, y)
        else:
            rect.center = (x, y)
        self.screen.blit(picture, rect)

    def draw_background(self):
        self.update_layout()
        self.screen.fill(BG)
        self.draw_text("INVOKER SPELLS", self.get_font(self.px(52), True), GOLD,
                       self.width // 2, self.height // 2)
        pygame.display.flip()


#Проверка
if __name__ == "__main__":
    pygame.init()
    window = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    renderer = GameRenderer(window)
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        renderer.draw_background()
        clock.tick(60)

    pygame.quit()
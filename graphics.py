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

        # Кнопки меню (их положение задаётся при рисовании меню)
        self.button_dota1 = pygame.Rect(0, 0, 0, 0)
        self.button_dota2 = pygame.Rect(0, 0, 0, 0)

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

    def draw_menu(self):
        self.update_layout()
        self.screen.fill(BG)

        cx = self.width // 2
        title_y = int(self.height * 0.22)

        self.draw_text("INVOKER SPELLS", self.get_font(self.px(52), True), GOLD, cx, title_y)
        self.draw_text("Тренировка комбинаций заклинаний Инвокера", self.get_font(self.px(20)),
                       GRAY, cx, title_y + self.px(55))
        self.draw_text("Выбери режим:", self.get_font(self.px(20)), WHITE,
                       cx, int(self.height * 0.42))

        # Две кнопки по центру
        button_w = self.px(340)
        button_h = self.px(72)
        first_y = int(self.height * 0.50)
        self.button_dota1 = pygame.Rect(cx - button_w // 2, first_y, button_w, button_h)
        self.button_dota2 = pygame.Rect(cx - button_w // 2,
                                        first_y + button_h + self.px(18),
                                        button_w, button_h)

        mouse = pygame.mouse.get_pos()
        self.draw_button(self.button_dota1, "Dota 1", "27 заклинаний", mouse)
        self.draw_button(self.button_dota2, "Dota 2", "10 заклинаний", mouse)

        self.draw_text("Q W E - сферы     R - инвок     Esc - меню", self.get_font(self.px(16)),
                       GRAY, cx, self.height - self.px(24))
        pygame.display.flip()

    def draw_button(self, rect, title, subtitle, mouse):
        radius = self.px(8)
        if rect.collidepoint(mouse):
            pygame.draw.rect(self.screen, GOLD, rect, border_radius=radius)
            title_color = BG
            sub_color = BG
        else:
            pygame.draw.rect(self.screen, CELL, rect, border_radius=radius)
            title_color = WHITE
            sub_color = GRAY

        self.draw_text(title, self.get_font(self.px(26), True), title_color,
                       rect.centerx, rect.y + int(rect.height * 0.38))
        self.draw_text(subtitle, self.get_font(self.px(14)), sub_color,
                       rect.centerx, rect.y + int(rect.height * 0.76))

    def get_clicked_mode(self, pos):
        """Возвращает 'dota1' или 'dota2', если нажали на кнопку, иначе None."""
        if self.button_dota1.collidepoint(pos):
            return 'dota1'
        if self.button_dota2.collidepoint(pos):
            return 'dota2'
        return None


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
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mode = renderer.get_clicked_mode(event.pos)
                if mode:
                    pygame.display.set_caption("Выбран режим: " + mode)

        renderer.draw_menu()
        clock.tick(60)

    pygame.quit()
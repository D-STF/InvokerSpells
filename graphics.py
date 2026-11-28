import pygame


# Шрифт
FONT_NAME = "Arial"

# Цвета
BG = (20, 22, 28)
PANEL = (29, 32, 41)
CELL = (38, 42, 54)
WHITE = (232, 232, 236)
GRAY = (138, 143, 160)
GOLD = (224, 160, 48)
GREEN = (76, 196, 106)
RED = (224, 82, 82)


class GameRenderer:
    def __init__(self, window):
        self.screen = window
        self.width, self.height = window.get_size()

        # Размеры, которые пересчитываются под окно (см. update_layout)
        self.u = 1.0          # во сколько раз окно больше, чем 800x600
        self.sy = 1.0         # растяжение по высоте
        self.top = 62         # где заканчивается шапка
        self.left_w = 400     # ширина левой части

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
        self.top = self.px(56) + max(4, self.px(6))
        self.sy = (self.height - self.top) / 538
        self.left_w = self.width // 2

    def px(self, value):
        """Размер, подогнанный под окно (в окне 800x600 равен value)."""
        return int(value * self.u)

    def pos_y(self, value):
        """Высота на экране: value положение в окне 800x600 ниже шапки."""
        return self.top + int(value * self.sy)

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

    def draw_header(self, game):
        pygame.draw.rect(self.screen, PANEL, (0, 0, self.width, self.px(56)))
        middle = self.px(28)
        margin = self.px(16)

        # Таймер справа
        timer_font = self.get_font(self.px(28), True)
        timer_color = WHITE
        if game.time_left < 10:
            timer_color = RED
        self.draw_text(f"{game.time_left:.1f}", timer_font, timer_color,
                       self.width - margin, middle, "right")

        # Счёт левее таймера
        score_text = "Счёт: " + str(game.score)
        score_x = self.width - margin - timer_font.size("00.0")[0] - self.px(30)
        self.draw_text(score_text, timer_font, GOLD, score_x, middle, "right")
        score_left = score_x - timer_font.size(score_text)[0]

        # Название режима слева
        if game.mode == 'dota1':
            mode_name = "Dota 1"
        else:
            mode_name = "Dota 2"
        mode_font = self.get_font(self.px(24), True)
        self.draw_text(mode_name, mode_font, WHITE, margin, middle, "left")

        # Подсказка про клавиши (если хватает места)
        hint_font = self.get_font(self.px(14))
        hint = "Tab - сменить режим     Esc - меню"
        hint_x = margin + mode_font.size(mode_name)[0] + self.px(24)
        if hint_x + hint_font.size(hint)[0] < score_left - self.px(20):
            self.draw_text(hint, hint_font, GRAY, hint_x, middle, "left")

        # Полоска таймера под шапкой
        bar_y = self.px(56)
        bar_h = self.top - bar_y
        bar_width = int(self.width * (game.time_left / 60.0))
        bar_color = GREEN
        if game.time_left < 10:
            bar_color = RED
        pygame.draw.rect(self.screen, (60, 60, 60), (0, bar_y, self.width, bar_h))
        pygame.draw.rect(self.screen, bar_color, (0, bar_y, max(0, bar_width), bar_h))

    def draw_target(self, game):
        cx = self.left_w // 2
        self.draw_text("Скастуй:", self.get_font(self.px(20)), GRAY, cx, self.pos_y(30))

        if game.target_spell:
            self.draw_text(game.target_spell['name'], self.get_font(self.px(30), True),
                           WHITE, cx, self.pos_y(170))

    def draw(self, game):
        self.update_layout()

        # Рисуем всё по порядку: фон, потом части экрана
        self.screen.fill(BG)
        self.draw_header(game)
        self.draw_target(game)

        pygame.display.flip()


#Проверка
if __name__ == "__main__":
    from logic import InvokerSpells

    pygame.init()
    window = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    renderer = GameRenderer(window)
    game = InvokerSpells(mode='dota1')
    clock = pygame.time.Clock()

    running = True
    while running:
        dt = clock.tick(60) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        game.updating(dt)
        renderer.draw(game)

    pygame.quit()
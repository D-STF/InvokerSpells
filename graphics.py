import os
import pygame


# Папки считаем от места, где лежит этот файл
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ICONS_DIR = os.path.join(BASE_DIR, "assets", "icons")

# Иконки сфер и инвока: для каждого режима свои
ORB_ICONS = {
    'dota1': {'Q': "quas.png", 'W': "wex.png", 'E': "exort.png", 'R': "invoke.png"},
    'dota2': {'Q': "quas2.png", 'W': "wex2.png", 'E': "exort2.png", 'R': "invoke2.png"},
}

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
SLOT = (58, 63, 80)
ORB_COLORS = {'Q': (63, 169, 245), 'W': (192, 79, 214), 'E': (240, 138, 36)}


class GameRenderer:
    def __init__(self, window):
        self.screen = window
        self.width, self.height = window.get_size()

        # Размеры, которые пересчитываются под окно (см. update_layout)
        self.u = 1.0          # во сколько раз окно больше, чем 800x600
        self.sy = 1.0         # растяжение по высоте
        self.top = 62         # где заканчивается шапка
        self.left_w = 400     # ширина левой части
        self.last_size = (0, 0)

        # Кнопки меню (их положение задаётся при рисовании меню)
        self.button_dota1 = pygame.Rect(0, 0, 0, 0)
        self.button_dota2 = pygame.Rect(0, 0, 0, 0)

        # Уже созданные шрифты (чтобы не создавать их каждый кадр)
        self.fonts = {}

        # Иконки: оригиналы с диска и уже масштабированные
        self.originals = {}
        self.scaled = {}

    def update_layout(self):
        """Считает размеры под текущий размер окна."""
        self.screen = pygame.display.get_surface()
        self.width, self.height = self.screen.get_size()

        # Если окно изменили - иконки нужно масштабировать заново
        if (self.width, self.height) != self.last_size:
            self.scaled.clear()
            self.last_size = (self.width, self.height)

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
            size = self.px(96)
            icon = self.load_icon(game.target_spell['icon'], size)
            self.screen.blit(icon, (cx - size // 2, self.pos_y(98) - size // 2))
            self.draw_text(game.target_spell['name'], self.get_font(self.px(30), True),
                           WHITE, cx, self.pos_y(170))

    def read_icon_file(self, filename):
        path = os.path.join(ICONS_DIR, filename)
        if os.path.exists(path):
            try:
                return pygame.image.load(path).convert_alpha()
            except pygame.error:
                return None
        return None

    def load_icon(self, filename, size, fallback_color=GRAY):
        # В spells.py для Fireblast указан файл, которого нет в папке
        if filename == "fireblast.png":
            filename = "firebolt.png"

        size = max(4, int(size))
        key = (filename, size)
        if key in self.scaled:
            return self.scaled[key]

        # Файл читаем с диска один раз
        if filename not in self.originals:
            self.originals[filename] = self.read_icon_file(filename)
        image = self.originals[filename]

        if image is None:
            # Если картинки нет - цветной квадрат-заглушка
            picture = pygame.Surface((size, size))
            picture.fill(fallback_color)
        else:
            picture = pygame.transform.smoothscale(image, (size, size))

        self.scaled[key] = picture
        return picture

    def draw_orbs(self, game):
        cx = self.left_w // 2
        self.draw_text("Твои сферы:", self.get_font(self.px(20)), GRAY, cx, self.pos_y(220))

        size = self.px(64)        # размер иконки
        step = self.px(80)        # расстояние между слотами
        pad = max(2, self.px(3))  # поля между иконкой и рамкой
        border = max(1, self.px(2))
        y = self.pos_y(240)
        letter_font = self.get_font(self.px(22), True)
        letter_y = y + size + self.px(22)

        # Ширина всего ряда: три слота, промежуток и квадрат инвока
        gap = self.px(40)
        total = 2 * step + size + gap + size
        start_x = cx - total // 2

        # Три слота: рамка, в ней иконка сферы, а под ней буква
        for i in range(3):
            x = start_x + i * step
            frame = (x - pad, y - pad, size + 2 * pad, size + 2 * pad)
            if i < len(game.orbs):
                orb = game.orbs[i]
                icon = self.load_icon(ORB_ICONS[game.mode][orb], size, ORB_COLORS[orb])
                self.screen.blit(icon, (x, y))
                pygame.draw.rect(self.screen, ORB_COLORS[orb], frame, border)
                self.draw_text(orb, letter_font, ORB_COLORS[orb], x + size // 2, letter_y)
            else:
                pygame.draw.rect(self.screen, SLOT, frame, border)

        # Квадрат инвока (клавиша R)
        x = start_x + 2 * step + size + gap
        border_color = GOLD
        icon = self.load_icon(ORB_ICONS[game.mode]['R'], size, PANEL)
        self.screen.blit(icon, (x, y))
        pygame.draw.rect(self.screen, border_color,
                         (x - pad, y - pad, size + 2 * pad, size + 2 * pad), border + 1)
        self.draw_text("R", letter_font, GOLD, x + size // 2, letter_y)

    def draw_invoked(self, game):
        cx = self.left_w // 2
        mid_font = self.get_font(self.px(20))
        self.draw_text("Последний инвок:", mid_font, GRAY, cx, self.pos_y(354))

        if game.invoked_spell:
            size = self.px(48)
            icon = self.load_icon(game.invoked_spell['icon'], size)
            self.screen.blit(icon, (cx - size // 2, self.pos_y(374)))
            self.draw_text(game.invoked_spell['name'], mid_font, WHITE, cx, self.pos_y(444))
        else:
            self.draw_text("-", mid_font, GRAY, cx, self.pos_y(398))

        self.draw_text("Q W E - сферы     R - инвок", self.get_font(self.px(16)),
                       GRAY, cx, self.height - self.px(22))

    def draw_guide(self, game):
        # Панель гайда справа
        margin = self.px(14)
        panel = pygame.Rect(self.left_w, self.top + margin,
                            self.width - self.left_w - margin,
                            self.height - self.top - 2 * margin)
        pygame.draw.rect(self.screen, PANEL, panel, border_radius=self.px(10))

        if game.mode == 'dota1':
            title = "Гайд: Dota 1"
            hint = "порядок сфер важен"
        else:
            title = "Гайд: Dota 2"
            hint = "порядок сфер не важен"
        self.draw_text(title, self.get_font(self.px(20), True), GOLD,
                       panel.centerx, panel.y + self.px(22))
        self.draw_text(hint, self.get_font(self.px(14)), GRAY,
                       panel.centerx, panel.y + self.px(44))

        # Область под сетку спеллов
        pad = self.px(10)
        grid_x = panel.x + pad
        grid_y = panel.y + self.px(62)
        grid_w = panel.width - 2 * pad
        grid_h = panel.bottom - pad - grid_y

        # Сколько столбцов: обычно 2, в широком окне 3, в узком 1
        columns = 2
        if game.mode == 'dota1' and grid_w / self.u >= 480:
            columns = 3
        if grid_w / self.u < 230:
            columns = 1

        count = len(game.spells)
        rows = (count + columns - 1) // columns
        gap = max(2, self.px(3))
        row_h = (grid_h - gap * (rows - 1)) // rows
        row_h = max(12, min(row_h, self.px(56)))
        cell_w = (grid_w - gap * (columns - 1)) // columns

        # Рисуем карточки по очереди
        number = 0
        for combo in game.spells:
            x = grid_x + (number % columns) * (cell_w + gap)
            y = grid_y + (number // columns) * (row_h + gap)
            self.draw_guide_cell(game, combo, x, y, cell_w, row_h)
            number += 1

    def draw_guide_cell(self, game, combo, x, y, cell_w, row_h):
        """Одна карточка гайда: иконка, название и буквы комбинации."""
        spell = game.spells[combo]
        middle = y + row_h // 2
        icon_size = row_h - 4

        # Размеры букв комбинации (они стоят справа)
        letter_size = int(row_h * 0.42)
        letter_font = self.get_font(letter_size, True)
        letter_step = int(letter_size * 0.95) + 2
        letters_w = 3 * letter_step

        # Карточка (текущая цель выделена золотой рамкой)
        cell = pygame.Rect(x, y, cell_w, row_h)
        pygame.draw.rect(self.screen, CELL, cell, border_radius=self.px(6))
        if spell == game.target_spell:
            pygame.draw.rect(self.screen, GOLD, cell, max(2, self.px(2)),
                             border_radius=self.px(6))

        # Иконка
        icon = self.load_icon(spell['icon'], icon_size)
        self.screen.blit(icon, (x + 2, y + 2))

        # Название: если не влезает, уменьшаем шрифт
        name_x = x + icon_size + 8
        max_width = cell_w - icon_size - 8 - letters_w - 10
        size = int(row_h * 0.4)
        font = self.get_font(size)
        while font.size(spell['name'])[0] > max_width and size > 8:
            size = size - 1
            font = self.get_font(size)
        self.draw_text(spell['name'], font, WHITE, name_x, middle, "left")

        # Буквы комбинации: Q, W, E
        letter_x = x + cell_w - letters_w - 4
        for key in self.get_combo_letters(combo, game.mode):
            self.draw_text(key, letter_font, ORB_COLORS[key], letter_x, middle, "left")
            letter_x += letter_step

    def get_combo_letters(self, combo, mode):
        """Буквы комбинации в том порядке, в котором их показывать в гайде."""
        if mode == 'dota1':
            # В первой доте порядок сфер важен: показываем как есть
            return list(combo)

        # Во второй доте порядок не важен. Показываем так же, как в игре:
        # сначала сфера, которая повторяется, потом остальные (в порядке Q, W, E)
        letters = []
        for key in "QWE":
            if combo.count(key) >= 2:
                for i in range(combo.count(key)):
                    letters.append(key)
        for key in "QWE":
            if combo.count(key) == 1:
                letters.append(key)
        return letters

    def draw(self, game):
        self.update_layout()

        # Рисуем всё по порядку: фон, потом части экрана
        self.screen.fill(BG)
        self.draw_header(game)
        self.draw_target(game)
        self.draw_orbs(game)
        self.draw_invoked(game)
        self.draw_guide(game)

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
            elif event.type == pygame.KEYDOWN:
                letter = event.unicode.lower()   # работает и на русской раскладке
                if letter in ('q', 'й'):
                    game.press_orb('Q')
                elif letter in ('w', 'ц'):
                    game.press_orb('W')
                elif letter in ('e', 'у'):
                    game.press_orb('E')
                elif letter in ('r', 'к'):
                    game.invoke()
                elif event.key == pygame.K_TAB:
                    game.toggle_mode()

        game.updating(dt)
        renderer.draw(game)

    pygame.quit()
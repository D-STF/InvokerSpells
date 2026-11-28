import pygame
import spells
import logic
import graphics

pygame.init()
window = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
render = graphics.GameRenderer(window)
pygame.display.set_caption("Invoker Game")
pygame.display.set_icon(pygame.image.load("assets/icons/icon.png"))

status =  True
clock = pygame.time.Clock()
invoker = None

while status:
    render.update_layout()

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            status = False

        elif invoker is None:
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                select_mode = render.get_clicked_mode(e.pos)
                if select_mode is not None:
                    invoker = logic.InvokerSpells(select_mode)

        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_q:
                invoker.press_orb('Q')
            elif e.key == pygame.K_w:
                invoker.press_orb('W')
            elif e.key == pygame.K_e:
                invoker.press_orb('E')
            elif e.key == pygame.K_r:
                invoker.invoke()
            elif e.key == pygame.K_TAB:
                invoker.toggle_mode()
            elif e.key == pygame.K_SPACE and invoker.is_game_over:
                invoker.reset()
            elif e.key == pygame.K_ESCAPE:
                invoker = None

    if invoker is None:
        render.draw_menu()
    else:
        invoker.updating(clock.tick(60)/1000)
        render.draw(invoker)









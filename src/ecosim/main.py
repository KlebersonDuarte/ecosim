import pygame

from ecosim.world import World

CELL = 24
PANEL = 210
BACKGROUND = (20, 27, 33)
GRASS = (34, 54, 43)
PLANT = (88, 190, 95)
ANIMAL = (232, 191, 105)
TEXT = (235, 239, 241)


def main() -> None:
    pygame.init()
    world = World()
    width, height = world.width * CELL + PANEL, world.height * CELL
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("EcoSim - simulador de ecossistema")
    font = pygame.font.SysFont("consolas", 18)
    small = pygame.font.SysFont("consolas", 14)
    clock = pygame.time.Clock()
    paused = False
    speed = 1
    accumulator = 0
    running = True
    while running:
        dt = clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    world.reset()
                elif event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                    speed = min(8, speed + 1)
                elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                    speed = max(1, speed - 1)
        if not paused:
            accumulator += dt
            interval = max(35, 320 // speed)
            while accumulator >= interval:
                world.tick()
                accumulator -= interval
        screen.fill(BACKGROUND)
        pygame.draw.rect(screen, GRASS, (0, 0, world.width * CELL, world.height * CELL))
        for x, y in world.plants:
            pygame.draw.circle(screen, PLANT, (x * CELL + CELL // 2, y * CELL + CELL // 2), 5)
        for animal in world.animals:
            pygame.draw.circle(
                screen, ANIMAL, (animal.x * CELL + CELL // 2, animal.y * CELL + CELL // 2), 8
            )
            pygame.draw.circle(
                screen,
                (35, 35, 35),
                (animal.x * CELL + CELL // 2 + 2, animal.y * CELL + CELL // 2 - 2),
                2,
            )
        panel_x = world.width * CELL
        pygame.draw.rect(screen, (28, 37, 47), (panel_x, 0, PANEL, height))
        stats = world.stats()
        lines = [
            "ECOSIM",
            "",
            f"Ciclo: {stats['tick']}",
            f"Animais: {stats['animals']}",
            f"Plantas: {stats['plants']}",
            f"Velocidade: {speed}x",
            "",
            "CONTROLES",
            "Espaco: pausar",
            "R: reiniciar",
            "+/-: velocidade",
            "ESC: sair",
        ]
        for i, line in enumerate(lines):
            screen.blit(font.render(line, True, TEXT), (panel_x + 14, 18 + i * 29))
        if paused:
            label = small.render("SIMULACAO PAUSADA", True, (255, 220, 120))
            screen.blit(label, (14, 10))
        pygame.display.flip()
        if pygame.key.get_pressed()[pygame.K_ESCAPE]:
            running = False
    pygame.quit()


if __name__ == "__main__":
    main()

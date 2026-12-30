import pygame

pygame.init()

WIDTH = 1280
HEIGHT = 720
FPS = 60

game_state = "CAFE"

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Midnight Cafe")
pygame.display.set_icon(pygame.image.load("assets/Icon.png"))

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
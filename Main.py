import pygame

pygame.init()

WIDTH = 1280
HEIGHT = 720
FPS = 60

game_state = "MENU"

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Midnight Cafe")
pygame.display.set_icon(pygame.image.load("assets/Icon.png"))

clock = pygame.time.Clock()
running = True

grinder = pygame.Rect(100,200,150,250)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (100,100,100), grinder)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
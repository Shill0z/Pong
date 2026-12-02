import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

WIDTH_RECT = 20
HEIGHT_RECT = 150

RADIUS_CIRCLE = 20

root = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

xRect1 = 0
yRect1 = HEIGHT/2 - HEIGHT_RECT/2
xRect2 = WIDTH - WIDTH_RECT
yRect2 = HEIGHT/2 - HEIGHT_RECT/2

xCircle = WIDTH/2
yCircle = HEIGHT/2
vel = 0.5
running = True





while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

        # Déplacements de Rect1 (Rectangle de gauche)
    if keys[pygame.K_z] and yRect1 > 0:
       yRect1 -= vel

    if keys[pygame.K_s] and yRect1 < HEIGHT - HEIGHT_RECT:
        yRect1 += vel

        # Déplacements de Rect2 (Rectangle de droite)
    if keys[pygame.K_i] and yRect2 > 0:
        yRect2 -= vel
        
    if keys[pygame.K_k] and yRect2 < HEIGHT - HEIGHT_RECT:
        yRect2 += vel

    root.fill((0, 0, 0)) # Reset l'écran
    pygame.draw.rect(root, (255, 255, 255), pygame.Rect(xRect1, yRect1, WIDTH_RECT, HEIGHT_RECT))
    pygame.draw.rect(root, (255, 255, 255), pygame.Rect(xRect2,yRect2, WIDTH_RECT, HEIGHT_RECT))
    pygame.draw.circle(root, (255, 255, 255), (xCircle, yCircle), RADIUS_CIRCLE)
    pygame.display.update()
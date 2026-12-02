
import pygame
from math import radians, cos, sin

pygame.init()

WIDTH = 800
HEIGHT = 600

WIDTH_RECT = 20
HEIGHT_RECT = 150

RADIUS_CIRCLE = 20

ANGLE_MAX_CIRCLE = 60

root = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

xRect1 = 0
yRect1 = HEIGHT / 2 - HEIGHT_RECT / 2
xRect2 = WIDTH - WIDTH_RECT
yRect2 = HEIGHT / 2 - HEIGHT_RECT / 2

xCircle = WIDTH / 2
yCircle = HEIGHT / 2

vel = 5
xVelCircle = vel
yVelCircle = 0

xdirectionCircle = 1

running = True
clock = pygame.time.Clock()


def calculateBounceAngle(yRect):
    global xVelCircle, yVelCircle

    center = yRect + HEIGHT_RECT / 2

    diffNormalised = (yCircle - center) / (HEIGHT_RECT / 2)

    angle = diffNormalised * ANGLE_MAX_CIRCLE

    xVelCircle = vel * cos(radians(angle))
    yVelCircle = vel * sin(radians(angle))

    return xVelCircle, yVelCircle


def moveCircle():
    global xCircle, yCircle

    xCircle += xVelCircle * xdirectionCircle
    yCircle += yVelCircle


def checkCollide(hitBoxCircle, rect2, rect1):
    global xdirectionCircle, yVelCircle
    global xCircle, yCircle

    if hitBoxCircle.colliderect(rect2) and xdirectionCircle == 1:
        xdirectionCircle = -1
        calculateBounceAngle(yRect2)

        xCircle = rect2.left - RADIUS_CIRCLE

    elif hitBoxCircle.colliderect(rect1) and xdirectionCircle == -1:
        xdirectionCircle = 1
        calculateBounceAngle(yRect1)

        xCircle = rect1.right + RADIUS_CIRCLE

    if yCircle - RADIUS_CIRCLE <= 0:
        yVelCircle = abs(yVelCircle)
        yCircle = RADIUS_CIRCLE

    elif yCircle + RADIUS_CIRCLE >= HEIGHT:
        yVelCircle = -abs(yVelCircle)
        yCircle = HEIGHT - RADIUS_CIRCLE


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Déplacements de Rect1
    if keys[pygame.K_z]:
        yRect1 = max(0, yRect1 - vel)

    if keys[pygame.K_s]:
        yRect1 = min(HEIGHT - HEIGHT_RECT, yRect1 + vel)

    # Déplacements de Rect2
    if keys[pygame.K_i]:
        yRect2 = max(0, yRect2 - vel)

    if keys[pygame.K_k]:
        yRect2 = min(HEIGHT - HEIGHT_RECT, yRect2 + vel)

    moveCircle()

    hitBoxCircle = pygame.Rect(
        xCircle - RADIUS_CIRCLE,
        yCircle - RADIUS_CIRCLE,
        RADIUS_CIRCLE * 2,
        RADIUS_CIRCLE * 2
    )

    rect1 = pygame.Rect(xRect1, yRect1, WIDTH_RECT, HEIGHT_RECT)
    rect2 = pygame.Rect(xRect2, yRect2, WIDTH_RECT, HEIGHT_RECT)

    checkCollide(hitBoxCircle, rect2, rect1)

    root.fill((0, 0, 0))

    pygame.draw.rect(root, (255, 255, 255), rect1)
    pygame.draw.rect(root, (255, 255, 255), rect2)
    pygame.draw.circle(
        root,
        (255, 255, 255),
        (int(xCircle), int(yCircle)),
        RADIUS_CIRCLE
    )

    pygame.display.update()
    clock.tick(60)

pygame.quit()

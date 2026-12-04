
import pygame
from math import radians, cos, sin, pi
from time import sleep
import array

pygame.init()

WIDTH = 800
HEIGHT = 600

WIDTH_RECT = 20
HEIGHT_RECT = 150

RADIUS_CIRCLE = 20

ANGLE_MAX_CIRCLE = 60

POINTS_TO_WIN = 5

pointsJoueur1 = 0
pointsJoueur2 = 0

root = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")

police = pygame.font.SysFont("arial", 36)
surface_texte = police.render(f"{pointsJoueur1} : {pointsJoueur2}", True, (255, 255, 255))
posScore = (WIDTH / 2 - surface_texte.get_width() / 2, 50)

xRect1 = 0
yRect1 = HEIGHT / 2 - HEIGHT_RECT / 2
xRect2 = WIDTH - WIDTH_RECT
yRect2 = HEIGHT / 2 - HEIGHT_RECT / 2

xCircle = WIDTH / 2
yCircle = HEIGHT / 2

vel = 20
xVelCircle = vel
yVelCircle = 0
premierBounceCircle = True

xdirectionCircle = 1



running = True
clock = pygame.time.Clock()

def generate_beep(frequency=440, duration_ms=100, volume=0.3):
    """Generate a simple sine wave beep sound."""
    sample_rate = 44100
    n_samples = int(sample_rate * duration_ms / 1000)
    buf = array.array("h", [0] * n_samples)
    max_amp = int(32767 * volume)
    for i in range(n_samples):
        t = i / sample_rate
        value = int(max_amp * sin(2 * pi * frequency * t))
        # Apply a short fade-out to avoid clicks
        fade_samples = min(500, n_samples // 4)
        if i >= n_samples - fade_samples:
            value = int(value * (n_samples - i) / fade_samples)
        buf[i] = value
    sound = pygame.mixer.Sound(buffer=buf)
    return sound


def generate_point_sound():
    sample_rate, _, channels = pygame.mixer.get_init()
    notes = ((523, 80), (659, 80), (784, 80), (1047, 150))
    buf = array.array("h")
    max_amp = int(32767 * 0.3)

    for frequency, duration_ms in notes:
        n_samples = int(sample_rate * duration_ms / 1000)
        fade_samples = min(500, n_samples // 4)
        for i in range(n_samples):
            envelope = min(1.0, i / fade_samples, (n_samples - i) / fade_samples)
            value = int(
                max_amp
                * envelope
                * sin(2 * pi * frequency * i / sample_rate)
            )
            for _ in range(channels):
                buf.append(value)
        buf.extend(array.array("h", [0]) * (sample_rate // 100 * channels))

    return pygame.mixer.Sound(buffer=buf)


# Generate sound effects
sonRect = generate_beep(frequency=500, duration_ms=60, volume=0.3)
sonMur = generate_beep(frequency=300, duration_ms=50, volume=0.2)
sonWin = generate_beep(frequency=880, duration_ms=400, volume=0.4)
sonPoint = generate_point_sound()


def verifierPoint():
    global WIDTH, pointsJoueur1, pointsJoueur2, xCircle
    if (xCircle < 0):
        pointsJoueur2 += 1
        if pointsJoueur2 < POINTS_TO_WIN:
            sonPoint.play()
        pauseScreen("pause")
        print("Joueur 2 marque un point !")
    elif (xCircle > WIDTH):
        pointsJoueur1 += 1
        if pointsJoueur1 < POINTS_TO_WIN:
            sonPoint.play()
        pauseScreen("pause")
        print("Joueur 1 marque un point !")

def calculateBounceAngle(yRect):
    global xVelCircle, yVelCircle

    center = yRect + HEIGHT_RECT / 2

    diffNormalised = (yCircle - center) / (HEIGHT_RECT / 2)

    angle = diffNormalised * ANGLE_MAX_CIRCLE

    xVelCircle = vel * cos(radians(angle))
    yVelCircle = vel * sin(radians(angle))

    return xVelCircle, yVelCircle


def moveCircle():
    global xCircle, yCircle, premierBounceCircle

    if premierBounceCircle:
        xCircle += (xVelCircle/2) * xdirectionCircle
        yCircle += (yVelCircle / 2)
    else:
        xCircle += xVelCircle * xdirectionCircle
        yCircle += yVelCircle
    print(premierBounceCircle)


def resetPos():
    global xRect1, xRect2, yRect1, yRect2, xCircle, yCircle, premierBounceCircle
    xRect1 = 0
    yRect1 = HEIGHT / 2 - HEIGHT_RECT / 2
    xRect2 = WIDTH - WIDTH_RECT
    yRect2 = HEIGHT / 2 - HEIGHT_RECT / 2

    xCircle = WIDTH / 2
    yCircle = HEIGHT / 2
    afficherElements()
    premierBounceCircle = True

def afficherElements():
    global rect1,rect2, xCircle, yCircle, RADIUS_CIRCLE
    global root, xRect1, xRect2, yRect1, yRect2, WIDTH_RECT
    global HEIGHT_RECT, surface_texte, pointsJoueur1, pointsJoueur2
    global posScore, surface_texte
    root.fill((0, 0, 0))

    rect1 = pygame.Rect(xRect1, yRect1, WIDTH_RECT, HEIGHT_RECT)
    rect2 = pygame.Rect(xRect2, yRect2, WIDTH_RECT, HEIGHT_RECT)
    pygame.draw.rect(root, (255, 255, 255), rect1)
    pygame.draw.rect(root, (255, 255, 255), rect2)
    pygame.draw.circle(
        root,
        (255, 255, 255),
        (int(xCircle), int(yCircle)),
        RADIUS_CIRCLE
    )
    surface_texte = police.render(f"{pointsJoueur1} : {pointsJoueur2}", True, (255, 255, 255))
    root.blit(surface_texte, posScore)
    
    pygame.display.update()



def checkCollide(hitBoxCircle, rect2, rect1):
    global xdirectionCircle, yVelCircle, premierBounceCircle
    global xCircle, yCircle, sonRect, sonMur

    
    if hitBoxCircle.colliderect(rect2) and xdirectionCircle == 1:
        sonRect.play()
        xdirectionCircle = -1
        calculateBounceAngle(yRect2)

        xCircle = rect2.left - RADIUS_CIRCLE
        premierBounceCircle = False
        

    elif hitBoxCircle.colliderect(rect1) and xdirectionCircle == -1:
        xdirectionCircle = 1
        calculateBounceAngle(yRect1)

        xCircle = rect1.right + RADIUS_CIRCLE
        premierBounceCircle = False
        sonRect.play()

    if yCircle - RADIUS_CIRCLE <= 0:
        yVelCircle = abs(yVelCircle)
        yCircle = RADIUS_CIRCLE
        premierBounceCircle = False
        sonMur.play()

    elif yCircle + RADIUS_CIRCLE >= HEIGHT:
        yVelCircle = -abs(yVelCircle)
        yCircle = HEIGHT - RADIUS_CIRCLE
        premierBounceCircle = False
        sonMur.play()
    
def pauseScreen(fonction):
    global running, sonWin
    resetPos()
    if pointsJoueur2 >= POINTS_TO_WIN or pointsJoueur1 >= POINTS_TO_WIN:
        running = False
        sonWin.play()
        afficherTextePause("fin")
    else:
        afficherTextePause(fonction)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return

        clock.tick(60)

def afficherTextePause(fonction):
    if fonction == "pause":
        texte = police.render(f"Appuyez sur espace pour continuer de jouer", True, (255, 255, 255))
        posTexte = (WIDTH / 2 - texte.get_width() / 2, HEIGHT - 50)
    elif fonction == "debut":
        lignes = [
            f"Le premier à {POINTS_TO_WIN} points gagne",
            "Appuyez sur espace pour jouer",
        ]

        espacement = police.get_linesize()
        y = (HEIGHT - len(lignes) * espacement) - 50

        for ligne in lignes:
            texte = police.render(ligne, True, (255, 255, 255))
            x = (WIDTH - texte.get_width()) // 2
            root.blit(texte, (x, y))
            y += espacement

        pygame.display.update()
        return
    elif fonction == "fin":
        if pointsJoueur1 > pointsJoueur2:
            gagnant = "Joueur 1"
        else:
            gagnant = "Joueur 2"
        root.fill((0, 0, 0))
        lignes = [
            f"Le {gagnant} a gagné !",
            "Appuyez sur espace pour quitter",
        ]

        espacement = police.get_linesize()
        y = (HEIGHT - len(lignes) * espacement) // 2

        for ligne in lignes:
            texte = police.render(ligne, True, (255, 255, 255))
            x = (WIDTH - texte.get_width()) // 2
            root.blit(texte, (x, y))
            y += espacement

        pygame.display.update()
        return
    root.blit(texte, posTexte)
    pygame.display.update()



def jouer():
    global running, yRect1, xRect1, yRect2, xRect2, xCircle, yCircle, pointsJoueur1, pointsJoueur2
    pauseScreen("debut")
    while running:
        if pointsJoueur2 >= POINTS_TO_WIN or pointsJoueur1 > POINTS_TO_WIN:
            running = False
            pauseScreen("fin")
            return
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
        verifierPoint()

        afficherElements()
        clock.tick(60)
        

    pygame.quit()
jouer()
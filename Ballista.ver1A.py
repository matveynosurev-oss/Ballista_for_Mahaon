import math
import random
import pygame


def alfa(cursor):
    vectmouse = pygame.math.Vector2(cursor[0], 720 - cursor[1])
    vectgoriz = pygame.math.Vector2(10, 0)
    alfa = round(vectgoriz.angle_to(vectmouse))
    return alfa


def randcord():
    randx = random.randint(20, 1200)
    randy = random.randint(20, 700)
    point = [randx, randy]
    return point


def evoshel(angle, i):
    shelx = (U * math.cos(math.radians(angle)) * i)
    shely = h - ((U * math.sin(math.radians(angle)) * i) - (10 * i ** 2 * 0.5))
    return (shelx, shely)


def restart(click, irminsul):
    click = 0
    irminsul = 0
    targ1 = randcord()
    targ1r = pygame.Rect(targ1[0] - 20, targ1[1] - 20, 40, 40)

    targ2 = randcord()
    targ2r = pygame.Rect(targ2[0] - 20, targ2[1] - 20, 40, 40)

    targ3 = randcord()
    targ3r = pygame.Rect(targ3[0] - 20, targ3[1] - 20, 40, 40)

    targets = [(targ1, targ1r), (targ2, targ2r), (targ3, targ3r)]

    return click, irminsul, targets


ochki = 0
irminsul = 0
click = 0
fps = 50
U = 120
shelx = 20
shely = 20
angle = 0

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

pos = (10, screen.get_height() - 10)

h = screen.get_height()
w = screen.get_width()

targ1 = randcord()
targ1r = pygame.Rect(targ1[0] - 20, targ1[1] - 20, 40, 40)

targ2 = randcord()
targ2r = pygame.Rect(targ2[0] - 20, targ2[1] - 20, 40, 40)

targ3 = randcord()
targ3r = pygame.Rect(targ3[0] - 20, targ3[1] - 20, 40, 40)

targets = [(targ1, targ1r), (targ2, targ2r), (targ3, targ3r)]

screenrect = pygame.Rect(0, 0, w, h)

Game = True

while Game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    screen.fill("White")

    pygame.draw.circle(screen, "Black", (10, screen.get_height() - 10), 70)
    cursor = pygame.mouse.get_pos()

    for target in targets:
        pygame.draw.circle(screen, "Red", target[0], 20)

    if event.type == pygame.MOUSEBUTTONDOWN:

        if event.button == 1:
            click = 1
            angle = (alfa(cursor))
        if event.button == 3:
            irminsul = 0
            click = 0

    if click == 1:
        pygame.draw.circle(screen, "purple", evoshel(angle, irminsul), 10)
        irminsul += fps / 1000

    hitboxc = pygame.Rect(evoshel(angle, irminsul)[0] - 5, evoshel(angle, irminsul)[1] - 14, 20, 20)

    if hitboxc[0] >= w:
        Game = False
    if hitboxc[1] < 0 or hitboxc[1] >= h:
        Game = False
    for target in targets:
        if hitboxc.colliderect(target[1]):
            targets.remove(target)
            if hitboxc.colliderect(targ1r):
                ochki += 1
            if hitboxc.colliderect(targ2r):
                ochki += 1
            if hitboxc.colliderect(targ3r):
                ochki += 1
            print(ochki)

    cursv = pygame.math.Vector2(cursor)
    posv = pygame.math.Vector2(pos)
    direction = cursv + posv
    if direction != pygame.math.Vector2():
        direction = (cursv - posv).normalize() * 200
    pygame.draw.line(screen, "Black", pos, direction + pos, 20)

    pygame.display.flip()
    clock.tick(fps)

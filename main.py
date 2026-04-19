import pygame, sys
from pygame.locals import *
import random, time

pygame.init()

FPS = 60
FramePerSec = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY  = (128, 128, 128)
YELLOW = (255, 255, 0)

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
SCORE = 0
COIN_SCORE = 0

font_small = pygame.font.SysFont("Verdana", 20)
font_big = pygame.font.SysFont("Verdana", 60)

DISPLAYSURF = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Racer Game")

CAR_W = 160
CAR_H = 180  


class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(
            pygame.image.load("enemy_car.png").convert_alpha(), (CAR_W, CAR_H))
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)
        self.spawn()

    def spawn(self):
        self.rect.center = (random.choice([66, 200, 334]), -CAR_H)

    def move(self):
        global SCORE
        self.rect.move_ip(0, SPEED)
        if self.rect.top > SCREEN_HEIGHT:
            SCORE += 1
            self.spawn()


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(
            pygame.image.load("player_car.png").convert_alpha(), (CAR_W, CAR_H))
        self.rect = self.image.get_rect()
        self.rect.center = (200, 480)
        self.mask = pygame.mask.from_surface(self.image)

    def move(self):
        keys = pygame.key.get_pressed()
        if self.rect.left > 0 and keys[K_LEFT]:
            self.rect.move_ip(-10, 0)
        if self.rect.right < SCREEN_WIDTH and keys[K_RIGHT]:
            self.rect.move_ip(10, 0)


class Coin(pygame.sprite.Sprite):
    R = 20

    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((self.R * 2, self.R * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, YELLOW, (self.R, self.R), self.R)
        pygame.draw.circle(self.image, (180, 180, 0), (self.R, self.R), self.R, 3)
        self.rect = self.image.get_rect()
        self.active = False
        self.spawn()

    def spawn(self):
        self.active = False
        self.rect.center = (random.randint(60, SCREEN_WIDTH - 60), random.randint(-2000, -1000))

    def move(self):
        self.rect.move_ip(0, SPEED)
        if self.rect.top >= 0:
            self.active = True
        if self.rect.top > SCREEN_HEIGHT:
            self.spawn()

    def collected_by(self, player):
        if not self.active:
            return False
        # Монета засчитывается когда её центр попал в прямоугольник машины
        return player.rect.collidepoint(self.rect.center)


P1 = Player()
E1 = Enemy()
C1 = Coin()

enemies = pygame.sprite.Group()
enemies.add(E1)

INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED, 5000)

while True:
    for event in pygame.event.get():
        if event.type == INC_SPEED:
            SPEED += 0.5
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    DISPLAYSURF.fill(GRAY)
    pygame.draw.line(DISPLAYSURF, WHITE, (133, 0), (133, SCREEN_HEIGHT), 10)
    pygame.draw.line(DISPLAYSURF, WHITE, (266, 0), (266, SCREEN_HEIGHT), 10)

    DISPLAYSURF.blit(font_small.render(f"Passed: {SCORE}", True, BLACK), (10, 10))
    DISPLAYSURF.blit(font_small.render(f"Coins: {COIN_SCORE}", True, BLACK), (SCREEN_WIDTH - 120, 10))

    P1.move()
    E1.move()
    C1.move()

    DISPLAYSURF.blit(C1.image, C1.rect)
    DISPLAYSURF.blit(P1.image, P1.rect)
    DISPLAYSURF.blit(E1.image, E1.rect)

    if C1.collected_by(P1):
        COIN_SCORE += 1
        C1.spawn()

    if pygame.sprite.spritecollide(P1, enemies, False, pygame.sprite.collide_mask):
        DISPLAYSURF.fill((200, 0, 0))
        DISPLAYSURF.blit(font_big.render("CRASH!", True, WHITE), (85, 250))
        pygame.display.update()
        time.sleep(1.5)
        pygame.quit()
        sys.exit()

    pygame.display.update()
    FramePerSec.tick(FPS)
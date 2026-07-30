import pygame
import sys

pygame.init()

# ----------------------------
# Configuration
# ----------------------------
WIDTH = 300
HEIGHT = 180
FPS = 60

DIGIT_WIDTH = 70
DIGIT_HEIGHT = 100

BG = (20, 20, 20)
TEXT = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Odometer Animation")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 80, bold=True)


class OdometerDigit:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.current = 0
        self.next = 0

        self.progress = 1.0
        self.speed = 4.0

        self.animating = False

    def set_digit(self, digit):
        if digit != self.current:
            self.next = digit
            self.progress = 0
            self.animating = True

    def update(self, dt):
        if self.animating:
            self.progress += self.speed * dt

            if self.progress >= 1:
                self.progress = 1
                self.current = self.next
                self.animating = False

    def draw(self, surface):

        clip = pygame.Rect(self.x, self.y, DIGIT_WIDTH, DIGIT_HEIGHT)
        old_clip = surface.get_clip()
        surface.set_clip(clip)

        offset = self.progress * DIGIT_HEIGHT

        # Current digit slides upward
        img1 = font.render(str(self.current), True, TEXT)
        r1 = img1.get_rect(center=(self.x + DIGIT_WIDTH//2,
                                  self.y + DIGIT_HEIGHT//2 - offset))

        # Next digit enters from below
        img2 = font.render(str(self.next), True, TEXT)
        r2 = img2.get_rect(center=(self.x + DIGIT_WIDTH//2,
                                  self.y + DIGIT_HEIGHT//2 + DIGIT_HEIGHT - offset))

        surface.blit(img1, r1)
        surface.blit(img2, r2)

        surface.set_clip(old_clip)

        pygame.draw.rect(surface, (120,120,120),
                         (self.x, self.y, DIGIT_WIDTH, DIGIT_HEIGHT), 2)


# --------------------------------------
# Create two digits
# --------------------------------------

tens = OdometerDigit(70, 40)
ones = OdometerDigit(150, 40)

number = 0

CHANGE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_EVENT, 1000)

running = True

while running:

    dt = clock.tick(FPS) / 1000

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == CHANGE_EVENT:

            number = (number + 1) % 100

            tens.set_digit(number // 10)
            ones.set_digit(number % 10)

    tens.update(dt)
    ones.update(dt)

    screen.fill(BG)

    tens.draw(screen)
    ones.draw(screen)

    pygame.display.flip()

pygame.quit()
sys.exit()

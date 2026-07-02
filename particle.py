import pygame
import random
import math
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Particle Effects")

# Define constants for different effects
RAIN, SNOW, FIREWORK, FOG, FLAME, EXPLOSION = range(6)
current_effect = RAIN
is_mouse_pressed = False
mouse_x, mouse_y = 0, 0

class Particle:
    def __init__(self, x, y, effect_type):
        self.x = x
        self.y = y
        self.effect_type = effect_type
        self.initialize_particle()

    def initialize_particle(self):
        if self.effect_type == RAIN:
            self.vx = 0
            self.vy = random.uniform(4, 10)
            self.size = 1
            self.color = (0, 0, 255)
        elif self.effect_type == SNOW:
            self.vx = 0
            self.vy = random.uniform(1, 3)
            self.size = random.randint(2, 5)
            self.color = (255, 255, 255)
        elif self.effect_type == FIREWORK:
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 5)
            self.vx = speed * math.cos(angle)
            self.vy = speed * math.sin(angle)
            self.size = 3
            self.color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
            self.lifetime = random.randint(40, 100)
        elif self.effect_type == FOG:
            self.vx = random.uniform(-1, 1)
            self.vy = random.uniform(-0.5, 0.5)
            self.size = random.randint(5, 10)
            self.color = (200, 200, 200, random.randint(50, 150))
        elif self.effect_type == FLAME:
            self.vx = random.uniform(-1, 1)
            self.vy = random.uniform(-3, -1)
            self.size = random.randint(2, 4)
            self.color = (random.randint(200, 255), random.randint(50, 100), 0)
            self.lifetime = random.randint(20, 40)
        elif self.effect_type == EXPLOSION:
            self.vx = random.uniform(-2, 2)
            self.vy = random.uniform(-2, 2)
            self.size = 3
            self.color = (random.randint(200, 255), random.randint(0, 100), 0)
            self.lifetime = random.randint(20, 60)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        if hasattr(self, 'lifetime'):
            self.lifetime -= 1

    def draw(self, surface):
        if hasattr(self, 'lifetime') and self.lifetime <= 0:
            return
        if self.effect_type == FOG:
            fog_surface = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            pygame.draw.circle(fog_surface, self.color, (self.size // 2, self.size // 2), self.size // 2)
            surface.blit(fog_surface, (int(self.x), int(self.y)))
        else:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

def main():
    global current_effect, is_mouse_pressed, mouse_x, mouse_y
    clock = pygame.time.Clock()
    particles = []

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                is_mouse_pressed = True
                mouse_x, mouse_y = event.pos
            elif event.type == pygame.MOUSEBUTTONUP:
                is_mouse_pressed = False
            elif event.type == pygame.MOUSEMOTION and is_mouse_pressed:
                mouse_x, mouse_y = event.pos
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    current_effect = RAIN
                elif event.key == pygame.K_2:
                    current_effect = SNOW
                elif event.key == pygame.K_3:
                    current_effect = FIREWORK
                elif event.key == pygame.K_4:
                    current_effect = FOG
                elif event.key == pygame.K_5:
                    current_effect = FLAME
                elif event.key == pygame.K_6:
                    current_effect = EXPLOSION

        if is_mouse_pressed:
            particles.extend([Particle(mouse_x, mouse_y, current_effect) for _ in range(10)])

        screen.fill((0, 0, 0))
        for p in particles[:]:
            p.update()
            p.draw(screen)
            if hasattr(p, 'lifetime') and p.lifetime <= 0:
                particles.remove(p)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()

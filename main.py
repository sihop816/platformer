import pygame
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
GRAVITY = 0.5
PLAYER_JUMP_STRENGTH = 10

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Set up the display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Platformer Game")

# Clock
clock = pygame.time.Clock()

# Player class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT - 70)
        self.change_x = 0
        self.change_y = 0
        self.score = 0

    def update(self):
        self.calc_gravity()
        self.rect.x += self.change_x
        self.rect.y += self.change_y
        
        # Check for collision with platforms
        self.check_platforms()

        # Reset horizontal movement
        if self.rect.x < 0 or self.rect.x > WIDTH - 50:
            self.change_x *= -1
        
        # Reset vertical movement if on ground
        if self.rect.y >= HEIGHT - 50:
            self.change_y = 0

    def calc_gravity(self):
        self.change_y += GRAVITY
        if self.rect.y >= HEIGHT - 50:
            self.change_y = 0
            self.rect.y = HEIGHT - 50

    def jump(self):
        if self.rect.y >= HEIGHT - 50:
            self.change_y = -PLAYER_JUMP_STRENGTH

# Platform class
class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

# Game loop
def main():
    player = Player()
    
    # Create platforms
    platforms = pygame.sprite.Group()
    for i in range(0, WIDTH, 200):
        p = Platform(i, HEIGHT - 30, 200, 20)
        platforms.add(p)

    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)
    all_sprites.add(platforms)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player.change_x = -5
                if event.key == pygame.K_RIGHT:
                    player.change_x = 5
                if event.key == pygame.K_UP:
                    player.jump()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    player.change_x = 0

        all_sprites.update()
        
        # Drawing
        screen.fill(WHITE)
        all_sprites.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()
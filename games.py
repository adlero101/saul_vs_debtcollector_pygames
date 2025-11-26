import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

# --- PLAYER SETUP ---
player_img = pygame.image.load("asset/saul.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (player_img.get_width() * 0.2, player_img.get_height() * 0.2))
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
player_speed = 300

# --- ENEMY SETUP ---
enemies = []
enemy_speed = 120
spawn_timer = 0
spawn_delay = 2  # spawn new enemy every 2 seconds

# --- GAME SETUP ---
running = True
dt = 0
survival_time = 0
font = pygame.font.Font(None, 50)

def spawn_enemy():
    # spawn enemy at random edge of screen
    side = random.choice(["top", "bottom", "left", "right"])
    if side == "top":
        pos = pygame.Vector2(random.randint(0, screen.get_width()), -20)
    elif side == "bottom":
        pos = pygame.Vector2(random.randint(0, screen.get_width()), screen.get_height() + 20)
    elif side == "left":
        pos = pygame.Vector2(-20, random.randint(0, screen.get_height()))
    else:
        pos = pygame.Vector2(screen.get_width() + 20, random.randint(0, screen.get_height()))

    enemies.append(pos)

def draw_text(text, x, y):
    img = font.render(text, True, (0, 0, 0))
    screen.blit(img, (x, y))

# --- GAME LOOP ---
game_over = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_over and event.type == pygame.KEYDOWN:
            # restart game
            enemies = []
            player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
            survival_time = 0
            spawn_timer = 0
            game_over = False

    keys = pygame.key.get_pressed()
    if not game_over:
        if keys[pygame.K_w]: player_pos.y -= player_speed * dt
        if keys[pygame.K_s]: player_pos.y += player_speed * dt
        if keys[pygame.K_a]: player_pos.x -= player_speed * dt
        if keys[pygame.K_d]: player_pos.x += player_speed * dt

    # --- UPDATE ---
    if not game_over:
        survival_time += dt
        spawn_timer += dt

        if spawn_timer >= spawn_delay:
            spawn_enemy()
            spawn_timer = 0

        # move enemies toward player
        for e in enemies:
            direction = player_pos - e
            if direction.length() != 0:
                direction = direction.normalize()
            e += direction * enemy_speed * dt

        # collision check
        for e in enemies:
            if player_pos.distance_to(e) < 40:  # player size check
                game_over = True

    # --- DRAW ---
    screen.fill("white")

    # draw player
    screen.blit(player_img, player_pos)

    # draw enemies
    for e in enemies:
        pygame.draw.circle(screen, "red", e, 20)

    # draw timer
    draw_text(f"Survive: {survival_time:.1f}s", 20, 20)

    if game_over:
        draw_text("GAME OVER! Press any key to retry.", 350, 300)

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()

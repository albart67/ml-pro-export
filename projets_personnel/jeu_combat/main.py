import pygame
import os

pygame.init()

# --- CONFIG ---
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animation 2D Street Fighter Style")
clock = pygame.time.Clock()

# ---- Load full sprite sheet ----
sprite_sheet_path = os.path.join("sprites", "/home/alain/ML-PRO/formation_ml_pro/projets_personnel/jeu_combat/ChatGPT Image 15 nov. 2025, 20_20_34.png")
sheet = pygame.image.load(sprite_sheet_path).convert_alpha()

sheet_width = sheet.get_width()
sheet_height = sheet.get_height()

cols = 3   # nombre de colonnes
rows = 4   # nombre de lignes

frame_width = sheet_width // cols
frame_height = sheet_height // rows

# Découpe le sprite sheet en 12 frames
frames = []
for y in range(rows):
    for x in range(cols):
        frame = sheet.subsurface(
            (x * frame_width, y * frame_height, frame_width, frame_height)
        )
        frames.append(frame)

# Organisation des animations
idle_frames = frames[0:3]       # Ligne 1
walk_frames = frames[3:6]       # Ligne 2
run_frames = frames[6:9]        # Ligne 3
attack_frames = frames[9:12]    # Ligne 4

# --- PLAYER STATE ---
x, y = 100, 350
vx = 0
vy = 0
speed = 5
gravity = 0.6
on_ground = True
facing_right = True
frame_index = 0
state = "idle"

def get_frames(state):
    if state == "idle":
        return idle_frames
    if state == "walk":
        return walk_frames
    if state == "run":
        return run_frames
    if state == "attack":
        return attack_frames

running = True
while running:
    for evt in pygame.event.get():
        if evt.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # --- mouvement horizontal ---
    vx = 0
    if keys[pygame.K_LEFT]:
        vx = -speed
        facing_right = False
    elif keys[pygame.K_RIGHT]:
        vx = speed
        facing_right = True

    # --- saut ---
    if keys[pygame.K_SPACE] and on_ground:
        vy = -12
        on_ground = False
        state = "jump"

    # --- attaque ---
    if keys[pygame.K_a]:
        state = "attack"
    else:
        if not on_ground:
            state = "jump"
        elif vx != 0:
            state = "walk"
        else:
            state = "idle"

    # --- update position ---
    x += vx
    vy += gravity
    y += vy

    if y >= 350:
        y = 350
        vy = 0
        on_ground = True

    # --- animation frames ---
    anim = get_frames(state)
    frame_index += 0.15 if state != "attack" else 0.3

    if frame_index >= len(anim):
        frame_index = 0

    img = anim[int(frame_index)]

    if not facing_right:
        img = pygame.transform.flip(img, True, False)

    # --- DRAW ---
    screen.fill((30, 30, 30))
    screen.blit(img, (x, y))
    pygame.display.update()
    clock.tick(60)

pygame.quit()

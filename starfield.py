import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE, vsync=1)
pygame.display.set_caption("XP Starfield - Interactive")

clock = pygame.time.Clock()

STAR_COUNT = 600
SPEED = 300.0
MAX_DEPTH = 3000.0

# State variables
motion_blur = False
autopilot = False

# Autopilot variables
target_speed = SPEED
autopilot_timer = 0.0
AUTOPILOT_INTERVAL = 10.0
MIN_AUTOPILOT_SPEED = 50.0
MAX_AUTOPILOT_SPEED = 25000.0  # Extremely high upper limit
SMOOTHING_FACTOR = 0.5         # Controls how fast it transitions to the target speed

stars = []

def get_random_speed():
    # Calculates a log-distributed random speed
    min_log = math.log(MIN_AUTOPILOT_SPEED)
    max_log = math.log(MAX_AUTOPILOT_SPEED)
    return math.exp(random.uniform(min_log, max_log))

def reset_star(star):
    star[0] = random.uniform(-WIDTH, WIDTH)
    star[1] = random.uniform(-HEIGHT, HEIGHT)
    star[2] = MAX_DEPTH

def create_star():
    x = random.uniform(-WIDTH, WIDTH)
    y = random.uniform(-HEIGHT, HEIGHT)
    z = random.uniform(1, MAX_DEPTH)
    return [x, y, z]

for _ in range(STAR_COUNT):
    stars.append(create_star())

running = True

while running:
    dt = clock.tick() / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = event.w, event.h

        # --- CONTROLS ---
        elif event.type == pygame.MOUSEWHEEL:
            # Disable autopilot if user manually scrolls
            if autopilot:
                autopilot = False
                print("Autopilot OFF (Manual override)")

            SPEED += event.y * 50
            SPEED = max(0, SPEED)

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                # Left click: Toggle motion blur
                motion_blur = not motion_blur
            elif event.button == 2:
                # Middle click: Toggle fullscreen
                pygame.display.toggle_fullscreen()
            elif event.button == 3:
                # Right click: Toggle autopilot
                autopilot = not autopilot
                if autopilot:
                    print("Autopilot ON")
                    target_speed = get_random_speed()
                    autopilot_timer = 0.0
                    print(f"Target Speed changed to: {target_speed:.2f}")
                else:
                    print("Autopilot OFF")

    # --- AUTOPILOT LOGIC ---
    if autopilot:
        autopilot_timer += dt

        # Change target speed every 10 seconds
        if autopilot_timer >= AUTOPILOT_INTERVAL:
            autopilot_timer = 0.0
            target_speed = get_random_speed()
            print(f"Target Speed changed to: {target_speed:.2f}")

        # Smoothly adjust current SPEED towards target_speed
        SPEED += (target_speed - SPEED) * SMOOTHING_FACTOR * dt
        # Ensure it doesn't drop below 0
        SPEED = max(0, SPEED)

    screen.fill((0, 0, 0))

    cx = WIDTH // 2
    cy = HEIGHT // 2
    fov = WIDTH / 2

    for star in stars:
        star[2] -= SPEED * dt

        if star[2] <= 0:
            reset_star(star)
            continue

        # Calculate current 2D position
        sx = int(cx + (star[0] / star[2]) * fov)
        sy = int(cy + (star[1] / star[2]) * fov)

        if sx < 0 or sx >= WIDTH or sy < 0 or sy >= HEIGHT:
            reset_star(star)
            continue

        depth_ratio = 1 - (star[2] / MAX_DEPTH)
        brightness = int(255 * depth_ratio)
        brightness = max(0, min(255, brightness))
        color = (brightness, brightness, brightness)

        size = max(1, int(4 * depth_ratio))

        # --- MOTION BLUR LOGIC ---
        if motion_blur and SPEED > 0:
            BLUR_STRETCH = 4.0

            tail_z = star[2] + (SPEED * dt * BLUR_STRETCH)
            tail_sx = int(cx + (star[0] / tail_z) * fov)
            tail_sy = int(cy + (star[1] / tail_z) * fov)

            pygame.draw.line(screen, color, (tail_sx, tail_sy), (sx, sy), size)
        else:
            pygame.draw.rect(screen, color, (sx, sy, size, size))

    pygame.display.flip()

pygame.quit()

import pygame
import random
import math

pygame.init()

# =========================
# WINDOW
# =========================

WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("3D CYBER SNAKE")

clock = pygame.time.Clock()

# =========================
# COLORS
# =========================

BLACK = (5, 5, 15)
GRID = (15, 20, 40)

NEON_GREEN = (57, 255, 20)
NEON_BLUE = (0, 200, 255)
NEON_PINK = (255, 20, 147)

RED = (255, 60, 60)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

# =========================
# FONTS
# =========================

title_font = pygame.font.SysFont("Arial", 65, bold=True)
font = pygame.font.SysFont("Arial", 30)
small_font = pygame.font.SysFont("Arial", 22)

# =========================
# GAME
# =========================

CELL = 30

snake = [(300, 300)]

dx, dy = CELL, 0

food = (600, 300)

score = 0
combo = 1
speed = 12

particles = []

# =========================
# FOOD
# =========================

def spawn_food():

    return (
        random.randint(2, 35) * CELL,
        random.randint(4, 24) * CELL
    )

# =========================
# PARTICLES
# =========================

def create_particles(x, y, color):

    for _ in range(25):

        particles.append([
            x,
            y,
            random.uniform(-4, 4),
            random.uniform(-4, 4),
            random.randint(4, 8),
            color
        ])

# =========================
# 3D GLOW SPHERE
# =========================

def draw_3d_ball(x, y, radius, base_color):

    # SHADOW
    pygame.draw.circle(
        screen,
        (0, 0, 0),
        (x + 5, y + 6),
        radius + 2
    )

    # OUTER GLOW
    for i in range(12):

        glow_surface = pygame.Surface(
            (radius * 6, radius * 6),
            pygame.SRCALPHA
        )

        alpha = max(5, 60 - i * 4)

        pygame.draw.circle(
            glow_surface,
            (*base_color, alpha),
            (radius * 3, radius * 3),
            radius + i
        )

        screen.blit(
            glow_surface,
            (x - radius * 3, y - radius * 3)
        )

    # MAIN BODY
    pygame.draw.circle(
        screen,
        base_color,
        (x, y),
        radius
    )

    # INNER SHADING
    pygame.draw.circle(
        screen,
        (
            max(base_color[0]-40,0),
            max(base_color[1]-40,0),
            max(base_color[2]-40,0)
        ),
        (x + 4, y + 4),
        radius - 3
    )

    # HIGHLIGHT
    pygame.draw.circle(
        screen,
        WHITE,
        (x - 5, y - 5),
        radius // 3
    )

# =========================
# INTRO SCREEN
# =========================

intro = True

while intro:

    screen.fill(BLACK)

    # Perspective Grid
    for y in range(0, HEIGHT, 40):

        pygame.draw.line(
            screen,
            GRID,
            (0, y),
            (WIDTH, y)
        )

    for x in range(0, WIDTH, 40):

        pygame.draw.line(
            screen,
            GRID,
            (x, 0),
            (x, HEIGHT)
        )

    title = title_font.render(
        "3D CYBER SNAKE",
        True,
        NEON_GREEN
    )

    creator = font.render(
        "Created By Jayvardhan Singh | BCA Student",
        True,
        NEON_BLUE
    )

    start = small_font.render(
        "PRESS ANY KEY TO START",
        True,
        YELLOW
    )

    screen.blit(title, (WIDTH//2 - 280, 250))
    screen.blit(creator, (WIDTH//2 - 230, 370))
    screen.blit(start, (WIDTH//2 - 120, 500))

    pygame.display.update()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:
            intro = False

# =========================
# MAIN GAME LOOP
# =========================

running = True

while running:

    screen.fill(BLACK)

    # CYBER GRID
    for y in range(0, HEIGHT, 40):

        pygame.draw.line(
            screen,
            GRID,
            (0, y),
            (WIDTH, y)
        )

    for x in range(0, WIDTH, 40):

        pygame.draw.line(
            screen,
            GRID,
            (x, 0),
            (x, HEIGHT)
        )

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP] and dy == 0:
        dx, dy = 0, -CELL

    if keys[pygame.K_DOWN] and dy == 0:
        dx, dy = 0, CELL

    if keys[pygame.K_LEFT] and dx == 0:
        dx, dy = -CELL, 0

    if keys[pygame.K_RIGHT] and dx == 0:
        dx, dy = CELL, 0

    # MOVE
    head = (
        snake[0][0] + dx,
        snake[0][1] + dy
    )

    # COLLISION
    if (
        head[0] < 0 or
        head[0] >= WIDTH or
        head[1] < 70 or
        head[1] >= HEIGHT or
        head in snake
    ):

        over = title_font.render(
            "GAME OVER",
            True,
            RED
        )

        screen.blit(over, (WIDTH//2 - 180, HEIGHT//2))

        pygame.display.update()

        pygame.time.delay(3000)

        break

    snake.insert(0, head)

    # FOOD
    if head == food:

        score += 10 * combo

        create_particles(food[0], food[1], RED)

        food = spawn_food()

    else:
        snake.pop()

    # DRAW FOOD
    draw_3d_ball(
        food[0] + 15,
        food[1] + 15,
        13,
        RED
    )

    # DRAW SNAKE
    for i, segment in enumerate(snake):

        pulse = int(
            math.sin(
                pygame.time.get_ticks() * 0.01 + i
            ) * 2
        )

        radius = 15 + pulse

        # HEAD
        if i == 0:

            draw_3d_ball(
                segment[0] + 15,
                segment[1] + 15,
                radius,
                NEON_GREEN
            )

            # EYES
            pygame.draw.circle(
                screen,
                WHITE,
                (segment[0] + 10, segment[1] + 10),
                4
            )

            pygame.draw.circle(
                screen,
                WHITE,
                (segment[0] + 20, segment[1] + 10),
                4
            )

        else:

            draw_3d_ball(
                segment[0] + 15,
                segment[1] + 15,
                radius,
                NEON_BLUE
            )

    # PARTICLES
    for particle in particles[:]:

        particle[0] += particle[2]
        particle[1] += particle[3]

        particle[4] -= 0.15

        pygame.draw.circle(
            screen,
            particle[5],
            (int(particle[0]), int(particle[1])),
            int(particle[4])
        )

        if particle[4] <= 0:
            particles.remove(particle)

    # HUD
    pygame.draw.rect(
        screen,
        (10, 10, 30),
        (0, 0, WIDTH, 70)
    )

    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    combo_text = font.render(
        f"Combo x{combo}",
        True,
        NEON_PINK
    )

    creator = small_font.render(
        "Created By Jayvardhan Singh",
        True,
        NEON_BLUE
    )

    screen.blit(score_text, (20, 20))
    screen.blit(combo_text, (250, 20))
    screen.blit(creator, (850, 25))

    pygame.display.update()

    clock.tick(speed)

pygame.quit()
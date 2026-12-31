import pygame, random

pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
W, H = screen.get_size()
font = pygame.font.Font(None, W // 12)
clock = pygame.time.Clock()
horizon = H * 0.3

def project(x, z):
    return W / 2 + x * W * 0.4 / z, horizon + H * 0.5 / z

def new_item(z):
    return [random.uniform(-1, 1), z, random.random() < 0.6]

def reset():
    return 0.0, 0, False, [new_item(4 + i * 1.5) for i in range(6)]

px, score, over, items = reset()
running = True

while running:
    dt = min(clock.tick(60) / 1000, 0.05)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == pygame.MOUSEBUTTONDOWN and over:
            px, score, over, items = reset()

    if not over:
        if pygame.mouse.get_pressed()[0]:
            step = -1.8 if pygame.mouse.get_pos()[0] < W / 2 else 1.8
            px = max(-1, min(1, px + step * dt))
        for item in items:
            item[1] -= (2 + score * 0.1) * dt
            if item[1] <= 1:
                if abs(item[0] - px) < 0.3:
                    if item[2]:
                        score += 1
                    else:
                        over = True
                item[:] = new_item(10)

    screen.fill((15, 25, 55))
    for side in (-1.3, 1.3):
        pygame.draw.line(screen, (90, 120, 200), project(side, 10), project(side, 0.8), 5)

    for x, z, good in sorted(items, key=lambda i: -i[1]):
        sx, sy = project(x, z)
        r = int(W * 0.07 / z)
        color = (255, 210, 60) if good else (255, 80, 100)
        pygame.draw.circle(screen, color, (int(sx), int(sy)), r)

    sx, sy = project(px, 1)
    size = W * 0.14
    pygame.draw.rect(screen, (50, 220, 170), (sx - size / 2, sy - size / 2, size, size))

    text = f"Game over! Score: {score} - Tap" if over else f"Score: {score}"
    screen.blit(font.render(text, True, (255, 255, 255)), (30, 60))
    pygame.display.flip()

pygame.quit()

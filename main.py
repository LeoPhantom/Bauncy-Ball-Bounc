import pygame 
import sys

SCORE = 0

# starting positions
position_Y = 680
position_X = 600
#ball_x = 720 / 2
#ball_y = 1280 / 2 

#ball_move_down = True
#ball_move_up = False

ball_direction = 1  # 1 = down, -1 = up
ball_speed = 5


pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)  # font name + size

# Paddle surface + rect
rect_surface = pygame.image.load("bar.png").convert_alpha()
#rect_surface.fill((0, 0, 255)) 
rect_rect = rect_surface.get_rect(topleft=(position_X, position_Y))

# Ball surface + rect
ball_surface = pygame.image.load("ball.png").convert_alpha()
#ball_surface.fill((0, 0, 0))
ball_rect = ball_surface.get_rect(center=(1280/2, 720/2))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_d]:
        rect_rect.x += 5
    if keys[pygame.K_a]:
        rect_rect.x -= 5

    # Keep paddle inside screen
    if rect_rect.x < 0:
        rect_rect.x = 0
    if rect_rect.x > 1280 - rect_rect.width:
        rect_rect.x = 1280 - rect_rect.width

    
    # Move ball

    ball_rect.y += ball_direction * ball_speed

    # Bounce
    if rect_rect.colliderect(ball_rect):
        ball_direction = -1
        SCORE += 10
    if ball_rect.top <= 0:
        ball_direction = 1
    if ball_rect.bottom >= 720:
        ball_rect.center = (1280/2, 720/2)
        ball_direction = 1
    
    #if ball_rect.y < 1280:
     #    ball_rect.y += 5 

    screen.fill((255, 255, 255))  # White background
    screen.blit(rect_surface, rect_rect)
    screen.blit(ball_surface, ball_rect)
    # Create text surface
    score_surface = font.render(f"Score: {SCORE}", True, (0, 0, 0))  # black text
    # Draw it on screen at top-left
    screen.blit(score_surface, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

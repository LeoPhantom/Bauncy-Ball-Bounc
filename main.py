import pygame 
import sys

SCORE = 0

# starting positions
position_Y = 680
position_X = 600
ball_x = 720 / 2
ball_y = 1280 / 2 

ball_move_down = True
ball_move_up = False

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

# Paddle surface + rect
rect_surface = pygame.Surface((90, 20), pygame.SRCALPHA)
rect_surface.fill((0, 0, 255)) 
rect_rect = rect_surface.get_rect(topleft=(position_X, position_Y))

# Ball surface + rect
ball_surface = pygame.Surface((20, 20), pygame.SRCALPHA)
ball_surface.fill((0, 0, 0))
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

    if ball_move_down == True: 
        ball_rect.y +=5
        ball_move_up = False

    if ball_move_up == True:
        ball_rect.y -=5
        ball_move_down = False

    # Collision detection
    if rect_rect.colliderect(ball_rect) :
        print("Detected ")
        ball_move_up = True
        ball_move_down = False
        print(ball_move_up)
    if ball_rect.y < 0:
        print("Top touch detected")
        ball_move_up = False
        ball_move_down = True 
    if ball_rect.y > 720 - ball_rect.height:
        print("oops you lost the balls")
        ball_rect.center = (1280/2, 720/2)  # reset to middle
        ball_move_down = True
        ball_move_up = False
    
    #if ball_rect.y < 1280:
     #    ball_rect.y += 5 

    screen.fill((255, 255, 255))  # White background
    screen.blit(rect_surface, rect_rect)
    screen.blit(ball_surface, ball_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

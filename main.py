import pygame 
import random
import sys
import time

def start_menu(screen, clock):
    font_title = pygame.font.SysFont(None, 80)
    font_instr = pygame.font.SysFont(None, 40)

    waiting = True
    while waiting:
        screen.fill((255, 255, 255))  # White background

        # Draw title
        title_surface = font_title.render("Bouncing Ball Game", True, (0, 0, 0))
        title_rect = title_surface.get_rect(center=(1280//2, 200))
        screen.blit(title_surface, title_rect)

        # Draw instruction
        instr_surface = font_instr.render("Press ENTER to start", True, (0, 0, 0))
        instr_rect = instr_surface.get_rect(center=(1280//2, 400))
        screen.blit(instr_surface, instr_rect)

        pygame.display.flip()
        clock.tick(60)

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    waiting = False

def end_game(screen, clock, score):
    font_title = pygame.font.SysFont(None, 80)
    font_instr = pygame.font.SysFont(None, 40)

    waiting = True
    while waiting:
        screen.fill((255, 255, 255))  # White background

        # Draw title
        title_surface = font_title.render("Game Over", True, (0, 0, 0))
        title_rect = title_surface.get_rect(center=(1280//2, 200))
        screen.blit(title_surface, title_rect)

        # Show final score
        score_surface = font_instr.render(f"Your Score: {score}", True, (0, 0, 0))
        score_rect = score_surface.get_rect(center=(1280//2, 300))
        screen.blit(score_surface, score_rect)

        # Draw instruction
        instr_surface = font_instr.render("Press ENTER to Restart, Q to Quit", True, (0, 0, 0))
        instr_rect = instr_surface.get_rect(center=(1280//2, 400))
        screen.blit(instr_surface, instr_rect)

        pygame.display.flip()
        clock.tick(60)

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    waiting = False
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


SCORE = 0

last_hart_spawn = time.time()
hart_spawn_interval = 5
# starting positions
position_Y = 680
position_X = 600
#ball_x = 720 / 2
#ball_y = 1280 / 2 

hart_position_y = random.choice([1 , 250]) 
hart_position_x = random.choice([1 , 710]) 
#ball_move_down = True
#ball_move_up = False

ball_direction_v = 1  # 1 = down, -1 = up
ball_direction_h = random.choice([-1, 1])  # 1 = right -1 = left
ball_speed = 5

lives = 1


pygame.init()
pygame.mixer.init()

hit_sound = pygame.mixer.Sound("hit_ball.wav")  # or "hit.ogg", any short sound file

screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)  # font name + size

start_menu(screen, clock)  # Show menu first

# Paddle surface + rect
rect_surface = pygame.image.load("bar.png").convert_alpha()
#rect_surface.fill((0, 0, 255)) 
rect_rect = rect_surface.get_rect(topleft=(position_X, position_Y))

#hart surface + rect
hart_surface = pygame.image.load("hart.png").convert_alpha()
#rect_surface.fill((0, 0, 255)) 
hart_rect = hart_surface.get_rect(topleft=(hart_position_x, hart_position_y))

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
        rect_rect.x += 10
    if keys[pygame.K_a]:
        rect_rect.x -= 10

    # Keep paddle inside screen
    if rect_rect.x < 0:
        rect_rect.x = 0
    if rect_rect.x > 1280 - rect_rect.width:
        rect_rect.x = 1280 - rect_rect.width

    
    # Move ball

    ball_rect.y += ball_direction_v * ball_speed
    ball_rect.x += ball_direction_h * ball_speed

    # Bounce
    if rect_rect.colliderect(ball_rect):
        ball_direction_v = -1  # always bounce up
        SCORE += 10
        hit_sound.play()
        # Calculate horizontal variation based on where it hits the paddle
        paddle_center = rect_rect.centerx
        ball_center = ball_rect.centerx
        offset = ball_center - paddle_center

        # scale offset to a direction (-1 = left, 1 = right)
        if offset < 0:
            ball_direction_h = -1
        elif offset > 0:
            ball_direction_h = 1
        else:
            # hit exact center
            ball_direction_h = random.choice([-1, 1])
           
        
    if ball_rect.top <= 0:
        ball_direction_v = 1
    if ball_rect.bottom >= 720:
        ball_rect.center = (1280/2, 720/2) 
        ball_direction_v = 1
        ball_direction_h = random.choice([-1, 1])
        lives -= 1
    if ball_rect.left <=0:
        ball_direction_h = 1
    if ball_rect.right >=1280:
        ball_direction_h = -1
    
    if ball_rect.colliderect(hart_rect):
    
     SCORE += 20
     lives +=1
     hart_position_x = random.randint(0, 1280 - hart_rect.width)
     hart_position_y = random.randint(0, 600 - hart_rect.height)
     hart_rect.topleft = (hart_position_x, hart_position_y)
     


    if SCORE > 50 :
        ball_speed = 5 + SCORE // 50
    #if ball_rect.y < 1280:
     #    ball_rect.y += 5 

    if time.time() - last_hart_spawn > hart_spawn_interval:
        hart_position_x = random.randint(0, 1280 - hart_rect.width)
        hart_position_y = random.randint(0, 600 - hart_rect.height)
        hart_rect.topleft = (hart_position_x, hart_position_y)
        last_hart_spawn = time.time()

    if lives < 0:
        print("Game over")
        end_game(screen,clock,SCORE)
        SCORE = 0
        lives = 1
        ball_rect.center = (1280/2, 720/2)
        ball_direction_v = 1
        ball_direction_h = random.choice([-1, 1])

    screen.fill((255, 255, 255))  # White background
    screen.blit(rect_surface, rect_rect)
    screen.blit(ball_surface, ball_rect)
    screen.blit(hart_surface, hart_rect)
    # Create text surface
    score_surface = font.render(f"Score: {SCORE}", True, (0, 0, 0))  # black text
    # Draw it on screen at top-left
    screen.blit(score_surface, (10, 10))
    # Draw lives
    lives_surface = font.render(f"Lives: {lives}", True, (255, 0, 0))
    screen.blit(lives_surface, (10, 40))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

import pygame
import random

pygame.init()


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (220,50,50)
GREEN = (50,180,50)
BLUE = (50,100,220)
YELLOW = (240,200,50)
COLORS = [RED,GREEN,BLUE,YELLOW]


game_state = {
    "score": 0,
    "lives": 3,
    "level": 1,
    "game_over": False,
    "fall_speed": 3
}


basket_width = 120
basket_height = 20
basket_x = SCREEN_WIDTH//2 - basket_width//2
basket_y = SCREEN_HEIGHT - 50
basket_speed = 8


falling_objects = []

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Catch the Falling Objects")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial",28)
big_font = pygame.font.SysFont("Arial",52)


def create_object():

    obj = {
        "x": random.randint(0, SCREEN_WIDTH-30),
        "y": 0,
        "color": random.choice(COLORS),
        "size": 20
    }
    return obj


def reset_game():
    global basket_x, falling_objects, game_state
    game_state["score"] = 0
    game_state["lives"] = 3
    game_state["level"] = 1
    game_state["game_over"] = False
    game_state["fall_speed"] = 3
    basket_x = SCREEN_WIDTH//2 - basket_width//2
    falling_objects = []


frame_count = 0
spawn_rate = 30

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_state["game_over"]:
                if event.key == pygame.K_r:
                    reset_game()
                elif event.key == pygame.K_q:
                    running = False

    if not game_state["game_over"]:

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            basket_x -= basket_speed
        if keys[pygame.K_RIGHT]:
            basket_x += basket_speed


        if basket_x < 0:
            basket_x = 0
        if basket_x + basket_width > SCREEN_WIDTH:
            basket_x = SCREEN_WIDTH - basket_width


        frame_count += 1
        if frame_count % spawn_rate == 0:
            falling_objects.append(create_object())


        objects_to_keep = []
        for obj in falling_objects:
            obj["y"] += game_state["fall_speed"]

            caught = (obj["y"]+obj["size"] >= basket_y and
                      obj["x"]+obj["size"] >= basket_x and
                      obj["x"] <= basket_x+basket_width)

            missed = obj["y"] > SCREEN_HEIGHT

            if caught:
                game_state["score"] += 1
                # increase difficulty every 5 points
                if game_state["score"] % 5 == 0:
                    game_state["fall_speed"] += 1
                    game_state["level"] += 1
            elif missed:
                game_state["lives"] -= 1
                if game_state["lives"] <= 0:
                    game_state["game_over"] = True
            else:
                objects_to_keep.append(obj)

        falling_objects = objects_to_keep


        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, (basket_x, basket_y, basket_width, basket_height))

        for obj in falling_objects:
            pygame.draw.circle(screen, obj["color"], (obj["x"]+obj["size"], obj["y"]+obj["size"]), obj["size"])

        score_text = font.render(f"Score: {game_state['score']}", True, WHITE)
        lives_text = font.render(f"Lives: {game_state['lives']}", True, RED)
        level_text = font.render(f"Level: {game_state['level']}", True, YELLOW)
        screen.blit(score_text, (10,10))
        screen.blit(lives_text, (10,45))
        screen.blit(level_text, (10,80))

    else:
        screen.fill(BLACK)
        game_over_text = big_font.render("GAME OVER", True, RED)
        score_text = font.render(f"Final Score: {game_state['score']}", True, WHITE)
        restart_text = font.render("Press R to Restart or Q to Quit", True, YELLOW)
        screen.blit(game_over_text, (SCREEN_WIDTH//2 - game_over_text.get_width()//2, 200))
        screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, 290))
        screen.blit(restart_text, (SCREEN_WIDTH//2 - restart_text.get_width()//2, 360))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
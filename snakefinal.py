
import pygame
import sys
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
BLOCK_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ADITYA's SNAKE GAME")

black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)
white = (255, 255, 255)

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 30)


def generate_food(snake_body):
    while True:
        food_x = random.randint(0, (WIDTH // BLOCK_SIZE) - 1) * BLOCK_SIZE
        food_y = random.randint(0, (HEIGHT // BLOCK_SIZE) - 1) * BLOCK_SIZE

        if [food_x, food_y] not in snake_body:
            return food_x, food_y


def show_message(message, color, y):
    text = font.render(message, True, color)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, y))


def game():

    x = 100
    y = 100

    snake_body = [[x, y]]

    direction = "RIGHT"
    next_direction = "RIGHT"

    speed = 10
    score = 0

    food_x, food_y = generate_food(snake_body)

    running = True
    game_over = False

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if not game_over:

                    if event.key == pygame.K_UP and direction != "DOWN":
                        next_direction = "UP"

                    elif event.key == pygame.K_DOWN and direction != "UP":
                        next_direction = "DOWN"

                    elif event.key == pygame.K_LEFT and direction != "RIGHT":
                        next_direction = "LEFT"

                    elif event.key == pygame.K_RIGHT and direction != "LEFT":
                        next_direction = "RIGHT"

                else:
                    if event.key == pygame.K_r:
                        game()
                        return

                    if event.key == pygame.K_ESCAPE:
                        running = False

        if not game_over:

            direction = next_direction

            if direction == "RIGHT":
                x += BLOCK_SIZE

            elif direction == "LEFT":
                x -= BLOCK_SIZE

            elif direction == "UP":
                y -= BLOCK_SIZE

            elif direction == "DOWN":
                y += BLOCK_SIZE

            new_head = [x, y]

            if (
                x < 0 or x >= WIDTH
                or y < 0 or y >= HEIGHT
            ):
                game_over = True

            eating_food = (x == food_x and y == food_y)

            if not game_over:

                if not eating_food:
                    snake_body.pop(0)

                if new_head in snake_body:
                    game_over = True

                else:
                    snake_body.append(new_head)

                if eating_food and not game_over:
                    score += 10
                    food_x, food_y = generate_food(snake_body)

        screen.fill(black)

        for block in snake_body:
            pygame.draw.rect(
                screen,
                green,
                (block[0], block[1], BLOCK_SIZE, BLOCK_SIZE)
            )

        pygame.draw.rect(
            screen,
            red,
            (food_x, food_y, BLOCK_SIZE, BLOCK_SIZE)
        )

        score_text = small_font.render(
            "Score: " + str(score), True, white
        )

        screen.blit(score_text, (10, 10))

        if game_over:
            show_message("GAME OVER!", red, HEIGHT // 2 - 40)
            show_message("Press R to Restart", white, HEIGHT // 2 + 10)
            show_message("Press ESC to Quit", white, HEIGHT // 2 + 50)

        pygame.display.update()

        clock.tick(speed)

    pygame.quit()
    sys.exit()


game()

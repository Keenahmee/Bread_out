import pygame
from brick import Brick
from ball import Ball
from paddle import Paddle
import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    base_path = Path(sys.argv[0]).parent
else:
    base_path = Path(__file__).parent

pygame.init()
icon = pygame.image.load(base_path / "favicon.ico")
pygame.display.set_icon(icon)
font = pygame.font.Font(None, 52)

FIELD_WIDTH = 840
FIELD_HEIGHT = 600
screen=pygame.display.set_mode((FIELD_WIDTH, FIELD_HEIGHT))
clock=pygame.time.Clock()
running=True
game_started = False
win = False
lose = False
bricks = None
ball = None
paddle = None
speed_multiplier = 1

def start_game():
    bricks = []
    levels = [3, 3, 2, 2, 1, 1] # the numbers hear are hps
    for row, hp in enumerate(levels): #row=index
        for col in range(10):
            bricks.append(
                Brick(col * 85, row * 35, hp)
            )

    ball=Ball(x=420,y=500)
    paddle=Paddle(395,580)
    return bricks,ball,paddle



dt = 0

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type== pygame.KEYDOWN:
            if not game_started and event.key == pygame.K_RETURN:
                bricks, ball, paddle = start_game()
                game_started=True
            elif lose and event.key == pygame.K_RETURN:
                bricks, ball, paddle = start_game()
                lose = False
            elif win and event.key == pygame.K_RETURN:
                bricks, ball, paddle = start_game()
                speed_multiplier *= 1.2
                ball.speed_x*=speed_multiplier
                ball.speed_y*=speed_multiplier
                win = False
    screen.fill("black")

    if not game_started:
        text = font.render("Press ENTER to start", True, "firebrick2")
        screen.blit(text, (250, 350))
        text2=font.render("Your goal is to escape outside the wall!", True, "white")
        screen.blit(text2, (50, 50))
        text3 = font.render(
            "So you don't need to destroy ALL the bricks.", True,
            "white")
        screen.blit(text3, (50, 100))
        text5 = font.render(
            "Every time you win, the speed increase!", True,
            "white")
        screen.blit(text5, (50, 150))
        text5 = font.render(
            "How long can you handle it?", True,
            "white")
        screen.blit(text5, (50, 200))
        text6 = font.render(
            "Good luck!", True,
            "white")
        screen.blit(text6, (50, 250))
    else:
        for brick in bricks:
            if brick.alive:
                if brick.hp == 3:
                    pygame.draw.rect(screen, "brown3", brick.rect)
                elif brick.hp == 2:
                    pygame.draw.rect(screen, "darkgoldenrod2", brick.rect)
                else:
                    pygame.draw.rect(screen, "chartreuse3", brick.rect)

        pygame.draw.rect(screen,"white",paddle.rect)
        ball.draw(screen)
        if lose:
            text = font.render("You lose! Press ENTER to play again", True, "royalblue2")
            screen.blit(text, (100, 400))
        elif win:
            text = font.render("Well done! Press ENTER to play again", True, "orchid3")
            screen.blit(text, (100, 400))


    if game_started and not win and not lose:
        ball.move(dt)

        if ball.rect.top <= 0:
            ball.stop()
            win = True

        if ball.rect.left <= 0 or ball.rect.right >= FIELD_WIDTH:
            ball.bounce_x()
        if ball.rect.bottom >= FIELD_HEIGHT:
            ball.stop()
            lose = True

        if ball.rect.colliderect(paddle.rect):
            ball.bounce_y()
        for brick in bricks:
            if brick.alive:
                if ball.rect.colliderect(brick.rect):
                    ball.bounce_y()
                    brick.hp -= 1
                    if brick.hp <= 0:
                        brick.alive = False
                    break

        if not win and not lose:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                paddle.move_left(dt)
            if keys[pygame.K_RIGHT]:
                paddle.move_right(dt)

            if pygame.mouse.get_focused():
                mouse_x, _ = pygame.mouse.get_pos()
                if pygame.mouse.get_rel() != (0, 0):
                    paddle.rect.centerx = mouse_x  # paddle's center x-coordinate is set directly to the mouse's x-coordinate.
            if paddle.rect.left < 0:  # so that the paddle doesn't go past the field edges
                paddle.rect.left = 0

            if paddle.rect.right > FIELD_WIDTH:
                paddle.rect.right = FIELD_WIDTH
    pygame.display.flip()  # NEW FRAME!
    dt = clock.tick(60) / 1000
pygame.quit()
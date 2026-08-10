import pygame
from brick import Brick
from ball import Ball
from paddle import Paddle
pygame.init()
font = pygame.font.Font(None, 52)

screen=pygame.display.set_mode((840, 600))
clock=pygame.time.Clock()
running=False
win = False
lose = False

bricks = []

levels = [3, 3, 2, 2, 1, 1] # the numbers hear are hps

for row, hp in enumerate(levels): #row=index
    for col in range(10):
        bricks.append(
            Brick(col * 85, row * 35, hp)
        )

ball=Ball(x=420,y=500)
paddle=Paddle(395,580)

dt = 0

for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_KP_ENTER:
            running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False



    screen.fill("black")
    for brick in bricks:
        if brick.alive:
            if brick.hp == 3:
                pygame.draw.rect(screen, "brown3", brick.rect)
            elif brick.hp == 2:
                pygame.draw.rect(screen, "darkgoldenrod2", brick.rect)
            else:
                pygame.draw.rect(screen, "chartreuse3", brick.rect)

    """for brick in bricks[:20]:
        if brick.alive:
            pygame.draw.rect(screen,"brown3",brick.rect)
    for brick in bricks[20:40]:
        if brick.alive:
            pygame.draw.rect(screen, "darkgoldenrod2", brick.rect)
    for brick in bricks[40:60]:
        if brick.alive:
            pygame.draw.rect(screen, "chartreuse3", brick.rect)"""

    pygame.draw.rect(screen,"white",paddle.rect)
    ball.draw(screen)
    if lose:
        text = font.render("You lose!", True, "royalblue2")
        screen.blit(text, (330, 400))
    if win:
        text = font.render("Well done!", True, "orchid3")
        screen.blit(text, (330, 400))


    pygame.display.flip()  # NEW FRAME
    dt=clock.tick(60)/1000

    ball.move(dt)

    FIELD_WIDTH = 840
    FIELD_HEIGHT = 600

    if ball.rect.top<=0:
        win=True
        ball.stop()

    if ball.rect.left<=0 or ball.rect.right>=840:
        ball.bounce_x()
    if ball.rect.bottom>=FIELD_HEIGHT:
        #ball.bounce_y()
        lose=True
        ball.stop()

    if ball.rect.colliderect(paddle.rect):
        ball.bounce_y()
    for brick in bricks:
        if brick.alive:
            if ball.rect.colliderect(brick.rect):
                ball.bounce_y()
                brick.hp-=1

                if brick.hp<=0:
                    brick.alive=False
                break


    keys = pygame.key.get_pressed()  # "Какие клавиши зажаты прямо сейчас?"
    if keys[pygame.K_LEFT]:  # pygame.K_LEFT — это число, соответствующее клавише ←
        paddle.move_left(dt)
    if keys[pygame.K_RIGHT]:
        paddle.move_right(dt)

    if pygame.mouse.get_focused():
        mouse_x, _ = pygame.mouse.get_pos()
        if pygame.mouse.get_rel() != (0, 0):
            paddle.rect.centerx = mouse_x # paddle's center x-coordinate is set directly to the mouse's x-coordinate.
    if paddle.rect.left < 0: # so that the paddle doesn't go past the field edges
        paddle.rect.left = 0

    if paddle.rect.right > FIELD_WIDTH:
        paddle.rect.right = FIELD_WIDTH












pygame.quit()
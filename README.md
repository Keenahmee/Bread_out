		- -=Bread_dout Game=- -

A small arcade game made with Python and Pygame. Why such a name? No reasons, I just like it. 🍞

- Objective- 

Unlike a classic Breakout game, your goal is not to destroy all the bricks.
Your goal is to escape through the top of the wall.
If the ball reaches the top border of the screen, you win the round.
If the ball falls below the paddle, you lose.
If you win, the speed of the ball in the next round increases! So it gets harder and harder every round! Haw much can you take?
If you close the game though, the speed will be default the next time you launch it.

- Controls- 

You are free to use your mouse or keybord, but not both simultaneously. 
Left Arrow — move paddle left
Right Arrow — move paddle right
ENTER — start the game / continue after winning or losing

- Gameplay -
Bricks have different durability:
Green bricks: 1 hit
Yellow bricks: 2 hits
Brown bricks: 3 hits
Destroying bricks creates openings in the wall.
Reach the top border with the ball to win.
After every victory, the ball speed increases by 20%.
Try to survive as long as possible and see how many rounds you can complete.

-Requirements-
Python 3.12+
Pygame

Install Pygame:

pip install pygame
Running from Source
python main.py
Build

The game can be packaged into a standalone Windows executable using Nuitka.

Files
main.py        - main game loop
ball.py        - ball class
paddle.py      - paddle class
brick.py       - brick class
favicon.ico    - game icon


Can you escape the wall? Good luck!  🎮 

import pygame

class Paddle:
    def __init__(self,x,y):
        self.rect=pygame.Rect(x,y,100,10)
        self.speed = 500

    def move_left(self,dt):
        self.rect.x-=self.speed*dt
    def move_right(self,dt):
        self.rect.x+=self.speed*dt

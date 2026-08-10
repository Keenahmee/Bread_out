import pygame

class Brick:
    def __init__(self,x,y,hp):
        self.rect=pygame.Rect(x,y,80,30)
        self.hp=hp
        self.alive=True

import pygame

class Ball():
    def __init__(self,x,y): #x,y here are coordinates of the center of the ball
        self.radius=15
        self.rect=pygame.Rect(x-self.radius, y-self.radius, # counting the coords of the upper left corner of the Rect around the ball
                              self.radius*2,self.radius*2)
        self.speed_x = -300
        self.speed_y = -300
    def draw(self, screen):
        pygame.draw.circle(surface=screen, color="white", center=self.rect.center,radius=self.radius)
    def move(self,dt):
        self.rect.x += self.speed_x * dt
        self.rect.y += self.speed_y * dt
    def bounce_x(self):
        self.speed_x=-self.speed_x
    def bounce_y(self):
        self.speed_y=-self.speed_y
    def stop(self):
        self.speed_x = 0
        self.speed_y = 0

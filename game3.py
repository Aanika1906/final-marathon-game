import pygame
from pygame.locals import *#for arrow keys to work/keyboard operations
import random
import time
pygame.init()
screen=pygame.display.set_mode((800,600))
bg=pygame.image.load("recycle marathon/background.png")
score=0
gameover=False

class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()#calling the init function of parent class
        self.image=pygame.image.load("recycle marathon/bin.png")
        self.image=pygame.transform.scale(self.image,(50,60))
        self.rect=self.image.get_rect()#this make the rectangle like a base

class Recyclable(pygame.sprite.Sprite):#for the recyclable objects
    def __init__(self,img):#self means refering to own class
        super().__init__()
        self.image=pygame.image.load(img)
        self.image=pygame.transform.scale(self.image,(20,20))
        self.rect=self.image.get_rect()

class Nonrecyclabe(pygame.sprite.Sprite):#for the plastic bag
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("recycle marathon/plastic.png")
        self.image=pygame.transform.scale(self.image,(20,20))
        self.rect=self.image.get_rect()

images=["recycle marathon/bag.png","recycle marathon/box.png","recycle marathon/pencil.png"]
ritems=pygame.sprite.Group()#for recyclable items
pitems=pygame.sprite.Group()#for plastic
allsprites=pygame.sprite.Group()

bin=Bin()#creating object of bin classe
bin.rect.x=400
bin.rect.y=500
allsprites.add(bin)

for i in range(50):
    item=Recyclable(random.choice(images))#would choose a random image out of the three and will pick them
    item.rect.x=random.randint(20,750)
    item.rect.y=random.randint(20,550)
    allsprites.add(item)
    ritems.add(item)
for i in range(25):
    bad=Nonrecyclabe()
    bad.rect.x=random.randint(20,750)
    bad.rect.y=random.randint(20,550)
    allsprites.add(bad)
    pitems.add(bad)


clock=pygame.time.Clock()
starttime=time.time()



while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            exit()
 
        if i.type==pygame.KEYDOWN:
          if i.key==K_UP:
            bin.rect.y-=10
          if i.key==K_DOWN:
            bin.rect.y+=10
          if i.key==K_RIGHT:
            bin.rect.x+=10
          if i.key==K_LEFT:
            bin.rect.x-=10
    
    

      

        itemhitlist=pygame.sprite.spritecollide(bin,ritems,True)
        pitemhitlist=pygame.sprite.spritecollide(bin,pitems,True)
    

  
        
        for i in itemhitlist:
           score+=5
        for i in pitemhitlist:
           score-=3
    

    timeelapsed=time.time()-starttime
    if timeelapsed>10:
      gameover=True
    if gameover==True:
      screen.fill("black")
      font=pygame.font.SysFont("Serif",40)#decide the font and sizet on 
      end=font.render("GAME OVER",True,"green")#writes
      screen.blit(end,(400,300))
      pygame.display.update()
      continue
      
    

                      
        


   
    screen.blit(bg,(0,0))
    font=pygame.font.SysFont("Serif",40)#decide the font and sizet on 
    reds=font.render("score: "+str(score),True,"blue")#writes ithe screen 
    screen.blit(reds,(60,50))
    allsprites.draw(screen)#draw all sprites on the screen
    pygame.display.update()
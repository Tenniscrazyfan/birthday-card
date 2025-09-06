import pygame
import time

pygame.init()

screen = pygame.display.set_mode((800,800))
playing = True

image1 = pygame.image.load("pro_game_developer/images/birthday 1.jpg")
image2 = pygame.transform.scale(pygame.image.load("pro_game_developer/images/birthday 2.jpg"),(800,800))
image3 = pygame.image.load("pro_game_developer/images/birthday 3.jpg")
font = pygame.font.SysFont("Times New Roman" , 60)

image1 = pygame.transform.scale(image1, (800,800))
image3 = pygame.transform.scale(image3,(800,800))

while playing :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            playing=False
            pygame.quit()

    screen.blit(image1,(0,0))
    text1 = font.render("Happy Birthday !!!", True, ("Black"))
    screen.blit(text1,(170,180))
    pygame.display.update()

    time.sleep(2)

    screen.blit(image3,(0,0))
    text2 = font.render("Have a great day !!", True, ("Black"))
    screen.blit(text2,(100,100))
    pygame.display.update()
    
    time.sleep(2)

    screen.blit(image2,(0,0))
    text3 = font.render("eat lots of cake", True, ("Black"))
    screen.blit(text2,(50,100))
    pygame.display.update()

    time.sleep(2)

        



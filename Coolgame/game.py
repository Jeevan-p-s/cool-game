import pygame
from sys import exit
from random import choice

#window settings
pygame.init()
screen_width = 800
screen_height = 400
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption('My game')
clock = pygame.time.Clock()

#game settings
game_active = True
score_num = 0
enemy_acc = 10

#setting the objects used
background = pygame.image.load('Graphics/background.png').convert()

player_surf = pygame.image.load('Graphics/player.png').convert_alpha()
player_rect = player_surf.get_rect(midbottom = (400,375))

enemy_surf = pygame.image.load('Graphics/enemy.png').convert_alpha()
enemy_rect = enemy_surf.get_rect(center = (400,50))

game_over = pygame.font.Font('Font/VCR_OSD_MONO_1.001.ttf', 40)
game_over_surf = game_over.render('GAME OVER, PRESS SPACE TO RESTART', False,'Black')
game_over_rect = game_over_surf.get_rect(center = (400,200))

score = pygame.font.Font('Font/VCR_OSD_MONO_1.001.ttf', 200)
score_surf = score.render(str(score_num),False,'Purple')
score_rect = score_surf.get_rect(center = (400,200) )

#sounds
hit_sound = pygame.mixer.Sound('Sounds/hit.mp3')
death_sound = pygame.mixer.Sound('Sounds/death.mp3')

while True:

    #to be able to exit window
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and not game_active:
            game_active = True
            player_rect.midbottom = (400,375)
            enemy_rect.bottom = 0
            enemy_rect.centerx = 400

    if game_active:
        #background
        screen.blit(background,(0,0))

        #score
        score_surf = score.render(str(score_num),False,'Purple')
        score_rect = score_surf.get_rect(center = (400,200) )
        screen.blit(score_surf,score_rect)

        #final score
        end_score = pygame.font.Font('Font/VCR_OSD_MONO_1.001.ttf', 50)
        end_score_surf = end_score.render(f'Final score: {score_num}',False,'Black')
        end_score_rect = end_score_surf.get_rect(center = (400,50) )

        #player
        if player_rect.left > 800 : player_rect.right = 0
        if player_rect.right < 0 : player_rect.left = 800
        screen.blit(player_surf,player_rect)

        #player movement
        keys = pygame.key.get_pressed()
        speed = 25
        if keys[pygame.K_LEFT] : player_rect.x -= speed
        elif keys[pygame.K_RIGHT] : player_rect.x += speed

        #enemy
        screen.blit(enemy_surf,enemy_rect)
        enemy_rect.y += enemy_acc

        #game over screen
        if enemy_rect.bottom >= 375 :
            score_num = 0
            death_sound.play()
            enemy_acc = 10
            game_active =False

        #collosion
        if enemy_rect.colliderect(player_rect):
            enemy_rect.bottom = 0
            score_num += 1
            enemy_acc += 0.0625
            hit_sound.play()
            
            #randomize enemy position
            enemy_x_pos = [75,237.5,400,562.5,725]
            enemy_rect.centerx = choice(enemy_x_pos)


    elif game_active == False:
        screen.fill('Blue')
        screen.blit(end_score_surf,end_score_rect)
        screen.blit(game_over_surf,game_over_rect)

    pygame.display.update()
    clock.tick(30)
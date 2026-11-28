import pygame
import random

pygame.init()

clock = pygame.time.Clock()
fps = 60
gravity = 0.2

#screen Display
screen_width = 800
screen_height = 600

screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption('ICT project')

#Images

#Different Stages of birds
bird_up = pygame.image.load('up.png')
bird_mid = pygame.image.load('mid.png')
bird_down = pygame.image.load('down.png')
birds = [bird_up,bird_mid,bird_down]
bird_index = 0
#Creates a custom event
bird_flap = pygame.USEREVENT
pygame.time.set_timer(bird_flap,200)
bird_img = birds[bird_index]
#bird_img.get_rect() creates a Rect (an invisible rectangle) the same size as the image, center=(67, 622 // 2) places that rectangle so its center is at x = 67, y = 311. (// is division that drops the decimals.)
bird_rect = bird_img.get_rect(center=(67, screen_height // 2))
bird_movement = 0
        #Background Image
background_image = pygame.image.load('bg.jpeg')
       #It automaticaly resizes it to match your screen size
background_image = pygame.transform.scale(background_image,(screen_width,screen_height))

#Pipe image
pipe_img = pygame.image.load('greenpipe.png')
pipe_img = pygame.transform.scale(pipe_img,(80,500))
pipe_list = []
#Bigger the number eaiser the game
pipe_gap = 185

#Event to spawn pipe 
spawn_pipe = pygame.USEREVENT + 1
pygame.time.set_timer(spawn_pipe,1200)

#Game Over Image
over_img = pygame.image.load('gameover.png')
over_rect = over_img.get_rect(center = (screen_width // 2 , screen_height // 2))

#Funtion to creat pipes
def create_pipe():
       gap_center = random.randint(180,380) #random height for pipes
       bottom_pipe = pipe_img.get_rect(midtop=(screen_width + 50, gap_center + pipe_gap // 2 )) 
       top_pipe = pipe_img.get_rect(midbottom = (screen_width + 50 , gap_center - pipe_gap // 2))
       return bottom_pipe, top_pipe

#   Function to draw Pipes
def draw_pipe(pipes):
         for pipe in pipes:
               if pipe.bottom >= screen_height - 100:
                    screen.blit(pipe_img, pipe)
               else:
                   upside_down_pipe = pygame.transform.flip(pipe_img,False,True)
                   screen.blit(upside_down_pipe, pipe)     
             
             
             
#Function to check score 
def check_score ():
    global score, high_score
    # even index = bottom pipe, so each pair is checked once
    for i in range(0, len(pipe_list), 2):
        pipe = pipe_list[i]
        # window is `speed` wide, so a pipe lands in it exactly one frame
        if bird_rect.centerx - speed <= pipe.centerx < bird_rect.centerx:
            score += 1

    if score > high_score:
        high_score = score
                 
# Function to draw score       
def display_score():
    score_surface = game_font.render(str(score), True, (255,255,255))
    score_rect = score_surface.get_rect(center = (screen_width // 2,60))         
    screen.blit(score_surface, score_rect)  

def display_game_over():
    screen.blit(over_img, over_rect)
    high_score_surface = game_font.render(f'High score: {high_score}', True, (0,0,5))
    high_score_rect = high_score_surface.get_rect(center = (screen_width // 2, screen_height - 61))
    screen.blit(high_score_surface, high_score_rect)    
  
            
#Floor image
floor = pygame.image.load('floor.png')
floor_Height = 125
floor = pygame.transform.scale(floor,(screen_width,floor_Height))

#Game variables
score = 0
scroll = 0
speed = 5
game_active = True
game_font = pygame.font.Font(None,50)
high_score = 0
#Game loop

run = True
while run:

    clock.tick(fps)

    #EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
#For space to use to play
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_active:
                    bird_movement = -7
                else:
                    #Restart
                    game_active = True
                    bird_rect.center = (67, screen_height // 2)
                    bird_movement = 0
                    pipe_list.clear()
                    score = 0
                    pygame.time.set_timer(spawn_pipe,1200)
                    
                    
#For bird flapping animation
        if event.type == bird_flap:
            bird_index += 1
            if bird_index >= len(birds):
                bird_index = 0
            bird_img = birds[bird_index]
            
        #For pipes
        if event.type == spawn_pipe and game_active:
               pipe_list.extend(create_pipe())

    #UPDATE
    floor_y = screen_height - floor.get_height()

    if game_active:
        scroll -= speed
        if scroll <= -floor.get_width():
            scroll = 0
        check_score()
            

            
            
                  #Moves pipe left         
        for pipe in pipe_list:
             pipe.centerx -= speed
       
  #Removes Pipe that left the screen     
        pipe_list = [pipe for pipe in pipe_list if pipe.right > 0]
       
       
  #Hit a pipe game finish
        for pipe in pipe_list:
               if bird_rect.colliderect(pipe):
                  game_active = False 
  
  
  
        
        #Gravity and velocity
        bird_movement += gravity
        bird_rect.centery += bird_movement

        #Hitting the floor or ceiling
        if bird_rect.bottom >= floor_y or bird_rect.top <= 0:
            game_active = False

    #DRAW
    screen.blit(background_image,(0,0))
    draw_pipe(pipe_list)
    screen.blit(floor,(scroll,floor_y))
    screen.blit(floor,(scroll + floor.get_width(),floor_y))
    screen.blit(bird_img,bird_rect)
    display_score()
    if not game_active:
        display_game_over() 

    pygame.display.update()

pygame.quit()

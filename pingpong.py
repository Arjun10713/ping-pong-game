#It imports pygame
import pygame
#It imports random module
import random
#It imports sys module
import sys

#uses init function from pygame
pygame.init()
#defines constant(width and height)
WIDTH,HEIGHT=800,500
#sets the width and height of a screen
screen=pygame.display.set_mode((WIDTH,HEIGHT))
#adds title on display(ping pong game)
pygame.display.set_caption('ping pong game')
#gives the constant (white) color
WHITE=(255,255,255)
#gives the constant (black) color
BLACK=(0,0,0)
#gives the constant (paddle) width
PADDLE_WIDTH=10
#gives the constant (paddle) length
PADDLE_HEIGHT=100
#gives the constant (paddle) speed of movement
paddle_speed=6

#gives variable(p1) the position on the screen
p1=pygame.Rect(30,HEIGHT//2-PADDLE_HEIGHT//2, PADDLE_WIDTH,PADDLE_HEIGHT)
#gives variable(p2) the position on the screen
p2=pygame.Rect(WIDTH-40,HEIGHT//2-PADDLE_HEIGHT//2, PADDLE_WIDTH,PADDLE_HEIGHT)

#gives variable(ball) the position on the screen
ball=pygame.Rect(WIDTH//2-10,HEIGHT//2-10,20,20)
#gives the variabl (ball) random speed of movement
ball_speed_x=5*random.choice((-1,1))
#gives the variabl (ball) random speed of movement
ball_speed_y=5*random.choice((-1,1))

#defines that variable(score1)equals to 0
score1=0
#defines that variable(score1)equals to 0
score2=0
#gives variable (font) font  size and font style
font=pygame.font.SysFont(None,50)
#gives variable (clock) the clock funktion from pygame
clock=pygame.time.Clock()
#gives the frames per second
FPS=60

#discribes what to draw
def draw_objects():
    screen.fill(BLACK)
#draws a rectangle    
    pygame.draw.rect(screen,WHITE,p1)
#draws a rectangle    
    pygame.draw.rect(screen,WHITE,p2)
#draws a rectangle draws a circle
    pygame.draw.ellipse(screen,WHITE,ball)
#draws a line on x and y quadinates
    pygame.draw.aaline(screen,WHITE,(WIDTH//2,0),(WIDTH//2,HEIGHT))

#writes score for score1
    score_text1=font.render(str(score1),True,WHITE)
#writes score for score2
    score_text2=font.render(str(score2),True,WHITE)
#writing the position of the text
    screen.blit(score_text1,(WIDTH//4,20))
#writing the position of the text
    screen.blit(score_text2,(WIDTH*3//4,20))

#flip screen
    pygame.display.flip()
def reset_ball():
    global ball_speed_x, ball_speed_y
    ball.center=(WIDTH//2,HEIGHT//2)
    ball_speed_x *= random.choice((-1,1))
    ball_speed_y *= random.choice((-1,1))

#variable(running)is equal to True
running=True
#while loop for variable(running)
while running:
#gives the frames per second for clock ticks
    clock.tick(FPS)
#for loop for event function in pygame
    for event in pygame.event.get():
#if function for event type
        if event.type==pygame.QUIT:
#closes all windows where game is displayed
            pygame.quit
#exits the game
            sys.exit()
    keys=pygame.key.get_pressed()
    if keys[pygame.K_w] and p1.top>0:
        p1.y -= paddle_speed
    if keys[pygame.K_s] and p1.bottom<HEIGHT:
        p1.y += paddle_speed
    if keys [pygame.K_UP] and p2.top>0:
        p2.y -=paddle_speed
    if keys [pygame.K_DOWN] and p2.bottom<HEIGHT:
        p2.y +=paddle_speed
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top<=0 or ball.bottom>=HEIGHT:
        ball_speed_y *= -1
    if ball .colliderect(p1) or ball.colliderect(p2):
        ball_speed_x *= -1
    if ball.left<=0:
        score2+=1
        reset_ball()
    if ball.right>=WIDTH:
        score1+=1
        reset_ball()



#draws the objects
    draw_objects()


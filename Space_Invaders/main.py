import pygame 

pygame.init()

R_HEIGHT = 100
R_WIDTH = 100

Y_WIDTH = 100
Y_HEIGHT = 100

HEIGHT = 600
WIDTH = 600

velocity = 5

border = pygame.Rect(WIDTH//2 - 5,0,10,HEIGHT)

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space Invaders")

bg_img = pygame.image.load("Space_Invaders/images/space.png")
bg = pygame.transform.scale(bg_img, (WIDTH,HEIGHT))

p_red = pygame.image.load("Space_Invaders/images/red.png")
red = pygame.transform.rotate(pygame.transform.scale(p_red, (R_WIDTH,R_HEIGHT)),270)

p_yellow = pygame.image.load("Space_Invaders/images/yellow.png")
yellow = pygame.transform.rotate(pygame.transform.scale(p_yellow, (Y_WIDTH,Y_HEIGHT)),90)

def draw():
    screen.blit(bg, (0,0))
    screen.blit(red, (450,300))
    screen.blit(yellow, (50,300))
    pygame.display.update()

def yellow_m(keyspress,player_yellow):
    if keyspress[pygame.K_a] and player_yellow.x - velocity > 0:
        player_yellow.x -= velocity
    if keyspress[pygame.K_d] and player_yellow.x + velocity + player_yellow.width < border.x:
        player_yellow.x += velocity
    if keyspress[pygame.K_w] and player_yellow.y - velocity > 0:
        player_yellow.y -= velocity
    if keyspress[pygame.K_s] and player_yellow.y + velocity + player_yellow.height < HEIGHT - 15:
        player_yellow.y += velocity


player_yellow = pygame.Rect(50,300,Y_WIDTH,Y_HEIGHT)

while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()

    draw()
    keyspress = pygame.key.get_pressed()
    yellow_m(keyspress,player_yellow)
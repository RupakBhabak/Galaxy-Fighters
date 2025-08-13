### Made with ❤ by Rupak Bhabak ;) ###

import pygame
import os
pygame.font.init()
pygame.mixer.init()

window_width, window_height = 900,500
win = pygame.display.set_mode((window_width, window_height))
bg = pygame.image.load(os.path.join('Assets', 'space_background.png'))
pygame.display.set_caption("Galaxy Fighters")

#Game Variables
bg_color = (90, 90, 90)
border_color = (255, 0, 0)
FPS = 60
spaceship_width, spaceship_height = 55, 40
vel = 5
bullet_vel = 8
MAX_BULLETS = 3
yellow_hit = pygame.USEREVENT + 1
red_hit = pygame.USEREVENT + 2
red_health = 15
yellow_health = 15
health_font = pygame.font.SysFont('comicsans', 30)
winner_font = pygame.font.SysFont('comicsans', 80)
credit_font = pygame.font.SysFont('comicsans', 30)

#Game Objects
yellow_spaceship_image = pygame.image.load(os.path.join('Assets', 'spaceship_yellow.png'))
yellow_spaceship = pygame.transform.rotate(pygame.transform.scale(yellow_spaceship_image, (spaceship_width, spaceship_height)), 90)
red_spaceship_image = pygame.image.load(os.path.join('Assets', 'spaceship_red.png'))
red_spaceship = pygame.transform.rotate(pygame.transform.scale(red_spaceship_image, (spaceship_width, spaceship_height)), 270)
border = pygame.Rect(window_width//2 - 5, 0, 10, window_height)
pygame.display.set_icon(red_spaceship_image)

# Game Sounds
bullet_hit_sound = pygame.mixer.Sound('Assets/Grenade.mp3')
bullet_fire_sound = pygame.mixer.Sound('Assets/Silencer.mp3')
victory_sound = pygame.mixer.Sound('Assets/victory.mp3')

#Functions
def draw_window(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health):
    win.blit(bg, (0, 0))
    pygame.draw.rect(win, border_color, border)
    
    red_health_text = health_font.render("Health : " + str(red_health), 1, 'white')
    yellow_health_text = health_font.render("Health : " + str(yellow_health), 1, 'white')
    win.blit(red_health_text, (window_width - red_health_text.get_width() - 10, 10))
    win.blit(yellow_health_text, (10, 10))

    win.blit(yellow_spaceship, (yellow.x, yellow.y))
    win.blit(red_spaceship, (red.x, red.y))

    for bullet in red_bullets:
        pygame.draw.rect(win, (255, 0, 0), bullet)
    for bullet in yellow_bullets:
        pygame.draw.rect(win, (255, 255, 0), bullet)

    pygame.display.update()

def yellow_handle_movement(keys_pressed, yellow):
    if keys_pressed[pygame.K_a] and (yellow.x - vel) > 0:
        yellow.x -= vel
    if keys_pressed[pygame.K_d] and (yellow.x + vel + yellow.width - 15) < border.x:
        yellow.x += vel
    if keys_pressed[pygame.K_w] and (yellow.y - vel) > 0:
        yellow.y -= vel
    if keys_pressed[pygame.K_s] and (yellow.y + vel + yellow.height) < window_height-15:
        yellow.y += vel

def red_handle_movement(keys_pressed, red):
    if keys_pressed[pygame.K_LEFT] and (red.x - vel) > (border.x + border.width):
        red.x -= vel
    if keys_pressed[pygame.K_RIGHT] and (red.x + vel + red.width - 15) < window_width:
        red.x += vel
    if keys_pressed[pygame.K_UP] and (red.y - vel) > 0:
        red.y -= vel
    if keys_pressed[pygame.K_DOWN] and (red.y + vel + red.height) < window_height-15:
        red.y += vel

def handle_bullets(yellow_bullets, red_bullets, yellow, red):
    global red_health
    global yellow_health

    for bullet in yellow_bullets:
        bullet.x += bullet_vel
        if red.colliderect(bullet) or bullet.x >= window_width:
            pygame.event.post(pygame.event.Event(red_hit))
            yellow_bullets.remove(bullet)
        if red.colliderect(bullet):
            red_health -= 1
            bullet_hit_sound.play()

    for bullet in red_bullets:
        bullet.x -= bullet_vel
        if yellow.colliderect(bullet) or bullet.x <= 0:
            pygame.event.post(pygame.event.Event(yellow_hit))
            red_bullets.remove(bullet)
        if yellow.colliderect(bullet):
            yellow_health -= 1
            bullet_hit_sound.play()

def draw_winner(text, red_health, yellow_health):
    pause_overlay = pygame.Surface((window_width, window_height))  
    pause_overlay.set_alpha(180)  
    if red_health <= 0:
        pause_overlay.fill('yellow')
    else:
        pause_overlay.fill('red')
    win.blit(pause_overlay, (0, 0))  
    if yellow_health <= 0:
        draw_text = winner_font.render(text, 1, 'white')
    else:
        draw_text = winner_font.render(text, 1, 'black')
    credit_text = credit_font.render("A Game by Rupak Bhabak ;)", 1, 'navy')
    win.blit(draw_text, (window_width/2 - draw_text.get_width()/2, window_height/2 - draw_text.get_height()/2))
    win.blit(credit_text, (window_width - credit_text.get_width(), window_height - credit_text.get_height()))
    victory_sound.play()
    pygame.display.update()
    pygame.time.delay(8000)

#Main Game Event Loop
def main():
    run = True
    clock = pygame.time.Clock()

    red = pygame.Rect(700, 300, spaceship_width, spaceship_height)
    yellow = pygame.Rect(100, 300, spaceship_width, spaceship_height)
    red_bullets = []
    yellow_bullets = []
    global red_health
    global yellow_health

    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LSHIFT and len(yellow_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(yellow.x + yellow.width, yellow.y + yellow.height//2 - 2, 10, 5)
                    yellow_bullets.append(bullet)
                    bullet_fire_sound.play()
                if event.key == pygame.K_RSHIFT and len(red_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(red.x , red.y + red.height//2 - 2, 10, 5)
                    red_bullets.append(bullet)
                    bullet_fire_sound.play()

        winner_text = ""

        if red_health <= 0:
            winner_text = "Yellow Wins !"
        if yellow_health <= 0:
            winner_text = "Red Wins !"

        if winner_text != "":
            draw_winner(winner_text, red_health, yellow_health)
            break
        
        keys_pressed = pygame.key.get_pressed()
        
        yellow_handle_movement(keys_pressed, yellow)
        red_handle_movement(keys_pressed, red)
        handle_bullets(yellow_bullets, red_bullets, yellow, red)
        draw_window(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health)

    pygame.quit()

if __name__ == "__main__":
    main()


### Made with ❤ by Rupak Bhabak ;) ###
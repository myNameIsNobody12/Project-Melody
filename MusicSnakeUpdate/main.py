import MusicTesting
import pygame
import time
import random
import PySimpleGUI as sg
from unidecode import unidecode
from pyautogui import click



pygame.init()

# all colors used
red: tuple[int] = (255, 0, 0)
green: tuple[int] = (0, 255, 0)
black: tuple[int] = (0, 0, 0)
white: tuple[int] = (255, 255, 255)

# displays game screen in fullscreen
width = 1920
height = 1080
dis = pygame.display.set_mode((width, height))

pygame.display.set_caption('Music Snake')

clock = pygame.time.Clock()

# sets the size and speed of the snake
snake_block: int = 20
snake_speed: int = 10

# sets the font styles
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)



# displays the score in the top left
def score(score):
    value = score_font.render('Score: ' + str(score), True, white)
    dis.blit(value, [0, 0])


# displays the snake to the screen adding a block for every point
def snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(dis, green, [x[0], x[1], snake_block, snake_block])


# displays messages to the screen
def message(msg, color):
    message = font_style.render(msg, True, color)
    dis.blit(message, [width / 6, height / 3])


# main game loop
# adds ability to replay without restarting the whole program
def gameLoop():
    game_over = False
    game_close = False

    # default snake position
    # center of screen
    x1: int = width / 2
    y1: int = height / 2

    # snake will not move until instructed
    x1_change: int = 0
    y1_change: int = 0

    # stores the length of the snake (score)
    snake_list: list = []
    snake_length: int = 1

    # randomizes initial food location
    foodx = round(random.randrange(0, width - snake_block) / snake_block) * snake_block
    foody = round(random.randrange(0, height - snake_block) / snake_block) * snake_block

    # continues until a death condition is met
    while not game_over:
        # continues until the player closes the game
        while game_close:
            # displays the game over message
            message(f"You lost!   [Q]uit   [P]lay Again                    The last song was: {MusicTesting.title}", red)
            pygame.display.update()

            for event in pygame.event.get():
                # lets player decide to end the program or play again
                if event.type == pygame.KEYDOWN:
                    # quit
                    if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        game_over = True
                        game_close = False
                    # play again
                    if event.key == pygame.K_p or event.key == pygame.K_KP_ENTER or event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                        gameLoop()

        if not(pygame.mixer.music.get_busy()):
            music = MusicTesting.send_audio_file(playlist_url)
            pygame.mixer.music.load(music)
            pygame.mixer.music.play()

        for event in pygame.event.get():
            # quits the program if a system function is commited
            if event.type == pygame.QUIT:
                game_over = True

            # moves the snake the direction of the corresponding button pressed
            # not allowing the snake to switch to the opposite direction it is currently going
            if event.type == pygame.KEYDOWN:
                match event.key:
                    case pygame.K_w:
                        if y1_change > 0:
                            continue
                        x1_change = 0
                        y1_change = -snake_block
                    case pygame.K_a:
                        if x1_change > 0:
                            continue
                        x1_change = -snake_block
                        y1_change = 0
                    case pygame.K_s:
                        if y1_change < 0:
                            continue
                        x1_change = 0
                        y1_change = snake_block
                    case pygame.K_d:
                        if x1_change < 0:
                            continue
                        x1_change = snake_block
                        y1_change = 0
                    case _:  # default case catches any other key presses and does nothing with them
                        pass

        # if the snake goes off screen the game is over
        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True
            pygame.mixer.music.unload()
            click()

        # moves the snake
        x1 += x1_change
        y1 += y1_change
        # background
        dis.fill(black)
        # places a food in the random place already determined
        pygame.draw.rect(dis, red, [foodx, foody, snake_block, snake_block])
        # the first square of the snake
        snake_head: list = []
        snake_head.append(x1)
        snake_head.append(y1)
        snake_list.append(snake_head)

        # removes the end of the snake once the head moves away so that the snake doesnt stretch when moving
        if len(snake_list) > snake_length:
            del snake_list[0]

        # game over if the snake overlaps
        for x in snake_list[:-1]:
            if x == snake_head:
                game_close = True
                pygame.mixer.music.unload()
                click()

        snake(snake_block, snake_list)
        score(snake_length - 1)

        pygame.display.update()

        # collects the food when snake head collides with it
        # spawns a new food item
        if x1 == foodx and y1 == foody:
            pygame.mixer.music.stop()
            player_guess = sg.popup_get_text("Enter Song Name")
            foodx = round(random.randrange(0, width - snake_block) / snake_block) * snake_block
            foody = round(random.randrange(0, height - snake_block) / snake_block) * snake_block
            snake_length += 1
            if player_guess and player_guess != "":
                if player_guess.upper() in unidecode(MusicTesting.title.upper()):
                    pygame.mixer.music.unload()
                    pygame.display.update()
                    click()
                else:
                    game_close = True
                    pygame.mixer.music.unload()
                    click()
            else:
                game_close = True
                pygame.mixer.music.unload()
                click()

        clock.tick(snake_speed)

    pygame.quit()
    quit()


if __name__ == '__main__':
    playlist_url = sg.popup_get_text("Playlist URL: ")
    while not playlist_url:
        #sg.popup("No URL was entered.")
        #playlist_url = sg.popup_get_text("Playlist URL: ")
        playlist_url ="https://www.youtube.com/playlist?list=PLWg_-lbE2WgqVFgAzq4vtPg0FParxXONR"

    gameLoop()


'''
Name: Evan Yibole, Erkhembileg Baatarbileg
Date: 2025.10.30
CSC 201
Project 3

Move the archer left and right with the mouse.
Shoot arrows to hit the goblins with any keyboard.
Defeat enough goblins before they escape to win the game.

Document Assistance: (who and what  OR  declare that you gave or received no assistance):.
I received assistance from the professor.

'''

from graphics2 import *
from button import *
from menu import *
import time
import random
import math
# We added sound effects and background music for bonus credit
# Add pygame package to thonny to run this command
import pygame.mixer

# Initialize sound
pygame.mixer.init()

# Load sound effects
shoot_sound = pygame.mixer.Sound('arrow.mp3')
hit_sound = pygame.mixer.Sound('hit.mp3')
win_sound = pygame.mixer.Sound('win.mp3')
lose_sound = pygame.mixer.Sound('lose.mp3')

# Load and play background music (loops forever)
pygame.mixer.music.load('background.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.2)



GOBLIN_SPEED = 7.7
ARROW_SPEED = 20
ARCHER_SPEED = 25
NUM_LOSE = 10
NUM_WIN = 15
STALL_TIME = 0.05
THRESHOLD = 50

def distance_between_points(point1, point2):
    '''
    Calculates the distance between two points
    
    Params:
    point1 (Point): the first point
    point2 (Point): the second point
    
    Returns:
    the distance between the two points
    '''
    p1x = point1.getX()
    p1y = point1.getY()
    p2x = point2.getX()
    p2y = point2.getY()
    return math.sqrt((p1x - p2x)*(p1x - p2x) + (p1y - p2y) * (p1y - p2y))


def is_close_enough(archer_img, goblin_img):
    '''
    Determines if the witch is close enough to the spider to say the witch
    caught the spider.
    
    Params:
    archer_img (Image): the image of the archer
    goblin_img (Image): the image of the goblin
    
    Returns:
    True if the witch catches the spider
    '''
    archer_center = archer_img.getCenter()
    goblin_center = goblin_img.getCenter()
    if distance_between_points(archer_center, goblin_center) < THRESHOLD:
        return True
    else:
        return False
    

def move_goblins(goblin_img_list):
    '''
    Moves every goblin one GOBLIN_SPEED unit down the window
    
    Params:
    goblin_img_list (list): the list of falling spiders
    '''
    for goblin in goblin_img_list:
        goblin.move(0, GOBLIN_SPEED)    
           
def move_archer(mouse, archer_img):
    
    half_height = archer_img.getHeight()/2
    half_width = archer_img.getWidth()/2
    
    if mouse != None and (archer_img.getCenter().getY() - half_height) < mouse.getY() < (archer_img.getCenter().getY() + half_height):
        if mouse.getX() < archer_img.getCenter().getX() - half_width:
            archer_img.move(-ARCHER_SPEED, 0)
        else:
            archer_img.move(ARCHER_SPEED, 0)
            
def move_arrows(arrow_img_list):
    for arrow in arrow_img_list:
        arrow.move(0, -ARROW_SPEED)

def add_arrow_to_window(window, archer):
    
    xPosition = archer.getCenter().getX()
    yPosition = archer.getCenter().getY()
    arrow_img = Image(Point(xPosition, yPosition), 'arrow.gif')
    arrow_img.draw(window)
    return arrow_img

def add_goblin_to_window(window):
    '''
    Adds one goblin to the top of the window at a random location
    
    Params:
    window (GraphWin): the window where game play takes place
    
    Returns:
    the spider added to the window
    '''
    xPosition = random.randrange(40, 620)
    goblin_img = Image(Point(xPosition, 0), 'goblin.gif')
    goblin_img.draw(window)
    return goblin_img

def game_loop(window, archer, point_text):
    '''
    Loop continues to allow the goblins to fall and the archer to move
    until enough goblins escape or the archer killed enough goblins to
    end the game.
    
    
    Params:
    window (GraphWin): the window where game play takes place
    witch (Image): the witch image
    '''
    
    arrow_list = []
    goblin_list = []
    missed = 0
    point = 0
    

    while missed < NUM_LOSE and point < NUM_WIN:
        
        key = window.checkKey()
        click = window.checkMouse()
        move_archer(click, archer)
        
        if key:
            arrow = add_arrow_to_window(window, archer)
            arrow_list.append(arrow)
            shoot_sound.play()
        
      
        if random.randrange(100) < 6:
            goblin = add_goblin_to_window(window)
            goblin_list.append(goblin)

        move_goblins(goblin_list)
        move_arrows(arrow_list)
        
        for i in range(len(arrow_list)-1, -1, -1):
            for item in range(len(goblin_list)-1, -1, -1):
                if is_close_enough(arrow_list[i], goblin_list[item]):
                    arrow_list[i].undraw()
                    goblin_list[item].undraw()
                    del arrow_list[i]
                    del goblin_list[item]
                    point += 1
                    point_text.setText(f'Point: {point}')
                    hit_sound.play()
                    break
        
        # remove goblins
        for i in range(len(goblin_list)-1, -1, -1):
            if goblin_list[i].getCenter().getY() > 700:
                goblin_list[i].undraw()
                del goblin_list[i]
                missed += 1
                point -= 1 
                point_text.setText(f"Point: {point}")
                
        # remove arrows
        for i in range(len(arrow_list)-1, -1, -1):
            if arrow_list[i].getCenter().getY() < 0:
                arrow_list[i].undraw()
                del arrow_list[i]
                
        # if goblin collides with archer, then game over
        for item in range(len(goblin_list)-1, -1, -1):
            if is_close_enough(archer, goblin_list[item]):
                pygame.mixer.music.stop()
                lose_sound.play()
                point_text.undraw()
                game_over_text = Text(Point(333, 333), 'Goblin caught you!\nGAME OVER')
                game_over_text.setSize(20)
                game_over_text.draw(window)
                time.sleep(2)
                return "lose"
            
        time.sleep(STALL_TIME)


    if missed >= NUM_LOSE:
        pygame.mixer.music.stop()
        lose_sound.play()
        return "lose"
    elif point >= NUM_WIN:
        pygame.mixer.music.stop()
        win_sound.play()
        return "win"
            

def main():
    first_run = True  
    keep_playing = True

    while keep_playing:
      
        win = GraphWin("Goblin Hunt", 666, 666)
        
        background = Image(Point(333, 333), 'background.gif')
        background.draw(win)
        
           
        if first_run:
            menu_choice = main_menu(win)
            if menu_choice == "quit":
                pygame.mixer.music.stop()
                win.close()
                break  
            first_run = False  

      
        point_text = Text(Point(590, 30), "Point: 0")
        point_text.setSize(25)
        point_text.setFill('white')
        point_text.draw(win)

        archer = Image(Point(333, 580), "archer.gif")
        archer.draw(win)

       
        result = game_loop(win, archer, point_text)

        
        archer.undraw()
        point_text.undraw()

        
        choice = end_menu(win, result)
        if choice == "quit":
            pygame.mixer.music.stop()
            win.close()
            keep_playing = False  
        else:
            pygame.mixer.music.play(-1)
            win.close()

main()
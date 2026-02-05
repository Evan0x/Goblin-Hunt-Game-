from graphics2 import *
from button import *

def main_menu(win):
    title = Text(Point(333, 200), "GOBLIN HUNT")
    title.setSize(30)
    title.setStyle("bold")
    title.draw(win)

    start_button = Button(Point(333, 300), 120, 40, "START", "lightgreen")
    quit_button = Button(Point(333, 370), 120, 40, "QUIT", "red")
    start_button.draw(win)
    quit_button.draw(win)
    start_button.activate()
    quit_button.activate()

    while True:
        click = win.getMouse()
        if start_button.isClicked(click):
            title.undraw()
            start_button.undraw()
            quit_button.undraw()
            return "start"
        elif quit_button.isClicked(click):
            return "quit"


def end_menu(win, result):
    msg = "YOU WIN!" if result == "win" else "GAME OVER!"
    text = Text(Point(333, 250), msg)
    text.setSize(26)
    text.setStyle("bold")
    text.draw(win)

    restart_button = Button(Point(333, 330), 140, 40, "RESTART", "lightblue")
    quit_button = Button(Point(333, 400), 140, 40, "QUIT", "red")
    restart_button.draw(win)
    quit_button.draw(win)
    restart_button.activate()
    quit_button.activate()

    while True:
        click = win.getMouse()
        if restart_button.isClicked(click):
            text.undraw()
            restart_button.undraw()
            quit_button.undraw()
            return "restart"
        elif quit_button.isClicked(click):
            return "quit"


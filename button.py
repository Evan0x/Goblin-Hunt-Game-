from graphics2 import *

class Button:


    def __init__(self, center, width, height, label, color="lightgray", text_color="black"):

        self.center = center
        self.width = width
        self.height = height
        self.color = color
        self.text_color = text_color

        # Calculate corner points
        half_w, half_h = width / 2, height / 2
        x, y = center.getX(), center.getY()
        p1 = Point(x - half_w, y - half_h)
        p2 = Point(x + half_w, y + half_h)

        # Rectangle and label
        self.rect = Rectangle(p1, p2)
        self.rect.setFill(color)
        self.rect.setOutline("black")
        self.rect.setWidth(2)

        self.label = Text(center, label)
        self.label.setFill(text_color)
        self.label.setSize(14)

        self.active = False


    def draw(self, win):
        self.rect.draw(win)
        self.label.draw(win)

    def undraw(self):
        self.rect.undraw()
        self.label.undraw()


    def activate(self):
        self.active = True
        self.label.setFill(self.text_color)
        self.rect.setWidth(3)

    def deactivate(self):
        self.active = False
        self.label.setFill("darkgray")
        self.rect.setWidth(1)

    def isClicked(self, point):
        if not self.active or point is None:
            return False

        x, y = point.getX(), point.getY()
        p1, p2 = self.rect.getP1(), self.rect.getP2()

        return (p1.getX() <= x <= p2.getX()) and (p1.getY() <= y <= p2.getY())

  
    def setLabel(self, new_text):
        self.label.setText(new_text)

    def setColor(self, new_color):
        self.color = new_color
        self.rect.setFill(new_color)

    def getLabel(self):
        return self.label.getText()

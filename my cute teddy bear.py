# !/usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle
import time


class TeddyBear:

    def __init__(self):
        self.t = turtle.Turtle()
        t = self.t
        t.pensize(3)
        t.speed(3)
        t.pencolor("#333333")

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    # Draw a circle
    def drawCircle(self, x, y, r, color=None):
        t = self.t
        self.noTrace_goto(x, y - r)

        if color:
            t.fillcolor(color)
            t.begin_fill()

        t.circle(r)

        if color:
            t.end_fill()

    # Draw the teddy bear outline
    def body(self):
        print("Step 1: Drawing the teddy bear outline...")

        # Left ear
        self.drawCircle(-65, 155, 30)

        # Right ear
        self.drawCircle(65, 155, 30)

        # Body
        self.drawCircle(0, -65, 85)

        # Left arm
        self.drawCircle(-85, -35, 30)

        # Right arm
        self.drawCircle(85, -35, 30)

        # Left foot
        self.drawCircle(-55, -145, 35)

        # Right foot
        self.drawCircle(55, -145, 35)

        # Head
        self.drawCircle(0, 85, 85)

        # Muzzle
        self.drawCircle(0, 60, 30)

        # Left eye
        self.drawCircle(-30, 105, 7)

        # Right eye
        self.drawCircle(30, 105, 7)

        # Nose
        self.drawCircle(0, 65, 6)

        # Small bow on the head
        self.drawCircle(-15, 178, 13)
        self.drawCircle(15, 178, 13)
        self.drawCircle(0, 178, 7)

        time.sleep(1)

    # Add colors to the teddy bear
    def coloring(self):
        print("Step 2: Adding colors to the teddy bear...")

        # Body
        self.drawCircle(0, -65, 85, "#A0522D")

        # Arms
        self.drawCircle(-85, -35, 30, "#A0522D")
        self.drawCircle(85, -35, 30, "#A0522D")

        # Feet
        self.drawCircle(-55, -145, 35, "#8B4513")
        self.drawCircle(55, -145, 35, "#8B4513")

        # Ears
        self.drawCircle(-65, 155, 30, "#A0522D")
        self.drawCircle(65, 155, 30, "#A0522D")

        # Head
        self.drawCircle(0, 85, 85, "#A0522D")

        # Muzzle
        self.drawCircle(0, 60, 30, "#F5DEB3")

        # Eyes
        self.drawCircle(-30, 105, 7, "#000000")
        self.drawCircle(30, 105, 7, "#000000")

        # Nose
        self.drawCircle(0, 65, 6, "#000000")

        # Bow
        self.drawCircle(-15, 178, 13, "#E85D75")
        self.drawCircle(15, 178, 13, "#E85D75")
        self.drawCircle(0, 178, 7, "#C03952")

    def start(self):
        self.body()
        self.coloring()
        self.t.hideturtle()
        print("Drawing completed!")


def main():
    print("Painting the teddy bear...")

    turtle.setup(800, 700)
    turtle.title("My Cute Teddy Bear")
    turtle.bgcolor("#FFF8F0")

    teddy = TeddyBear()
    teddy.start()

    turtle.mainloop()


if __name__ == "__main__":
    main()

import turtle
import math

def draw_arc(color, radius, extent, x, y):
    turtle.penup()
    turtle.goto(x, y - radius)
    turtle.pendown()
    turtle.color(color)
    turtle.width(20)
    turtle.setheading(0)
    turtle.circle(radius, extent)

def draw_rainbow():
    turtle.speed(0)
    turtle.bgcolor("lightblue")
    colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
    radius = 150
    extent = 360  # Draw a full-circle
    x, y = 0, 0
    
    for color in colors:
        draw_arc(color, radius, extent, x, y)
        radius += 20  # Increase radius for the next arc
    
    turtle.hideturtle()
    turtle.done()

if __name__ == "__main__":
    draw_rainbow()

# for a forest


    import turtle
import random

def draw_tree(x, y, trunk_height, trunk_width, foliage_radius):
    # Draw trunk
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color("saddlebrown")
    turtle.begin_fill()
    for _ in range(2):
        turtle.forward(trunk_width)
        turtle.left(90)
        turtle.forward(trunk_height)
        turtle.left(90)
    turtle.end_fill()
    
    # Draw foliage
    turtle.penup()
    turtle.goto(x + trunk_width / 2, y + trunk_height)
    turtle.pendown()
    turtle.color("green")
    turtle.begin_fill()
    turtle.circle(foliage_radius)
    turtle.end_fill()

def draw_forest():
    turtle.speed(0)
    turtle.bgcolor("lightblue")
    
    # Draw multiple trees
    for _ in range(10):
        x = random.randint(-300, 300)
        y = random.randint(-200, -100)
        trunk_height = random.randint(40, 60)
        trunk_width = random.randint(10, 20)
        foliage_radius = random.randint(30, 50)
        draw_tree(x, y, trunk_height, trunk_width, foliage_radius)
    
    turtle.hideturtle()
    turtle.done()

if __name__ == "__main__":
    draw_forest()


from random import randint
from time import time

WIDTH = 400
HEIGHT = 400
dots = []
lines = []
next_dot = 0
number_of_dots = 10
start_time = None

# Create dot actors
for i in range(number_of_dots):
    actor = Actor('dot')  # Ensure dot.png is in images/
    actor.pos = randint(20, WIDTH - 20), randint(20, HEIGHT - 20)
    dots.append(actor)

def draw():
    screen.fill('black')
    number = 1
    for dot in dots:
        screen.draw.text(str(number), (dot.pos[0], dot.pos[1] + 12))
        dot.draw()
        number += 1
    for line in lines:
        screen.draw.line(line[0], line[1], (100, 0, 0))

def on_mouse_down(pos):
    global next_dot, lines, start_time
    if start_time is None:  # Start timing on first click
        start_time = time()

    if dots[next_dot].collidepoint(pos):
        if next_dot > 0:
            lines.append((dots[next_dot - 1].pos, dots[next_dot].pos))
        next_dot += 1
    else:
        lines = []
        next_dot = 0
        start_time = None  # Reset timer if failed

def update():
    global next_dot, lines, start_time
    if next_dot == number_of_dots:
        end_time = time()
        total_time = round(end_time - start_time, 1)
        print(f"Level completed in {total_time} seconds.")
        next_dot = 0
        lines = []
        start_time = None

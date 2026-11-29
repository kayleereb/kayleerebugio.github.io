'''
Kaylee Rebugio
A cotton candy sunset sky with white clouds hovering the ocean, where an orange sun sets down into the horizon with a small sailboat drifting by. On the beach, a sandcastle with two towers and a door sits on the left, creating a simple beach scene. After refactoring, my code has more defined functions that allows for the drawing of the scene to be more generalized. None of the starter code functions were removed and are still used in the new defined functions I created myself. This allowed me to get rid of repetitive code and the draw_scene function is a lot shorter than before. From the new defined functions, I was able to add birds flying around in the sky, an umbrella, a beach ball, windows to the sandcastle, and a starfish on the sand.
'''


# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()

def draw_sun(t, x, y,radius):
    """Draw a sun at the specified position with  given radius."""
    jump_to(t, x, y)
    draw_circle(t, radius, "darkorange")

def draw_shape_at(t, draw_function, x, y, *args):
    """Move to a position and call a drawing helper with its arguments."""
    jump_to(t, x, y)
    draw_function(t, *args)

def draw_cloud(t, x, y, lobes):
    """Draw a cloud from lobes given as (x_offset, y_offset, radius)."""
    t.pencolor("white")
    for x_offset, y_offset, radius in lobes:
        jump_to(t, x + x_offset, y + y_offset)
        draw_circle(t, radius, "white") # multiple circles overlapping each other to create a cloud

def draw_boat(t, x, y):
    """Draw a simple boat at the specified position."""
    # Draw boat base - a small rectangle
    draw_shape_at(t, draw_rectangle, x, y, 100, 25, "saddlebrown")
    
    # Draw boat mast - skinny rectangle coming up from boat base
    draw_shape_at(t, draw_rectangle, x + 50, y + 100, 4, 100, "saddlebrown")
    
    # Draw sail of boat - triangle on top of mast
    draw_shape_at(t, draw_triangle, x + 5, y + 50, 90, "lavender")

def draw_sandcastle(t, x, y):
    """Draw a simple sandcastle at the specified position."""
    # Draw sandcastle base - rectangle
    draw_shape_at(t, draw_rectangle, x, y, 100, 50, "navajowhite")

    # Draw left tower and roof
    draw_shape_at(t, draw_square, x, y + 30, 30, "navajowhite")
    draw_shape_at(t, draw_triangle, x, y + 30, 30, "firebrick")

    # Draw right tower and roof
    draw_shape_at(t, draw_square, x + 70, y + 30, 30, "navajowhite")
    draw_shape_at(t, draw_triangle, x + 70, y + 30, 30, "firebrick")

    # Draw sandcastle door
    draw_shape_at(t, draw_rectangle, x + 40, y - 20, 20, 30, "saddlebrown")

    # Draw sandcastle windows
    draw_shape_at(t, draw_square, x + 5, y - 10, 20, "lightblue")
    draw_shape_at(t, draw_square, x + 75, y - 10, 20, "lightblue")


#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    # Set background color
    screen = t.getscreen()
    screen.bgcolor("pink")
    # Drawing a beach scene at sunset time
   
    # Draw Sun - circle
    draw_sun(t, 0, -50, 60,)
   
    # Draw ocean - rectangle covering bottom two quadrants
    draw_shape_at(t, draw_rectangle, -400, 0, 800, 150, "steelblue")
    
    # Draw Sand - rectangle directly below ocean
    draw_shape_at(t, draw_rectangle, -400, -150, 800, 250, "wheat")
    
    # Draw clouds
    draw_cloud(t, -280, 160, [(0, 0, 30), (30, 10, 40), (70, 0, 30)])
    draw_cloud(t, -80, 200, [(0, 0, 25), (25, 8, 35), (65, 0, 25)])
    draw_cloud(t, 70, 192, [(0, 0, 22), (25, 6, 30), (55, 0, 22)])
    draw_cloud(t, 230, 175, [(0, 0, 20), (20, 7, 28), (50, 0, 20)])

    # Draw black birds around the clouds
    t.pensize(2)
    t.pencolor("black")
    for x, y, size in [(-200, 50, 14), (-170, 275, 18), (-45, 100, 15), (200, 285, 20), (300, 255, 16)]:
        t.setheading(150)
        draw_shape_at(t, draw_curve, x, y, size, -30)
        t.setheading(30)
        draw_shape_at(t, draw_curve, x, y, size, 30)
    t.pensize(1)
    t.setheading(0) # reset heading to default

    # Draw boat
    draw_boat(t, 130, -40)
    
    # Draw a sandcastle on left side of sand
    draw_sandcastle(t, -250, -220)

    # Draw umbrella on right side of sand
    draw_shape_at(t, draw_rectangle, 200, -220, 5, 70, "white")  # umbrella pole
    draw_shape_at(t, draw_triangle, 160, -220, 80, "red")  # top of umbrella

    # Draw beach ball next to umbrella
    draw_shape_at(t, draw_circle, 160, -280, 20, "white")  # beach ball
    draw_shape_at(t, draw_polygon, 150, -244, 6, 19, "darksalmon")  # Beach ball segments

    # Draw starfish
    draw_shape_at(t, draw_polygon, -100, -250, 5, 30, "gold")  # Starfish
    draw_shape_at(t, draw_polygon, -95, -255, 5, 20, "orange")  # insde of starfish


# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()


# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()
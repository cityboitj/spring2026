import turtle  # Import the turtle graphics library for drawing
# Set up the drawing screen
screen = turtle.Screen()        # Create a screen for the turtle to draw on
screen.bgcolor("black")         # Set the background color to black (makes colors pop!)
# Set up the turtle (a.k.a. our "pen")
pen = turtle.Turtle()           # Create a turtle named 'pen'
pen.speed(0)                    # Set the speed to the fastest (0 is instant drawing)
pen.pensize(2)                  # Set the width of the pen lines

# List of colors the turtle will cycle through while drawing
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# Draw a colorful spiral pattern
for i in range(360):            # Repeat 360 times
    pen.pencolor(colors[i % 6])# Change color every loop, cycle through the 6 colors
    pen.forward(i * 2 / 3)      # Move forward more each time to make a spiral
    pen.left(156)                # Turn left slightly to start curving
pen.hideturtle()                # Hide the turtle after drawing is done
screen.mainloop()               # Keep the window open until it's manually closed
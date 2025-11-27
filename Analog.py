import turtle
import time
import math

# Clock dimensions
CLOCK_RADIUS = 200
HAND_LENGTH_HOUR = 100
HAND_LENGTH_MINUTE = 150
HAND_LENGTH_SECOND = 120

# Clock colors
COLOR_CLOCK_BOUNDARY = "black"
COLOR_HOUR_HAND = "black"
COLOR_MINUTE_HAND = "blue"
COLOR_SECOND_HAND = "Pink"
COLOR_MARKINGS = "black"
BACKGROUND_COLOR = "white"

# Hand widths
WIDTH_HOUR_HAND = 6
WIDTH_MINUTE_HAND = 4
WIDTH_SECOND_HAND = 5

def setup_screen():
    screen = turtle.Screen()
    screen.setup(width=600, height=700)
    screen.bgcolor(BACKGROUND_COLOR)
    screen.title("Analog Clock - Computer Graphics Project")
    screen.tracer(0)  # Disable automatic screen updates for smooth animation
    return screen

def draw_clock_face():
    # Create a turtle for drawing the clock face
    face_pen = turtle.Turtle()
    face_pen.hideturtle()
    face_pen.speed(0)

    # Draw the circular boundary
    face_pen.penup()
    face_pen.goto(0, -CLOCK_RADIUS)
    face_pen.pendown()
    face_pen.pensize(3)
    face_pen.color(COLOR_CLOCK_BOUNDARY)
    face_pen.circle(CLOCK_RADIUS)

    # Draw hour markings (12 lines radiating from center)
    face_pen.penup()
    face_pen.goto(0, 0)
    face_pen.setheading(90)  # Point upward (12 o'clock position)

    for hour in range(12):
        face_pen.penup()
        face_pen.forward(CLOCK_RADIUS - 20)
        face_pen.pendown()
        face_pen.pensize(3)
        face_pen.color(COLOR_MARKINGS)
        face_pen.forward(15)

        # Go back to center for next marking
        face_pen.penup()
        face_pen.goto(0, 0)

        # Rotate 30 degrees for next hour marking (360° / 12 = 30°)
        face_pen.right(30)

    return face_pen


def draw_hour_numbers():
    number_pen = turtle.Turtle()
    number_pen.hideturtle()
    number_pen.penup()
    number_pen.speed(0)

    for hour in range(1, 13):
        # Calculate angle: 12 is at 90°, 3 is at 0°, 6 is at -90°, etc.
        angle = math.radians(90 - (hour * 30))

        # Calculate position using trigonometry
        x = (CLOCK_RADIUS - 40) * math.cos(angle)
        y = (CLOCK_RADIUS - 40) * math.sin(angle)

        number_pen.goto(x, y - 10)  # Adjust y for text centering
        number_pen.color(COLOR_MARKINGS)
        number_pen.write(str(hour), align="center", font=("Arial", 14, "bold"))

    return number_pen


# ============================================================================
# CLOCK HANDS DRAWING FUNCTIONS
# ============================================================================

def draw_hand(length, angle, color, width):
    """
    Draw a single clock hand at the specified angle.
    
    Args:
        length (int): Length of the hand
        angle (float): Angle in degrees (0° = 3 o'clock, 90° = 12 o'clock)
        color (str): Color of the hand
        width (int): Thickness of the hand
    
    Demonstrates:
    - Line drawing using turtle graphics
    - Trigonometric coordinate calculation
    - Angular transformations
    """
    hand = turtle.Turtle()
    hand.hideturtle()
    hand.speed(0)
    hand.penup()
    hand.goto(0, 0)
    hand.setheading(90)  # Start pointing upward
    hand.right(angle)    # Rotate to desired angle
    hand.pendown()
    hand.pensize(width)
    hand.color(color)
    hand.forward(length)

    return hand


def calculate_angles(hours, minutes, seconds):
    """
    Calculate the angles for each clock hand based on current time.
    
    Args:
        hours (int): Current hour (0-23)
        minutes (int): Current minutes (0-59)
        seconds (int): Current seconds (0-59)
    
    Returns:
        tuple: (hour_angle, minute_angle, second_angle) in degrees
    
    Angle Calculations:
    - Hour hand: moves 30° per hour + 0.5° per minute
    - Minute hand: moves 6° per minute + 0.1° per second
    - Second hand: moves 6° per second
    
    Note: Angles are measured clockwise from 12 o'clock position
    """
    # Convert 24-hour format to 12-hour format
    hours = hours % 12

    # Calculate angles (clockwise from 12 o'clock)
    hour_angle = (hours * 30) + (minutes * 0.5)
    minute_angle = (minutes * 6) + (seconds * 0.1)
    second_angle = seconds * 6

    return hour_angle, minute_angle, second_angle


def draw_all_hands(hours, minutes, seconds):
    """
    Draw all three clock hands at their current positions.
    
    Args:
        hours (int): Current hour
        minutes (int): Current minutes
        seconds (int): Current seconds
    
    Returns:
        tuple: (hour_hand, minute_hand, second_hand) turtle objects
    """
    # Calculate angles for each hand
    hour_angle, minute_angle, second_angle = calculate_angles(hours, minutes, seconds)

    # Draw each hand
    hour_hand = draw_hand(HAND_LENGTH_HOUR, hour_angle, COLOR_HOUR_HAND, WIDTH_HOUR_HAND)
    minute_hand = draw_hand(HAND_LENGTH_MINUTE, minute_angle, COLOR_MINUTE_HAND, WIDTH_MINUTE_HAND)
    second_hand = draw_hand(HAND_LENGTH_SECOND, second_angle, COLOR_SECOND_HAND, WIDTH_SECOND_HAND)

    # Draw center dot
    center = turtle.Turtle()
    center.hideturtle()
    center.penup()
    center.goto(0, 0)
    center.dot(12, "black")

    return hour_hand, minute_hand, second_hand


# ============================================================================
# DIGITAL TIME DISPLAY (BONUS FEATURE)
# ============================================================================

def display_digital_time(hours, minutes, seconds):
    """
    Display digital time below the analog clock.
    
    Args:
        hours (int): Current hour (0-23)
        minutes (int): Current minutes (0-59)
        seconds (int): Current seconds (0-59)
    
    Bonus Feature: Provides reference digital time display
    """
    digital_pen = turtle.Turtle()
    digital_pen.hideturtle()
    digital_pen.penup()
    digital_pen.speed(0)
    digital_pen.goto(0, -CLOCK_RADIUS - 50)
    digital_pen.color("black")

    # Format time as HH:MM:SS
    time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    digital_pen.write(time_str, align="center", font=("Arial", 20, "bold"))

    return digital_pen


# ============================================================================
# MAIN ANIMATION LOOP
# ============================================================================

def update_clock(screen):
    """
    Main animation loop that continuously updates the clock.
    
    This function:
    1. Gets the current system time
    2. Clears only the previous hands (not the entire screen)
    3. Redraws hands at new positions
    4. Updates the display
    5. Waits for next update cycle
    
    Demonstrates real-time animation and display refresh concepts.
    """
    # Create turtles for hands that will be reused
    hour_hand = turtle.Turtle()
    hour_hand.hideturtle()
    hour_hand.speed(0)

    minute_hand = turtle.Turtle()
    minute_hand.hideturtle()
    minute_hand.speed(0)

    second_hand = turtle.Turtle()
    second_hand.hideturtle()
    second_hand.speed(0)

    digital_pen = turtle.Turtle()
    digital_pen.hideturtle()
    digital_pen.speed(0)

    center_dot = turtle.Turtle()
    center_dot.hideturtle()
    center_dot.speed(0)

    while True:
        # Get current system time
        current_time = time.localtime()
        hours = current_time.tm_hour
        minutes = current_time.tm_min
        seconds = current_time.tm_sec

        # Calculate angles for each hand
        hour_angle, minute_angle, second_angle = calculate_angles(hours, minutes, seconds)

        # Clear only the hands and digital time (not the entire screen)
        hour_hand.clear()
        minute_hand.clear()
        second_hand.clear()
        digital_pen.clear()
        center_dot.clear()

        # Draw hour hand
        hour_hand.penup()
        hour_hand.goto(0, 0)
        hour_hand.setheading(90)
        hour_hand.right(hour_angle)
        hour_hand.pendown()
        hour_hand.pensize(WIDTH_HOUR_HAND)
        hour_hand.color(COLOR_HOUR_HAND)
        hour_hand.forward(HAND_LENGTH_HOUR)

        # Draw minute hand
        minute_hand.penup()
        minute_hand.goto(0, 0)
        minute_hand.setheading(90)
        minute_hand.right(minute_angle)
        minute_hand.pendown()
        minute_hand.pensize(WIDTH_MINUTE_HAND)
        minute_hand.color(COLOR_MINUTE_HAND)
        minute_hand.forward(HAND_LENGTH_MINUTE)

        # Draw second hand
        second_hand.penup()
        second_hand.goto(0, 0)
        second_hand.setheading(90)
        second_hand.right(second_angle)
        second_hand.pendown()
        second_hand.pensize(WIDTH_SECOND_HAND)
        second_hand.color(COLOR_SECOND_HAND)
        second_hand.forward(HAND_LENGTH_SECOND)

        # Draw center dot
        center_dot.penup()
        center_dot.goto(0, 0)
        center_dot.dot(12, "black")

        # Display digital time (bonus feature)
        digital_pen.penup()
        digital_pen.goto(0, -CLOCK_RADIUS - 50)
        digital_pen.color("black")
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        digital_pen.write(time_str, align="center", font=("Arial", 20, "bold"))

        # Update the screen to show all drawings
        screen.update()

        # Wait for 1 second before next update
        time.sleep(1)


# ============================================================================
# MAIN PROGRAM ENTRY POINT
# ============================================================================

def main():
    """
    Main function to start the analog clock program.
    
    This function initializes the graphics environment and starts
    the animation loop.
    """
    print("=" * 60)
    print("ANALOG CLOCK - COMPUTER GRAPHICS PROJECT")
    print("=" * 60)
    print("\nStarting analog clock...")
    print("The clock will display real-time movement of all hands.")
    print("Close the window to exit the program.")
    print("\nConcepts Demonstrated:")
    print("  - Circle and line drawing")
    print("  - Trigonometric coordinate transformations")
    print("  - Real-time animation")
    print("  - Angular rotations")
    print("=" * 60)

    # Set up the screen
    screen = setup_screen()

    # Draw initial clock face (only once - it stays static)
    draw_clock_face()
    draw_hour_numbers()
    screen.update()

    # Start the animation loop (only hands will be redrawn)
    try:
        update_clock(screen)
    except turtle.Terminator:
        print("\nClock window closed. Program terminated.")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")

    # Keep window open until user closes it
    turtle.done()


# ============================================================================
# RUN THE PROGRAM
# ============================================================================

if __name__ == "__main__":
    main()

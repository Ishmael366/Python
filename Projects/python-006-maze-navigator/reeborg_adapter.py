# Paste into the Reeborg Maze world, where these movement functions are provided.
def turn_right():
    turn_left()
    turn_left()
    turn_left()

while front_is_clear() and not at_goal():
    move()
turn_left()
while not at_goal():
    if right_is_clear():
        turn_right()
        move()
    elif front_is_clear():
        move()
    else:
        turn_left()

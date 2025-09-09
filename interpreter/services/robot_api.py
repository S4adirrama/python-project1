# Robot state variables
robot_x = 0
robot_y = 0
robot_direction = 0  # 0=north, 1=east, 2=south, 3=west
robot_has_key = False
robot_flag = False
robot_world = []
success = False

def load_map(map_file):
    global robot_world, robot_x, robot_y
    
    with open(map_file, 'r') as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    
    robot_world = []
    robot_x, robot_y = 0, 0
    
    for i, line in enumerate(lines):
        row = []
        for j, char in enumerate(line):
            if char == 'R':
                robot_x, robot_y = i, j
                row.append('.')
            else:
                row.append(char)
        robot_world.append(row)

def init_robot():
    #Initialize robot with default world
    global robot_world, robot_x, robot_y, robot_direction, robot_has_key, robot_flag
    
    robot_world = []
    robot_x = 1
    robot_y = 1
    robot_direction = 1
    robot_has_key = False
    robot_flag = False

def get_front_position():
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    dx, dy = directions[robot_direction]
    return robot_x + dx, robot_y + dy

def is_front_clear():
    fx, fy = get_front_position()
    
    if fx < 0 or fx >= len(robot_world) or fy < 0 or fy >= len(robot_world[fx]):
        return False
    
    return robot_world[fx][fy] != '#'

def is_on_key():
    return robot_world[robot_x][robot_y] == 'K'

def is_at_door():
    return robot_world[robot_x][robot_y] == 'D'

def is_at_exit():
    if robot_world[robot_x][robot_y] == 'E':
        global success
        success = True
        return True
    return False

def move_forward():
    global robot_x, robot_y
    if is_front_clear():
        fx, fy = get_front_position()
        robot_x, robot_y = fx, fy
        print(f"Robot moves to position ({robot_x}, {robot_y})")
        return True
    else:
        print("Cannot move, obstacle!")
        return False

def turn_left():
    global robot_direction
    robot_direction = (robot_direction - 1) % 4
    directions = ["north", "east", "south", "west"]
    print(f"Robot turns left, now facing {directions[robot_direction]}")

def turn_right():
    global robot_direction
    robot_direction = (robot_direction + 1) % 4
    directions = ["north", "east", "south", "west"]
    print(f"Robot turns right, now facing {directions[robot_direction]}")

def pick_key():
    if is_on_key():
        global robot_has_key
        robot_has_key = True
        robot_world[robot_x][robot_y] = '.'
        print("Robot picked up key!")
        return True
    else:
        print("No key here!")
        return False

def open_door():
    global robot_has_key, success
    if is_at_door() and robot_has_key:
        robot_world[robot_x][robot_y] = '.'
        robot_has_key = False
        print("Robot opened door with key!")
        success = True
        return True
    elif is_at_door() and not robot_has_key:
        print("Need key to open door!")
        return False
    else:
        print("No door here!")
        return False

def set_flag():
    global robot_flag
    robot_flag = True
    print("Flag set")

def clear_flag():
    global robot_flag
    robot_flag = False
    print("Flag cleared")

def is_flag_set():
    return robot_flag

def get_success():
    return success
from .robot_api import *

# Global variables for execution
should_break = False

def execute_program(program):
    global should_break
    should_break = False
    
    print("Starting program execution")
    
    for statement in program:
        if should_break:
            break
        execute_statement(statement)
    
    print("Program completed")

def execute_statement(statement):
    global should_break
    
    if statement[0] == "MOVE":
        move_forward()
    elif statement[0] == "LEFT":
        turn_left()
    elif statement[0] == "RIGHT":
        turn_right()
    elif statement[0] == "PICK":
        pick_key()
    elif statement[0] == "OPEN":
        open_door()
    elif statement[0] == "SET_FLAG":
        set_flag()
    elif statement[0] == "CLEAR_FLAG":
        clear_flag()
    elif statement[0] == "BREAK":
        should_break = True
    elif statement[0] == "IF":
        execute_if(statement[1], statement[2], statement[3])
    elif statement[0] == "LOOP":
        execute_loop(statement[1])
    elif statement[0] == "SWEEP":
        execute_sweep()
    elif statement[0] == "SHIFT_RIGHT":
        execute_shift_right()
    elif statement[0] == "SHIFT_LEFT":
        execute_shift_left()

def execute_if(condition, if_body, else_body):
    global should_break
    
    # Check condition
    condition_met = False
    if condition == "FRONT":
        condition_met = is_front_clear()
    elif condition == "KEY":
        condition_met = is_on_key()
    elif condition == "DOOR":
        condition_met = is_at_door()
    elif condition == "EXIT":
        condition_met = is_at_exit()
    elif condition == "FLAG":
        condition_met = is_flag_set()
    
    # Execute corresponding block
    if condition_met:
        print(f"Condition {condition} is true")
        for stmt in if_body:
            if should_break:
                break
            execute_statement(stmt)
    else:
        print(f"Condition {condition} is false")
        for stmt in else_body:
            if should_break:
                break
            execute_statement(stmt)

def execute_loop(body):
    global should_break
    print("Starting infinite loop")
    
    while not should_break:
        for stmt in body:
            if should_break:
                break
            execute_statement(stmt)
    
    print("Loop ended")

def execute_sweep():
    global should_break
    print("Executing SWEEP")
    
    while not should_break:
        # Check exit conditions
        if is_at_exit():
            print("Exit found!")
            should_break = True
            break
        
        if is_on_key():
            pick_key()
            set_flag()
        
        if is_flag_set() and is_at_door():
            open_door()
            clear_flag()
            should_break = True
            break
        
        # Try to move forward
        if is_front_clear():
            move_forward()
        else:
            break

def execute_shift_right():
    print("Executing SHIFT-RIGHT")
    turn_right()
    move_forward()
    turn_right()

def execute_shift_left():
    print("Executing SHIFT-LEFT")
    turn_left()
    move_forward()
    turn_left()
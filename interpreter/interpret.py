import sys
import os


from services.tokenize import tokenize
from services.parser import parse_program
from services.executor import execute_program
from services.robot_api import init_robot, load_map, get_success

def main():
    print("=== Vault Runner Language Interpreter ===")
    
    # Read map from first line of main.rbc
    with open("./main.rbc", 'r') as f:
        first_line = f.readline().strip()
    
    if first_line.startswith("#"):
        map_file = first_line.split(":")[1].strip()
        print(f"Loading map from tests/{map_file}")
        load_map(f"interpreter/tests/{map_file}")
    else:
        print("Using default map")
        init_robot()
    
    # Tokenization
    tokens = tokenize("./main.rbc")
    print(f"Tokenization completed. Tokens: {len(tokens)}")
    
    # Parsing
    program = parse_program(tokens)
    print(f"Parsing completed. Statements: {len(program)}")
    
    # Execution
    execute_program(program)
    
    # Check result
    if get_success():
        print("SUCCESS: Robot reached exit!")
    else:
        print("FAIL: Robot did not reach to exit")

if __name__ == "__main__":
    main()
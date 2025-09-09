# Vault Runner Language Interpreter

Simple interpreter for robot programming language in 2D world.

## How to Use

1. **Copy test code** from `tests/` folder to `main.rbc`
2. **Run interpreter**: `python interpret.py`
3. **See results** in terminal

## How to Change Maps

Each test file specifies its map in the first line:
- `# MAP: map1_corridor.txt` - Corridor map
- `# MAP: map2_room.txt` - Room map  
- `# MAP: map3_maze.txt` - Maze map

**To change maps:**
1. Copy test code to `main.rbc` (includes map specification)
2. Or manually change the first line in `main.rbc`
3. Run `python interpret.py`

## Test Files

### `tests/test1_corridor.rbc`
- **Description**: Basic corridor navigation
- **Strategy**: Find key, open door, or reach exit
- **Copy to**: `main.rbc`

### `tests/test2_room.rbc`
- **Description**: Room exploration with macros
- **Strategy**: Uses SWEEP and SHIFT macros
- **Copy to**: `main.rbc`

### `tests/test3_maze.rbc`
- **Description**: Maze navigation
- **Strategy**: Wall-following algorithm
- **Copy to**: `main.rbc`

### `tests/default_map.txt`
- **Description**: Default test map
- **Legend**: R=Robot, K=Key, D=Door, E=Exit, #=Wall, .=Empty

## Language Tokens

- **Actions**: MOVE, LEFT, RIGHT, PICK, OPEN
- **Conditions**: IF, ELSE, END, FRONT, KEY, DOOR, EXIT, FLAG
- **Loops**: LOOP, INFINITE, BREAK
- **Memory**: SET FLAG, CLEAR FLAG
- **Macros**: SWEEP, SHIFT-RIGHT, SHIFT-LEFT

## Example Usage

1. Copy `tests/test1_corridor.rbc` content to `main.rbc`
2. Run `python interpret.py`
3. Watch robot navigate and complete objective!

## Project Structure

```
interpreter/
├── interpret.py              # Main interpreter
├── main.rbc                  # Your program (copy from tests/)
├── services/
│   ├── tokenize.py          # Tokenizer
│   ├── parser.py            # Parser
│   ├── executor.py          # Executor
│   └── robot_api.py         # Robot API
└── tests/
    ├── test1_corridor.rbc   # Test 1: Corridor
    ├── test2_room.rbc       # Test 2: Room
    ├── test3_maze.rbc       # Test 3: Maze
    └── default_map.txt      # Default map
```
# Kaooa - Vulture and Crows Game

A traditional Indian abstract strategy hunt game implemented in Python using Turtle graphics.

## File Structure

```
Q5/
├── kaooa.py           # Main game file - run this to play the game
└── README.md          # This documentation file
```

### File Descriptions

- **kaooa.py** - The main game implementation with full Turtle graphics interface. This is the executable file to run for playing the game.
- **README.md** - Complete documentation including rules, setup instructions, and gameplay guide.

## About the Game

Kaooa (also known as "Vulture and Crows") is a traditional board game from India played on a five-pointed star (pentagram) board. It's an asymmetric strategy game where one player controls a single vulture and the other player controls seven crows.

## Game Rules

### Setup
- The game is played on a pentagram board with 10 intersection points
- One player controls the **Vulture** (yellow token)
- The other player controls **7 Crows** (cyan tokens)

### Objective
- **Vulture wins** by capturing 4 crows
- **Crows win** by trapping the vulture so it cannot make any legal move

### How to Play

#### Phase 1: Placement Phase
1. **Vulture starts**: The vulture is pre-placed at the top position of the star (position 0)
2. **Crows place first**: Player places one crow on any vacant intersection
3. **Vulture moves**: Player moves the vulture to an adjacent vacant intersection (vulture can also capture during placement!)
4. **Alternating turns**: Crows place one crow, then vulture moves (repeat)
5. This continues until all 7 crows are placed on the board

#### Phase 2: Movement Phase
Once all crows are placed, the movement phase begins:

**Crow Movement:**
- Crows can move from one intersection to an adjacent vacant intersection
- Only one move per turn
- No jumping or capturing allowed for crows

**Vulture Movement:**
- Vulture can move to an adjacent vacant intersection
- Vulture can jump over a crow in a straight line to capture it
- Captured crows are removed from the board
- Only one jump per turn

### Winning the Game
- **Vulture wins**: Captures 4 or more crows
- **Crows win**: Surround and blockade the vulture with no legal moves available

## How to Run

### Requirements
- Python 3.x (or higher)
- Turtle graphics library (included in standard Python installation)
- Math library (included in standard Python installation)

**Note:** No additional package installation required - all libraries are built-in!

### Running the Game

Execute the following command to start the game:

```cmd
python kaooa.py
```

This will open a graphical window with the full interactive game board.

### Quick Start Commands

**Windows (Command Prompt):**
```cmd
cd Q5
python kaooa.py
```

**Windows (PowerShell):**
```powershell
cd Q5
python kaooa.py
```

**macOS/Linux:**
```bash
cd Q5
python3 kaooa.py
```

### Alternative: Run with Full Path

If you're in the parent directory:

**Windows:**
```cmd
python Q5\kaooa.py
```

**macOS/Linux:**
```bash
python3 Q5/kaooa.py
```

### Playing the Game
1. Run the program - a graphical window will open showing the star-shaped board
2. **Placement Phase**:
   - The vulture (yellow with 'V') starts at the top of the star
   - Click on any empty position to place a crow (cyan with 'C')
   - The vulture will then be able to move to an adjacent position
   - Continue alternating (crow placement → vulture movement) until all 7 crows are placed
3. **Movement Phase**:
   - Click on your piece to select it (it will be highlighted in blue)
   - Click on a valid destination to move
   - The game will automatically enforce legal moves
4. **Keyboard Shortcuts**:
   - Press **'Q'** to quit the game
   - Press **'R'** to reset and start a new game
5. The status bar shows:
   - Current player's turn
   - Number of crows placed
   - Number of crows captured
   - Game outcome when finished

## Game Board

The game is played on a pentagram (5-pointed star) with 10 positions:
- 5 outer vertices (star points)
- 5 inner vertices (pentagon intersections)

```
        0
       /|\
      / | \
     5  |  6
    /\  |  /\
   /  \ | /  \
  4----9-7----1
   \  / | \  /
    \/  |  \/
     8  |  7
      \ | /
       \|/
        2-3
```

## Strategy Tips

### For Vulture Player:
- Try to capture isolated crows
- Force crows into positions where they can be jumped
- Maintain mobility and avoid getting boxed in
- Need to capture 4 crows to win

### For Crow Player:
- Work together to surround the vulture
- Don't leave crows isolated
- Create formations that limit vulture movement
- Use all 7 crows to create a trap
- Focus on restricting vulture's movement options

## Game Features

- **Interactive GUI**: Click-based interface using Turtle graphics
- **Visual Feedback**: Selected pieces are highlighted
- **Automatic Rule Enforcement**: Only legal moves are allowed
- **Game Status Display**: Shows current turn, score, and game state
- **Win Detection**: Automatically detects and announces the winner

## Implementation Details

### Technologies Used
- **Python 3**: Core programming language
- **Turtle Graphics**: For visual board and game pieces
- **Math Library**: For calculating pentagram coordinates

### Key Components
- `KaooaGame` class: Main game logic and state management
- Board representation: 10-position array with adjacency list
- Move validation: Checks for legal crow and vulture moves
- Capture detection: Identifies valid vulture jumps
- Win condition checking: Detects trapped pieces or captured crows

## References

- Game Rules: [What Do We Do All Day - Kaooa](https://www.whatdowedoallday.com/kaooa/)
- Video Tutorial: [YouTube - How to Play Kaooa](https://www.youtube.com/watch?v=Jzeug1XTRQM)

## Author

Created as part of Python programming assignment Q5.

## License

This is an educational project implementing a traditional public domain game.

---

**Enjoy playing Kaooa!** 🦅 vs 🐦🐦🐦🐦🐦🐦🐦

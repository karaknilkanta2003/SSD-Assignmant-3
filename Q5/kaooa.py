"""
Kaooa Board Game - Traditional Indian Board Game
A two-player game where vulture tries to capture crows and crows try to trap the vulture.
"""

import turtle
import math

class KaooaGame:
    def __init__(self):
        # Game state
        self.board_positions = self._create_board_positions()
        self.connections = self._create_connections()
        self.straight_lines = self._create_straight_lines()
        self.crows = []  # List of crow positions
        self.vulture = None  # Vulture position
        self.current_player = "CROW"  # CROW or VULTURE
        self.crows_placed = 0  # Number of crows placed on board
        self.crows_captured = 0  # Number of crows captured by vulture
        self.selected_piece = None  # For moving pieces
        self.game_over = False
        
        # Setup turtle screen
        self.screen = turtle.Screen()
        self.screen.setup(width=900, height=900)
        self.screen.bgcolor("white")
        self.screen.title("Kaooa - The Crow and Vulture Game")
        self.screen.tracer(0)
        
        # Create drawing turtle
        self.drawer = turtle.Turtle()
        self.drawer.hideturtle()
        self.drawer.speed(0)
        
        # Create piece turtles
        self.piece_turtles = {}
        
        # Draw the board
        self.draw_board()
        self.draw_instructions()
        self.draw_buttons()
        
        # Setup mouse click and keyboard
        self.screen.onclick(self.handle_click)
        self.screen.onkey(self.quit_game, 'q')
        self.screen.onkey(self.quit_game, 'Q')
        self.screen.onkey(self.reset_game, 'r')
        self.screen.onkey(self.reset_game, 'R')
        self.screen.listen()
        
        turtle.done()
    
    def _create_board_positions(self):
        """Create the 10 positions of the star board"""
        positions = {}
        center_x, center_y = 0, 0
        outer_radius = 250
        inner_radius = 95
        
        # 5 outer points of the star (tips)
        # Starting from top and going clockwise
        for i in range(5):
            angle = math.radians(90 - i * 72)  # Start at top (90 degrees)
            positions[i] = (center_x + outer_radius * math.cos(angle),
                           center_y + outer_radius * math.sin(angle))
        
        # 5 inner points of the star (between tips)
        # These are offset by 36 degrees from outer points
        for i in range(5):
            angle = math.radians(90 - 36 - i * 72)  # Offset by 36 degrees
            positions[i + 5] = (center_x + inner_radius * math.cos(angle),
                               center_y + inner_radius * math.sin(angle))
        
        return positions
    
    def _create_connections(self):
        """
        Create valid connections between positions.
        This matches the lines drawn in draw_board.
        """
        connections = {
            0: [5, 9],
            1: [5, 6],
            2: [6, 7],
            3: [7, 8],
            4: [8, 9],
            5: [0, 1, 6, 9],
            6: [1, 2, 5, 7],
            7: [2, 3, 6, 8],
            8: [3, 4, 7, 9],
            9: [0, 4, 5, 8]
        }
        return connections

    def _create_straight_lines(self):
        """
        Defines ONLY straight lines for jumping on the Kaooa board.
        Straight lines: Outer star tip → Inner pentagon point → Opposite outer star tip
        These are the spokes/radii that pass through the center of the star.
        """
        lines = [
            # Each spoke: outer tip → adjacent inner point → opposite outer tip
            (0, 5, 6), # Top → inner → Right
            (6, 5, 0), 
            (0, 9, 8),  # Top → inner → Left-top
            (8, 9, 0),
            (1, 6, 7),  # Right → inner → Bottom-right
            (7, 6, 1),
            (2, 7, 8),  # Bottom-right → inner → Bottom-left
            (8, 7, 2),
            (3, 8, 9),  # Bottom-left → inner → Left-top
            (9, 8, 3),
            (4, 9, 5),  # Left-top → inner → Top
            (5, 9, 4),
            (4, 8, 7),  # Left-top → inner → Bottom-left
            (7, 8, 4),
            (1, 5, 9),  # Right → inner → Top
            (9, 5, 1),
            (2, 6, 5),  # Bottom-right → inner → Right
            (5, 6, 2),
            (3, 7, 6),  # Bottom-left → inner → Bottom-right
            (6, 7, 3),
        ]
        
        all_lines = set()
        for line in lines:
            all_lines.add(line)
            all_lines.add(line[::-1]) # Add the reverse direction
            
        return all_lines
    
    def draw_board(self):
        """Draw the beautiful star board with gradient effects"""
        self.drawer.clear()
        
        # Draw decorative border
        self.drawer.penup()
        self.drawer.goto(-380, 380)
        self.drawer.pendown()
        self.drawer.pensize(5)
        self.drawer.color("#8B4513")
        for _ in range(4):
            self.drawer.forward(760)
            self.drawer.right(90)
        
        # Draw title with shadow effect
        self.drawer.penup()
        self.drawer.goto(2, 348)
        self.drawer.color("#D2691E")
        self.drawer.write("KAOOA", align="center", 
                         font=("Arial", 36, "bold"))
        self.drawer.goto(0, 350)
        self.drawer.color("#8B4513")
        self.drawer.write("KAOOA", align="center", 
                         font=("Arial", 36, "bold"))
        
        # Draw subtitle
        self.drawer.goto(0, 310)
        self.drawer.color("#654321")
        self.drawer.write("The Crow and Vulture Game", align="center", 
                         font=("Arial", 14, "italic"))
        
        # Draw the five-pointed star
        self.drawer.pensize(4)
        self.drawer.color("#CD853F")
        
        # Draw outer star (connecting the 5 tips)
        star_order = [0, 2, 4, 1, 3, 0]  # Order to create a star
        self.drawer.penup()
        self.drawer.goto(self.board_positions[star_order[0]])
        self.drawer.pendown()
        for point in star_order[1:]:
            self.drawer.goto(self.board_positions[point])
        
        # Draw inner pentagon (connecting the 5 inner points)
        inner_order = [5, 6, 7, 8, 9, 5]
        self.drawer.penup()
        self.drawer.goto(self.board_positions[inner_order[0]])
        self.drawer.pendown()
        self.drawer.color("#DEB887")
        self.drawer.pensize(3)
        for point in inner_order[1:]:
            self.drawer.goto(self.board_positions[point])
        
        # Connect outer tips to adjacent inner points
        self.drawer.color("#D2691E")
        self.drawer.pensize(3)
        connections_to_draw = [
            (0, 5), (0, 9),  # Top to inner points
            (1, 5), (1, 6),  # Right top to inner points
            (2, 6), (2, 7),  # Right bottom to inner points
            (3, 7), (3, 8),  # Left bottom to inner points
            (4, 8), (4, 9)   # Left top to inner points
        ]
        
        for start, end in connections_to_draw:
            self.drawer.penup()
            self.drawer.goto(self.board_positions[start])
            self.drawer.pendown()
            self.drawer.goto(self.board_positions[end])
        
        # Draw all position points with 3D effect
        for pos_id, (x, y) in self.board_positions.items():
            self.drawer.penup()
            self.drawer.goto(x + 1, y - 1)
            self.drawer.dot(17, "#654321")  # Shadow
            self.drawer.goto(x, y)
            self.drawer.dot(15, "#8B4513")  # Main dot
        
        self.screen.update()
    
    def draw_instructions(self):
        """Draw game instructions and status"""
        # Status panel background
        self.drawer.penup()
        self.drawer.goto(-420, 340)
        self.drawer.pendown()
        self.drawer.fillcolor("#FFF8DC")
        self.drawer.begin_fill()
        self.drawer.pensize(2)
        self.drawer.color("#8B4513")
        for _ in range(2):
            self.drawer.forward(180)
            self.drawer.right(90)
            self.drawer.forward(90)
            self.drawer.right(90)
        self.drawer.end_fill()
        
        self.drawer.penup()
        self.drawer.goto(-410, 320)
        self.drawer.color("#000000")
        self.drawer.write(f"Crows Placed: {self.crows_placed}/7", 
                         font=("Arial", 12, "bold"))
        
        self.drawer.goto(-410, 295)
        self.drawer.write(f"Crows Captured: {self.crows_captured}/4", 
                         font=("Arial", 12, "bold"))
        
        self.drawer.goto(-410, 265)
        status_color = "#006400" if self.current_player == "CROW" else "#8B0000"
        self.drawer.color(status_color)
        
        if self.game_over:
            winner = "CROWS" if self.crows_captured < 4 else "VULTURE"
            self.drawer.goto(0, 0)
            # Draw game over banner
            self.drawer.fillcolor("#FFD700")
            self.drawer.begin_fill()
            self.drawer.goto(-200, 50)
            self.drawer.pendown()
            for _ in range(2):
                self.drawer.forward(400)
                self.drawer.right(90)
                self.drawer.forward(60)
                self.drawer.right(90)
            self.drawer.end_fill()
            self.drawer.penup()
            self.drawer.goto(0, 10)
            self.drawer.color("#8B0000")
            self.drawer.write(f"GAME OVER!", align="center",
                             font=("Arial", 24, "bold"))
            self.drawer.goto(0, -20)
            self.drawer.write(f"{winner} WIN!", align="center",
                             font=("Arial", 20, "bold"))
        elif self.vulture is None:
            self.drawer.write(f"Turn: Place Vulture", 
                            font=("Arial", 12, "bold"))
        elif self.crows_placed < 7:
            if self.current_player == "CROW":
                self.drawer.write(f"Turn: Place Crow #{self.crows_placed + 1}", 
                                font=("Arial", 12, "bold"))
            else:
                self.drawer.write(f"Turn: Move/Jump Vulture", 
                                font=("Arial", 12, "bold"))
        else:
            action = "Move Crow" if self.current_player == "CROW" else "Move/Jump Vulture"
            self.drawer.write(f"Turn: {action}", 
                             font=("Arial", 12, "bold"))
        
        # Draw legend with background
        self.drawer.penup()
        self.drawer.goto(230, 340)
        self.drawer.pendown()
        self.drawer.fillcolor("#FFF8DC")
        self.drawer.begin_fill()
        self.drawer.pensize(2)
        self.drawer.color("#8B4513")
        for _ in range(2):
            self.drawer.forward(180)
            self.drawer.right(90)
            self.drawer.forward(90)
            self.drawer.right(90)
        self.drawer.end_fill()
        
        self.drawer.penup()
        self.drawer.goto(280, 320)
        self.drawer.color("#000000")
        self.drawer.write("Legend:", font=("Arial", 12, "bold"))
        
        # Crow symbol
        self.drawer.goto(280, 285)
        self.drawer.color("black")
        self.drawer.write("C", align="center", font=("Arial", 20, "bold"))
        self.drawer.goto(310, 285)
        self.drawer.write("= Crow", font=("Arial", 11, "normal"))
        
        # Vulture symbol
        self.drawer.goto(280, 250)
        self.drawer.color("black")
        self.drawer.write("V", align="center", font=("Arial", 20, "bold"))
        self.drawer.goto(310, 250)
        self.drawer.write("= Vulture", font=("Arial", 11, "normal"))
        
        self.screen.update()
    
    def draw_piece(self, position, piece_type):
        """Draw a game piece at given position as text (C or V)"""
        x, y = self.board_positions[position]
        
        self.drawer.penup()
        self.drawer.goto(x, y - 12)
        
        if piece_type == "CROW":
            self.drawer.color("black")
            self.drawer.write("C", align="center", font=("Arial", 24, "bold"))
        else:  # VULTURE
            self.drawer.color("black")
            self.drawer.write("V", align="center", font=("Arial", 24, "bold"))
        
        self.screen.update()
    
    def highlight_position(self, position, color="#FFD700"):
        """Highlight a position with pulsing effect"""
        x, y = self.board_positions[position]
        self.drawer.penup()
        self.drawer.goto(x, y)
        self.drawer.dot(40, color)
        self.drawer.goto(x, y)
        self.drawer.dot(35, color)
        self.screen.update()
    
    def get_clicked_position(self, x, y):
        """Get board position from click coordinates"""
        min_dist = float('inf')
        closest_pos = None
        
        for pos_id, (px, py) in self.board_positions.items():
            dist = math.sqrt((x - px)**2 + (y - py)**2)
            if dist < min_dist and dist < 30:  # Click within 30 pixels
                min_dist = dist
                closest_pos = pos_id
        
        return closest_pos
    
    def is_valid_move(self, from_pos, to_pos):
        """Check if move is valid"""
        # Target must be empty
        if to_pos in self.crows or to_pos == self.vulture:
            return False
        
        # Must be connected
        if to_pos not in self.connections[from_pos]:
            return False
        
        return True
    
    def is_straight_line(self, pos1, pos2, pos3):
        """Checks the pre-defined graph lines."""
        return (pos1, pos2, pos3) in self.straight_lines

    def get_all_valid_jumps(self, from_pos):
        """Returns a dict of all valid jumps: {to_pos: middle_pos}"""
        jumps = {}
        # Iterate over all possible middle positions
        for middle_pos in self.connections[from_pos]:
            # If the middle position is a crow
            if middle_pos in self.crows:
                # Iterate over all positions connected to the crow
                for to_pos in self.connections[middle_pos]:
                    # Check if landing spot is empty
                    if (to_pos not in self.crows and 
                        to_pos != self.vulture and 
                        to_pos != from_pos):
                        
                        # Check if it forms a defined straight line
                        if self.is_straight_line(from_pos, middle_pos, to_pos):
                            jumps[to_pos] = middle_pos
        return jumps

    def check_vulture_trapped(self):
        """Correctly checks all moves AND all jumps."""
        if self.vulture is None:
            return False
        
        # 1. Check for any simple moves (to an empty adjacent spot)
        for adjacent in self.connections[self.vulture]:
            if adjacent not in self.crows and adjacent != self.vulture:
                return False  # Found an empty spot to move to
        
        # 2. Check for any valid jumps
        if self.get_all_valid_jumps(self.vulture):
            return False # Found a valid jump
        
        # No simple moves and no jumps. Vulture is trapped.
        return True
    
    def redraw_all(self):
        """Helper function to redraw entire game state"""
        self.draw_board()
        for crow_pos in self.crows:
            self.draw_piece(crow_pos, "CROW")
        if self.vulture is not None:
            self.draw_piece(self.vulture, "VULTURE")
        self.draw_instructions()
    
    def handle_click(self, x, y):
        """
        FIXED VERSION - Handles all game clicks with proper vulture movement
        """
        if self.game_over:
            return
        
        clicked_pos = self.get_clicked_position(x, y)
        if clicked_pos is None:
            # Deselect if clicking off-board
            if self.selected_piece is not None:
                self.selected_piece = None
                self.redraw_all()
            return
        
        # Phase 1: Placing pieces
        if self.crows_placed < 7:
            if self.current_player == "CROW":
                # Crow placement
                if clicked_pos not in self.crows and clicked_pos != self.vulture:
                    self.crows.append(clicked_pos)
                    self.crows_placed += 1
                    self.redraw_all()
                    self.current_player = "VULTURE"
            
            elif self.current_player == "VULTURE":
                if self.vulture is None:
                    # First vulture placement
                    if clicked_pos not in self.crows:
                        self.vulture = clicked_pos
                        self.redraw_all()
                        self.current_player = "CROW"
                else:
                    # VULTURE MOVE (DURING PLACEMENT PHASE)
                    if self.selected_piece == self.vulture:
                        # Vulture is already selected, try to move
                        valid_jumps = self.get_all_valid_jumps(self.vulture)
                        
                        if valid_jumps:
                            # FORCED JUMP - must jump if possible
                            if clicked_pos in valid_jumps:
                                crow_to_capture = valid_jumps[clicked_pos]
                                self.vulture = clicked_pos
                                self.crows.remove(crow_to_capture)
                                self.crows_captured += 1
                                self.selected_piece = None
                                if self.crows_captured >= 4:
                                    self.game_over = True
                                self.current_player = "CROW"
                                self.redraw_all()
                            else:
                                # Clicked invalid jump location - show valid jumps
                                self.draw_board()
                                for crow_pos in self.crows:
                                    self.draw_piece(crow_pos, "CROW")
                                # Highlight valid jump destinations
                                for jump_dest in valid_jumps.keys():
                                    self.highlight_position(jump_dest, "#90EE90")
                                self.highlight_position(self.vulture, "#FFD700")
                                self.draw_piece(self.vulture, "VULTURE")
                                self.draw_instructions()
                        else:
                            # NO JUMPS AVAILABLE - simple move
                            if self.is_valid_move(self.vulture, clicked_pos):
                                self.vulture = clicked_pos
                                self.selected_piece = None
                                self.current_player = "CROW"
                                self.redraw_all()
                            elif clicked_pos == self.vulture:
                                # Clicked same position - deselect
                                self.selected_piece = None
                                self.redraw_all()
                            else:
                                # Invalid move - show valid moves
                                self.draw_board()
                                for crow_pos in self.crows:
                                    self.draw_piece(crow_pos, "CROW")
                                # Highlight valid destinations
                                for adj in self.connections[self.vulture]:
                                    if self.is_valid_move(self.vulture, adj):
                                        self.highlight_position(adj, "#90EE90")
                                self.highlight_position(self.vulture, "#FFD700")
                                self.draw_piece(self.vulture, "VULTURE")
                                self.draw_instructions()
                    
                    elif clicked_pos == self.vulture:
                        # Select vulture
                        self.selected_piece = self.vulture
                        self.draw_board()
                        for crow_pos in self.crows:
                            self.draw_piece(crow_pos, "CROW")
                        self.highlight_position(self.vulture, "#FFD700")
                        self.draw_piece(self.vulture, "VULTURE")
                        self.draw_instructions()
        
        # Phase 2: All pieces placed, movement phase
        else:
            if self.current_player == "CROW":
                if self.selected_piece is None:
                    # Select a crow
                    if clicked_pos in self.crows:
                        self.selected_piece = clicked_pos
                        self.draw_board()
                        for crow_pos in self.crows:
                            if crow_pos == clicked_pos:
                                self.highlight_position(crow_pos, "#90EE90")
                            self.draw_piece(crow_pos, "CROW")
                        if self.vulture is not None:
                            self.draw_piece(self.vulture, "VULTURE")
                        self.draw_instructions()
                else:
                    # Move selected crow
                    if self.is_valid_move(self.selected_piece, clicked_pos):
                        self.crows.remove(self.selected_piece)
                        self.crows.append(clicked_pos)
                        self.selected_piece = None
                        if self.check_vulture_trapped():
                            self.game_over = True
                        self.current_player = "VULTURE"
                        self.redraw_all()
                    elif clicked_pos == self.selected_piece:
                        # Deselect crow
                        self.selected_piece = None
                        self.redraw_all()
                    elif clicked_pos in self.crows:
                        # Select different crow
                        self.selected_piece = clicked_pos
                        self.draw_board()
                        for crow_pos in self.crows:
                            if crow_pos == clicked_pos:
                                self.highlight_position(crow_pos, "#90EE90")
                            self.draw_piece(crow_pos, "CROW")
                        if self.vulture is not None:
                            self.draw_piece(self.vulture, "VULTURE")
                        self.draw_instructions()
            
            elif self.current_player == "VULTURE":
                if self.selected_piece == self.vulture:
                    # Vulture is already selected, try to move
                    valid_jumps = self.get_all_valid_jumps(self.vulture)
                    
                    if valid_jumps:
                        # FORCED JUMP - must jump if possible
                        if clicked_pos in valid_jumps:
                            crow_to_capture = valid_jumps[clicked_pos]
                            self.vulture = clicked_pos
                            self.crows.remove(crow_to_capture)
                            self.crows_captured += 1
                            self.selected_piece = None
                            if self.crows_captured >= 4:
                                self.game_over = True
                            self.current_player = "CROW"
                            self.redraw_all()
                        else:
                            # Show valid jumps
                            self.draw_board()
                            for crow_pos in self.crows:
                                self.draw_piece(crow_pos, "CROW")
                            for jump_dest in valid_jumps.keys():
                                self.highlight_position(jump_dest, "#90EE90")
                            self.highlight_position(self.vulture, "#FFD700")
                            self.draw_piece(self.vulture, "VULTURE")
                            self.draw_instructions()
                    else:
                        # NO JUMPS - simple move
                        if self.is_valid_move(self.vulture, clicked_pos):
                            self.vulture = clicked_pos
                            self.selected_piece = None
                            self.current_player = "CROW"
                            self.redraw_all()
                        elif clicked_pos == self.vulture:
                            # Deselect
                            self.selected_piece = None
                            self.redraw_all()
                        else:
                            # Show valid moves
                            self.draw_board()
                            for crow_pos in self.crows:
                                self.draw_piece(crow_pos, "CROW")
                            for adj in self.connections[self.vulture]:
                                if self.is_valid_move(self.vulture, adj):
                                    self.highlight_position(adj, "#90EE90")
                            self.highlight_position(self.vulture, "#FFD700")
                            self.draw_piece(self.vulture, "VULTURE")
                            self.draw_instructions()
                
                elif clicked_pos == self.vulture:
                    # Select vulture
                    self.selected_piece = self.vulture
                    self.draw_board()
                    for crow_pos in self.crows:
                        self.draw_piece(crow_pos, "CROW")
                    self.highlight_position(self.vulture, "#FFD700")
                    self.draw_piece(self.vulture, "VULTURE")
                    self.draw_instructions()
    
    def draw_buttons(self):
        """Draw Q (Quit) and R (Reset) buttons"""
        # Quit button
        self.drawer.penup()
        self.drawer.goto(-420, -340)
        self.drawer.pendown()
        self.drawer.fillcolor("#FFE4E1")
        self.drawer.begin_fill()
        self.drawer.pensize(2)
        self.drawer.color("#8B4513")
        for _ in range(2):
            self.drawer.forward(90)
            self.drawer.right(90)
            self.drawer.forward(40)
            self.drawer.right(90)
        self.drawer.end_fill()
        
        self.drawer.penup()
        self.drawer.goto(-375, -365)
        self.drawer.color("black")
        self.drawer.write("Q - Quit", font=("Arial", 12, "bold"))
        
        # Reset button
        self.drawer.penup()
        self.drawer.goto(320, -340)
        self.drawer.pendown()
        self.drawer.fillcolor("#E0FFE0")
        self.drawer.begin_fill()
        self.drawer.pensize(2)
        self.drawer.color("#8B4513")
        for _ in range(2):
            self.drawer.forward(90)
            self.drawer.right(90)
            self.drawer.forward(40)
            self.drawer.right(90)
        self.drawer.end_fill()
        
        self.drawer.penup()
        self.drawer.goto(365, -365)
        self.drawer.color("black")
        self.drawer.write("R - Reset", font=("Arial", 12, "bold"))
        
        self.screen.update()
    
    def quit_game(self):
        """Quit the game"""
        self.screen.bye()
    
    def reset_game(self):
        """Reset the game to initial state"""
        self.crows = []
        self.vulture = None
        self.current_player = "CROW"
        self.crows_placed = 0
        self.crows_captured = 0
        self.selected_piece = None
        self.game_over = False
        self.redraw_all()
        self.draw_buttons()


if __name__ == "__main__":
    game = KaooaGame()
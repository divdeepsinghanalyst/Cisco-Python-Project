from random import randrange

def display_board(board):
    """
    Prints the current state of the board.
    """
    print("+-------+-------+-------+")
    for row in board:
        print("|       |       |       |")
        print(f"|   {row[0]}   |   {row[1]}   |   {row[2]}   |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    """
    Prompts the user for their move, validates it, and updates the board.
    """
    valid = False
    while not valid:
        try:
            move = int(input("Enter your move (1-9): "))
            
            if move < 1 or move > 9:
                print("Invalid move: Please enter a number between 1 and 9.")
                continue
                
            # Calculate row and column from the move number (1-9)
            row = (move - 1) // 3
            col = (move - 1) % 3
            
            # Check if the chosen square is already taken by 'X' or 'O'
            if str(board[row][col]) not in ['X', 'O']:
                board[row][col] = 'O'
                valid = True
            else:
                print("Invalid move: That square is already occupied.")
                
        except ValueError:
            print("Invalid input: Please enter an integer.")

def make_list_of_free_fields(board):
    """
    Returns a list of tuples representing the (row, col) of all empty squares.
    """
    free_fields = []
    for r in range(3):
        for c in range(3):
            if str(board[r][c]) not in ['X', 'O']:
                free_fields.append((r, c))
    return free_fields

def victory_for(board, sign):
    """
    Checks if the specified sign ('X' or 'O') has won the game.
    """
    # Check rows and columns
    for i in range(3):
        if board[i][0] == sign and board[i][1] == sign and board[i][2] == sign:
            return True
        if board[0][i] == sign and board[1][i] == sign and board[2][i] == sign:
            return True
            
    # Check diagonals
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True
        
    return False

def draw_move(board):
    """
    Draws a random valid move for the computer and updates the board.
    """
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        # Pick a random index from the list of free fields
        idx = randrange(len(free_fields))
        row, col = free_fields[idx]
        board[row][col] = 'X'

# --- MAIN GAME LOOP ---

# 1. Initialize the board with numbers 1-9. 
# The computer goes first and automatically takes the middle square (5).
board = [
    [1, 2, 3], 
    [4, 'X', 6], 
    [7, 8, 9]
]

display_board(board)

while True:
    # User's turn
    enter_move(board)
    display_board(board)
    
    # Check if user won
    if victory_for(board, 'O'):
        print("Congratulations! You won!")
        break
        
    # Check for a tie
    if len(make_list_of_free_fields(board)) == 0:
        print("It's a tie!")
        break

    # Computer's turn
    print("Computer's turn:")
    draw_move(board)
    display_board(board)
    
    # Check if computer won
    if victory_for(board, 'X'):
        print("The computer won!")
        break
        
    # Check for a tie
    if len(make_list_of_free_fields(board)) == 0:
        print("It's a tie!")
        break

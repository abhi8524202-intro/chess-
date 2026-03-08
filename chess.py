import copy

# Define the chess board as an 8x8 list of lists
# Uppercase: White pieces, Lowercase: Black pieces
# R: Rook, N: Knight, B: Bishop, Q: Queen, K: King, P: Pawn
initial_board = [
    ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
    ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
    ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
    ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
]

# Function to print the board
def print_board(board):
    print("  a b c d e f g h")
    print(" +----------------")
    for i in range(8):
        row = str(8 - i) + "|"
        for j in range(8):
            row += board[i][j] + " "
        print(row)
    print(" +----------------")

# Function to convert chess notation to indices (e.g., 'e2' -> (6, 4))
def notation_to_indices(notation):
    col = ord(notation[0]) - ord('a')
    row = 8 - int(notation[1])
    return row, col

# Function to check if a move is valid (basic check: piece exists, destination is empty or enemy, and within board)
def is_valid_move(board, start_row, start_col, end_row, end_col, turn):
    piece = board[start_row][start_col]
    if piece == ' ' or (turn == 'white' and piece.islower()) or (turn == 'black' and piece.isupper()):
        return False
    if board[end_row][end_col] != ' ' and ((turn == 'white' and board[end_row][end_col].isupper()) or (turn == 'black' and board[end_row][end_col].islower())):
        return False
    # Add more rules here for specific pieces (e.g., pawn moves, etc.) - this is a placeholder
    return True

# Main game loop
def play_chess():
    board = copy.deepcopy(initial_board)
    turn = 'white'
    while True:
        print_board(board)
        print(f"{turn.capitalize()}'s turn. Enter move (e.g., e2 e4) or 'quit' to exit:")
        move = input().strip()
        if move == 'quit':
            break
        try:
            start, end = move.split()
            start_row, start_col = notation_to_indices(start)
            end_row, end_col = notation_to_indices(end)
            if is_valid_move(board, start_row, start_col, end_row, end_col, turn):
                board[end_row][end_col] = board[start_row][start_col]
                board[start_row][start_col] = ' '
                turn = 'black' if turn == 'white' else 'white'
            else:
                print("Invalid move. Try again.")
        except:
            print("Invalid input. Use format like 'e2 e4'.")

if __name__ == "__main__":
    play_chess()
def to_position(square):
    column = "abcdefgh".index(square[0])
    row = 8 - int(square[1])
    return row, column

def print_board():
    for number, row in enumerate(board):
        print(8 - number, " ".join(row))
    print("  a b c d e f g h")

board = [
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR"),
]

print_board()

start_row, start_col = to_position(input("Move from: "))
end_row, end_col = to_position(input("Move to: "))

board[end_row][end_col] = board[start_row][start_col]
board[start_row][start_col] = "."

print_board()
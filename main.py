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

def to_position(square):
    column = "abcdefgh" .index(square[0])
    row = 8 - int(square[1])
    return row, column

print(to_position("e2"))

board[4][4] = board[6][4]   # copy the piece to its new square
board[6][4] = "."           # empty the old square

for number, row in enumerate(board):
    print(8 - number, " ".join(row))

print("  a b c d e f g h")
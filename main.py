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

for number, row in enumerate(board):
    print(8 - number, " ".join(row))

print("  a b c d e f g h")
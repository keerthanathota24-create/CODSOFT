import random
board = [" " for i in range(9)]
def show_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()
def check_winner(player):
    win_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for positions in win_positions:
        if board[positions[0]] == player and \
           board[positions[1]] == player and \
           board[positions[2]] == player:
            return True

    return False
def is_draw():
    return " " not in board
def user_turn():
    while True:
        try:
            move = int(input("Enter position (1-9): ")) - 1

            if move >= 0 and move < 9:
                if board[move] == " ":
                    board[move] = "X"
                    break
                else:
                    print("Position already taken.")
            else:
                print("Choose number between 1 and 9.")

        except:
            print("Invalid input.")
def ai_turn():
    print("Computer is thinking...")

    empty_positions = []

    for i in range(9):
        if board[i] == " ":
            empty_positions.append(i)

    move = random.choice(empty_positions)
    board[move] = "O"
print("=== TIC TAC TOE ===")
print("You are X")
print("Computer is O")

show_board()

while True:
    user_turn()
    show_board()

    if check_winner("X"):
        print("Congratulations! You won 🎉")
        break

    if is_draw():
        print("It's a draw.")
        break
    ai_turn()
    show_board()

    if check_winner("O"):
        print("Computer wins 😅")
        break

    if is_draw():
        print("It's a draw.")
        break
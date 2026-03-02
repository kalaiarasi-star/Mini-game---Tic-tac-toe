board = [" " for _ in range(9)]

def print_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def check_winner(player):
    
    wins = [
        [0,1,2], [3,4,5], [6,7,8],  
        [0,3,6], [1,4,7], [2,5,8],  
        [0,4,8], [2,4,6]           
    ]
    for combo in wins:
        if all(board[i] == player for i in combo):
            return True
    return False

def is_full():
    return all(cell != " " for cell in board)


current_player = "X"
while True:
    print_board()
    move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
    
    if move < 0 or move > 8 or board[move] != " ":
        print("Invalid move, try again.")
        continue
    
    board[move] = current_player
    
    if check_winner(current_player):
        print_board()
        print(f"Player {current_player} wins!")
        break
    
    if is_full():
        print_board()
        print("It's a draw!")
        break
    
   
    current_player = "O" if current_player == "X" else "X"

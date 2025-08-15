"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    num_of_X = 0
    num_of_O = 0
    for i in range(3):
        for j in range(3):
            if board[i][j] == "X":
                num_of_X += 1
            elif board[i][j] == "O":
                num_of_O += 1
    if num_of_X > num_of_O:
        return "O"
    else:
        return "X"
    
def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    moves = set()

    for i in range(3):
        for j in range(3):
            if board[i][j] is None:
                moves.add((i,j))
    
    return moves


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    new_board = [[cell for cell in row] for row in board]

    if action not in actions(board):
        raise Exception("Your move is invalid")
    
    current_player = player(board) # lấy X hoặc O

    i, j = action # giờ đã có định nghĩa cho i và j, action đang là tuple hợp lệ
    
    new_board[i][j] = current_player
    return new_board
    

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for row in board:
        if row[0] == row[1] == row[2] != None:
            return row[0]
   
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] != None:
            return board[0][j]
        
    if board[0][0] == board[1][1] == board[2][2] != None:
        return board[0][0]

    if board[2][0] == board [1][1] == board[0][2] != None:
        return board[2][0]


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) != None:
        return True
    
    for row in board:
        if None in row:
            return False

    return True

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == "X":
        return 1
    elif winner(board) == "O":
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    
    current_player = player(board)
    if terminal(board):
        return None
    
    best_action = None
    
    if current_player == "X":
        best_score = -float("inf")

        for action in actions(board):
            new_board = result(board,action)
            score = min_value(new_board)
            if score > best_score:
                best_score = score
                best_action = action

    else:
        best_score = float("inf")
        for action in actions(board):
            new_board = result(board,action)
            score = max_value(new_board)
            if score < best_score:
                best_score = score
                best_action = action

    return best_action
            

def max_value(board):
    if terminal(board):
        return utility(board)
    
    v = -999
    for action in actions(board):
        v = max(v, min_value(result(board,action)))
    return v

def min_value(board):
    if terminal(board):
        return utility(board)
    
    v = 999
    for action in actions(board):
        v = min(v, max_value(result(board,action)))
    return v
    

        

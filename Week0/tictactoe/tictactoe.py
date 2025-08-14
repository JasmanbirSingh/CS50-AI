"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None
FIRST_ROW = 0
SECOND_ROW = 1
THIRD_ROW = 2
FIRST_COLUMN = 3
SECOND_COLUMN = 4
THIRD_COLUMN = 5
RIGHT_DIAGONAL = 6
LEFT_DIAGONAL = 7


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    count = 0

    for i in range(3):
        for z in range(3):
            if board[i][z] == X:
                count += 1
            elif board[i][z] == O:
                count -= 1
    
    if count % 2 == 0:
        return X
    else:
        return O


def actions(board):
    moves = set()

    for i in range(3):
        for z in range(3):
            if board[i][z] == EMPTY:
                moves.add((i, z))
    
    return moves
                

def result(board, action):
    initial_board = copy.deepcopy(board)

    if initial_board[action[0]][action[1]] != EMPTY:
        raise NameError("Illegal Move")
    elif 0 > action[0] or 8 < action[0] or 0 > action[1] or 8 < action[1]:
        raise NameError("Illegal Move")
    else:
        initial_board[action[0]][action[1]] = player(initial_board)
    
    return initial_board


def winner(board):
    threes = [[], [], [], [], [], [], [], []]

    for i in range(3):
        for z in range(3):

            if i == 0:
                threes[FIRST_ROW].append(board[i][z])
            elif i == 1:
                threes[SECOND_ROW].append(board[i][z])
            elif i == 2:
                threes[THIRD_ROW].append(board[i][z])
            
            if z == 0:
                threes[FIRST_COLUMN].append(board[i][z])
            elif z == 1:
                threes[SECOND_COLUMN].append(board[i][z])
            elif z == 2:
                threes[THIRD_COLUMN].append(board[i][z])
            
            if i == z:
                threes[LEFT_DIAGONAL].append(board[i][z])
            
            if i + z == 2:
                threes[RIGHT_DIAGONAL].append(board[i][z])
    
    for i in range(len(threes)):
        if threes[i][0] != None and threes[i][0] == threes[i][1] == threes[i][2]:
            return threes[i][0]
    
    return None



def terminal(board):
    if winner(board) != None:
        return True
    
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                return False
    
    return True


def utility(board):
    if winner(board) == X:
        return 1
    elif winner(board) == O:
        return -1
    else:
        return 0
    

def max_value(board):
    if terminal(board):
        return utility(board), None
    
    v = -math.inf
    optimalAct = None

    for i in actions(board):
        val = min_value(result(board, i))[0]

        if val > v:
            v = val
            optimalAct = i
            if v == 1:
                return v, optimalAct
    
    return v, optimalAct


def min_value(board):
    if terminal(board):
        return utility(board), None
    
    v = math.inf
    optimalAct = None

    for i in actions(board):
        val = max_value(result(board, i))[0]

        if val < v:
            v = val
            optimalAct = i
            if v == -1:
                return v, optimalAct
    
    return v, optimalAct


def minimax(board):
    if terminal(board):
        return None
    
    if player(board) == X:
        if len(actions(board)) == 9:
            return (0, 0)
        else:
            return max_value(board)[1]
    else:
        return min_value(board)[1]

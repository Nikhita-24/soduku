import random
import copy
def sudoku_board(board):
    for i in range(9):
        for j in range(9):
            board[i][j]=0
    return board
def print_board(board):
    for i in range(9):
        for j in range(9):
            print(board[i][j],end=" ")
        print("\n")
def check_num_row(board,num,row):
    for j in range(9):
        if board[row][j]==num:
            return True
    return False
def check_num_col(board,num,col):
    for i in range(9):
        if board[i][col]==num:
            return True
    return False
def check_num_box(board,num,row,col):
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3 
    for i in range(start_row,start_row+3):
        for j in range(start_col,start_col+3):
            if board[i][j]==num:
                return True
    return False
def is_valid(board,num,row,col):
    if not check_num_row(board,num,row) and not check_num_col(board,num,col) and not check_num_box(board,num,row,col):
        return True
    return False
def validate_board(board):
    for i in range(9):
        for j in range(9):
            num = board[i][j]
            if num != 0:
                board[i][j] = 0
                if not is_valid(board, num, i, j):
                    board[i][j] = num
                    return False
                board[i][j] = num
    return True
def empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j]==0:
                return (i,j)
    return None
def solve(board):
    pos=empty(board)
    if pos is None:
        return True
    row,col=pos
    nums = list(range(1, 10))
    random.shuffle(nums)
    for num in nums:
        if is_valid(board,num,row,col):
            board[row][col]=num
            if solve(board):
                return True
            board[row][col] = 0
    return False

def count_solutions(board):
    pos = empty(board)

    if pos is None:
        return 1

    row, col = pos
    count = 0

    nums = list(range(1, 10))

    for num in nums:
        if is_valid(board, num, row, col):
            board[row][col] = num

            count += count_solutions(board)

            board[row][col] = 0

            if count >= 2:
                return 2

    return count


def generate_puzzle(board, difficulty):
    difficulty_levels = {"easy": 30,"medium": 40,"hard": 50}
    removed = []
    while len(removed) < difficulty_levels[difficulty]:
        row = random.randint(0, 8)
        col = random.randint(0, 8)

        position = (row, col)

        if position not in removed:
            original=board[row][col]
            board[row][col] = 0
            if count_solutions(board)==1:
                removed.append(position)
            else:
                board[row][col] = original
    return board     

def valid_move(board, num, row, col):
    if num < 1 or num > 9:
        return False
    if board[row][col]!=0:
        return False
    else:
        if is_valid(board,num,row,col):
            board[row][col]=num
            return True
        else:
            return False
def is_completed(board):
    if empty(board) is None:
        return True
    return False
def check_solution(player_board, solution):
    for i in range(9):
        for j in range(9):
            if player_board[i][j]==solution[i][j]:
                continue
            else:
                return False
    return True

  
def create_game(difficulty):
    board = [[0 for j in range(9)] for i in range(9)] 
    if solve(board):
        solution=copy.deepcopy(board)
        puzzle=generate_puzzle(board, difficulty)
        player_board=copy.deepcopy(puzzle)
        return puzzle, solution, player_board

    else:
        return None
        
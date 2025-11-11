# GOAL To create connect 4 in python

import random

players = [1,2]
player_turn = []
rows = [1, 2, 3, 4, 5, 6]
columns = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7']
temp = []
game_running = True
location_input = []
# # SETUP CODE # #
#6x7 board array below
    #0= empty, X = player 1 chip, O = player 2 chip
c1 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}
c2 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}
c3 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}
c4 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}
c5 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}
c6 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}
c7 = {'r1':0, 'r2':0, 'r3':0, 'r4':0, 'r5':0, 'r6':0}

# # FUNCTIONS # #
# !check for win functions! #
def identify_win():
    '''Looks for winning positions in 4 possible lanes'''
    check_rows()
    check_columns()
    check_left_diagonal()
    check_right_diagonal()

def check_rows():
    global game_running
    global temp
    for row in rows:
        for column in columns:
            temp.append(globals()[column][f'r{row}'])
            if identify_four_in_row() == True:
                game_running = False
                return
        temp = []
        
def check_columns():
    global game_running
    global temp
    for column in columns:
        for row in rows:
            temp.append(globals()[column][f'r{row}'])
            if identify_four_in_row() == True:
                game_running = False
                return
    temp = []
        
def check_left_diagonal():
    global game_running
    global temp
    global c1, c2, c3, c4, c5, c6, c7
    
    #first combination
    collect__left_diagonal_values(1, 4, 3, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #second
    collect__left_diagonal_values(1, 5, 2, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #third
    collect__left_diagonal_values(1, 6, 1, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #fourth
    collect__left_diagonal_values(2, 7, 1, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #fifth
    collect__left_diagonal_values(3, 7, 1, 5)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #sixth
    collect__left_diagonal_values(4, 7, 1, 4)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

def collect__left_diagonal_values(min_col, max_col, min_row, max_row):
    '''automatically moves across diagnoals and inputs values into temp'''
    for col, row in zip(range(min_col, max_col + 1), range(min_row, max_row + 1)):
        temp.append(globals()[f'c{col}'][f'r{row}'])
        
def check_right_diagonal():
    global game_running
    global temp
    global c1, c2, c3, c4, c5, c6, c7
    
    #first combination
    collect__right_diagonal_values(4, 7, 3, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #second
    collect__right_diagonal_values(3, 7, 2, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #third
    collect__right_diagonal_values(2, 7, 1, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #fourth
    collect__right_diagonal_values(1, 6, 1, 6)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #fifth
    collect__right_diagonal_values(1, 5, 1, 5)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []

    #sixth
    collect__right_diagonal_values(1, 4, 1, 4)
    if identify_four_in_row() == True:
        game_running = False
        return
    temp = []
    
def collect__right_diagonal_values(min_col, max_col, min_row, max_row):
    '''automatically moves across diagnoals and inputs values into temp'''
    for col, row in zip(range(min_col, max_col + 1), range(max_row, min_row - 1, -1)):
        temp.append(globals()[f'c{col}'][f'r{row}'])
        
def identify_four_in_row():
    for i in range(len(temp) - 3):
        if temp[i] != 0 and temp[i] == temp[i+1] == temp[i+2] == temp[i+3]:
            return True #begin game over phase
    return False #continue

# GAMEPLAY FUNCTIONS #
def turn():
    '''Simulates a single players turn in the game'''
    global player_turn
    global location_input

    # repeats until valid input
    while True:  
        try:
            location_input = int(input(f"Player {player_turn}'s move; Input move (1-7): "))
            #correct
            if location_input in range(1, 8):
                break
            #repeat
            else:
                print('Please input a number between 1 and 7')
        #error
        except ValueError:
            print('Invalid input! Please enter a number.')
    #Function to place location of chip
    place(location_input)
    
    identify_win()
    if player_turn == 1:
        player_turn = 2
    else:
        player_turn = 1

def place(location_input):
    global c1, c2, c3, c4, c5, c6, c7
    global player_turn
    # c will be used to determine correct column location
    colnum = int(location_input)
    column = globals()[f'c{colnum}']#dynamically change column
    if column['r1'] == 0:
        column['r1'] = player_turn
        
    elif column['r2'] == 0:
        column['r2'] = player_turn
        
    elif column['r3'] == 0:
        column['r3'] = player_turn
        
    elif column['r4'] == 0:
        column['r4'] = player_turn
        
    elif column['r5'] == 0:
        column['r5'] = player_turn
        
    elif column['r6'] == 0:
        column['r6'] = player_turn

def load_board():
    # Define the mapping of values to symbols
    symbol_map = {0: ' ', 1: 'X', 2: 'O'}

    # Print the board row by row
    print('- - - - - - - - - - - - - - -')
    for row in ['r6', 'r5', 'r4', 'r3', 'r2', 'r1']:  # Iterate top to bottom (r6 at the top)
        row_values = []
        for col in ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7']:  # Iterate left to right
            cell_value = globals()[col][row]  # Dynamically access the cell value
            row_values.append(symbol_map[cell_value])  # Map 0 -> ' ', 1 -> 'R', 2 -> 'B'
        print(f"| {' | '.join(row_values)} |")  # Print the formatted row
        print('- - - - - - - - - - - - - - -')
    print('  1   2   3   4   5   6   7')


# # ACTUAL GAME CODE # #
player_turn = random.choice(players)
print('Player 1 is blue and Player 2 is red')
print('Player', player_turn, 'is going first!')
load_board()

while game_running:
    turn()
    load_board()

print('!!GAME OVER!! Player', player_turn, 'wins!')
    

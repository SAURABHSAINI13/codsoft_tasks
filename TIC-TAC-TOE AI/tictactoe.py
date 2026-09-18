# Tic Tac Toe game where the AI plays as "O" using the Minimax algorithm
# to guarantee it never loses. The human plays as "X".

import os

# Displays the current state of the 3x3 board stored in the list `b`.
# The board uses a single list of 9 cells indexed 0-8, arranged as:
#   0 | 1 | 2
#   3 | 4 | 5
#   6 | 7 | 8
def print_board(b):
    # Iterate over the starting index of each row: 0 (row1), 3 (row2), 6 (row3)
    for i in [0,3,6]:
        # Print a single row with each cell separated by vertical bars
        print(" "+b[i]+" | "+b[i+1]+" | "+b[i+2])
        # Print the horizontal divider between rows, but not after the last row
        if i<6: print("---+---+---")
    print()

# Checks the board for a winner. Returns "X" or "O" if someone has three in a row,
# returns "tie" if the board is full with no winner, or None if the game is ongoing.
def winner(b):
    # List of all 8 winning index combinations:
    # 3 horizontal rows, 3 vertical columns, and 2 diagonals
    for a,bc,c in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
        # If all three cells in a combo contain the same non-empty mark, that mark wins
        if b[a]==b[bc]==b[c]!=" ": return b[a]
    # No winner found; if no empty cells remain it's a tie
    if " " not in b: return "tie"
    # Otherwise the game is still in progress
    return None

# The Minimax algorithm: evaluates a board position and returns a score.
# AI ("O", the maximizer) wants the highest score; human ("X", the minimizer) wants the lowest.
# `d` is the current depth used to prefer faster wins and slower losses.
def minimax(b,d,is_max):
    # Check for a terminal state and return a score adjusted by depth
    w=winner(b)
    # AI win: a high positive score, reduced by depth so quicker wins score higher
    if w=="O": return 10-d
    # Human win: a negative score, made more negative the faster it happens
    if w=="X": return d-10
    # A tie is worth zero to both sides
    if w=="tie": return 0
    # Initial best score: maximizer starts very low (-infinity-ish),
    # minimizer starts very high (+infinity-ish)
    best=-999 if is_max else 999
    # Try every empty cell on the board
    for i in range(9):
        if b[i]==" ":
            # Place the current player's mark: AI on maximizing turns, human on minimizing turns
            b[i]="O" if is_max else "X"
            # Recursively evaluate the resulting board, swapping whose turn it is
            s=minimax(b,d+1,not is_max)
            # Undo the move (backtrack) so the board is unchanged for the next iteration
            b[i]=" "
            # Update the best score depending on whether we're maximizing or minimizing
            if is_max:
                if s>best: best=s
            else:
                if s<best: best=s
    return best

# Finds the best move for the AI ("O") by running minimax on each empty cell
# and choosing the one with the highest score.
def best_move(b):
    # bs = best score, bp = best position
    bs,bp=-999,None
    for i in range(9):
        if b[i]==" ":
            # Tentatively place "O" and see how well this move scores
            b[i]="O"
            s=minimax(b,0,False)
            # Undo the trial move
            b[i]=" "
            # Track which empty cell gives the AI the highest score
            if s>bs: bs,bp=s,i
    return bp

# Main game loop: keeps restarting new games until the player chooses to quit
while True:
    # Clear the terminal screen for a clean display at the start of each game
    os.system("cls")
    # Initialize the board as 9 empty spaces
    b=[" "]*9
    # Ask the player whether to go first (1) or let the AI go first (2)
    ht=input("go first? 1=you 2=ai: ")=="1"
    # Inner loop: plays through a single game until there's a winner or tie
    while True:
        os.system("cls")
        print("Tic Tac Toe - AI(O) vs You(X)\n")
        # Show the current board and check for a game-over state
        print_board(b)
        w=winner(b)
        if w:
            # Announce the result based on who won
            print("tie!" if w=="tie" else ("you win!" if w=="X" else "ai wins!"))
            break
        if ht:
            # Human's turn: read a move from 1-9 and convert to 0-indexed
            try:
                m=int(input("move (1-9): "))-1
                # Validate the move is in range and the cell is empty
                if m<0 or m>8 or b[m]!=" ": input("invalid\npress enter..."); continue
                b[m]="X"
            except: input("enter 1-9\npress enter..."); continue
        else:
            # AI's turn: compute the optimal move and place "O" there
            b[best_move(b)]="O"
        # Flip whose turn it is for the next iteration
        ht=not ht
    # Ask whether to play another game; exit the outer loop if not "y"
    if input("again? (y/n): ").lower()!="y": break

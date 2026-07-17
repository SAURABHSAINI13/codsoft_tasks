import os

def print_board(b):
    for i in [0,3,6]:
        print(" "+b[i]+" | "+b[i+1]+" | "+b[i+2])
        if i<6: print("---+---+---")
    print()

def winner(b):
    for a,bc,c in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
        if b[a]==b[bc]==b[c]!=" ": return b[a]
    if " " not in b: return "tie"
    return None

def minimax(b,d,is_max):
    w=winner(b)
    if w=="O": return 10-d
    if w=="X": return d-10
    if w=="tie": return 0
    best=-999 if is_max else 999
    for i in range(9):
        if b[i]==" ":
            b[i]="O" if is_max else "X"
            s=minimax(b,d+1,not is_max)
            b[i]=" "
            if is_max:
                if s>best: best=s
            else:
                if s<best: best=s
    return best

def best_move(b):
    bs,bp=-999,None
    for i in range(9):
        if b[i]==" ":
            b[i]="O"
            s=minimax(b,0,False)
            b[i]=" "
            if s>bs: bs,bp=s,i
    return bp

while True:
    os.system("cls")
    b=[" "]*9
    ht=input("go first? 1=you 2=ai: ")=="1"
    while True:
        os.system("cls")
        print("Tic Tac Toe - AI(O) vs You(X)\n")
        print_board(b)
        w=winner(b)
        if w:
            print("tie!" if w=="tie" else ("you win!" if w=="X" else "ai wins!"))
            break
        if ht:
            try:
                m=int(input("move (1-9): "))-1
                if m<0 or m>8 or b[m]!=" ": input("invalid\npress enter..."); continue
                b[m]="X"
            except: input("enter 1-9\npress enter..."); continue
        else:
            b[best_move(b)]="O"
        ht=not ht
    if input("again? (y/n): ").lower()!="y": break

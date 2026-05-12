import random
X='X'
O='O'

def board(xStates, oStates):
    pos=[]
    for i in range(9):
        if xStates[i]==1:
            pos.append(X)
        elif oStates[i]==1:
            pos.append(O)
        else:
            pos.append(' ')
    print(f' {pos[0]} | {pos[1]} | {pos[2]} ')
    print('---+---+---')
    print(f' {pos[3]} | {pos[4]} | {pos[5]} ')
    print('---+---+---')
    print(f' {pos[6]} | {pos[7]} | {pos[8]} ')

def checkwin(xStates, oStates, show=True):
    wins=((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))
    for win in wins:
        if xStates[win[0]] + xStates[win[1]] + xStates[win[2]]==3:
            if show:
                print ('X wins!')
            return 1
        elif oStates[win[0]] + oStates[win[1]] + oStates[win[2]]==3:
            if show:
                print ('O wins!')
            return -1
    return 0

def checkdraw(xStates, oStates, show=True):
    if sum(xStates)+sum(oStates)==9:
        if show:
            print ('Game Drawn!')
        return 1

def moves_available(xStates, oStates):
    moves=[]
    for i in range(9):
        if xStates[i]==0 and oStates[i]==0:
            moves.append(i)
    return moves

def minimax(xStates, oStates, isMax):
    winner= checkwin(xStates, oStates, False)
    if winner == -1: # O wins
        return 1
    elif winner == 1: # X wins
        return -1
    elif winner == 0:
        if checkdraw(xStates, oStates, False):
            return 0    
    if isMax:
        best_score=-100000
        for move in moves_available(xStates, oStates):
            oStates[move]=1
            score=minimax(xStates, oStates, False )
            oStates[move]=0
            best_score=max(best_score, score)
        return best_score
    else:
        best_score=100000
        for move in moves_available(xStates, oStates):
            xStates[move]=1
            score=minimax(xStates, oStates, True )
            xStates[move]=0
            best_score=min(best_score, score)
        return best_score

def ai_move(xStates, oStates):
    best_score=-100000
    best_move=-1
    for move in moves_available(xStates, oStates):
        oStates[move]=1
        score=minimax(xStates, oStates, False)
        oStates[move]=0
        if score>best_score:
            best_score=score
            best_move=move
    return best_move

def main():
    xStates=[0]*9
    oStates=[0]*9
    turn=1 #1 for x, -1 for O
    mode_ai=False
    choice=input(f'Enter h for human, a for AI:')
    if choice=='a':
        mode_ai=True
        level=int(input('Enter level 1 or 2:'))
        while level not in [1,2]:
            print('Invalid level')
            level=int(input('Enter level 1 or 2:'))
    while True:
        board(xStates, oStates)
        if turn==1:
            print (f"X's turn:")
            position= int(input (f'Place X in (0-8): '))
            if position not in range(9):
                print ('Invalid position')
                continue
            elif xStates[position]==1 or oStates[position]==1:
                print ('Position occupied')
                continue
            xStates[position]=1
        else:
            if not mode_ai:
                print (f"O's turn:")
                position= int(input (f'Place O in (0-8): '))
                if position not in range(9):
                    print ('Invalid position')
                    continue
                elif xStates[position]==1 or oStates[position]==1:
                    print ('Position occupied')
                    continue
                oStates[position]=1
            elif mode_ai:
                print(f"AI's turn:")
                if level == 1:
                    position=random.choice(moves_available(xStates, oStates))
                elif level == 2:
                    position=ai_move(xStates, oStates)
                print(f'AI placed in {position}')
                oStates[position]=1
        won=checkwin(xStates, oStates)
        if won!=0:
            board(xStates, oStates)
            break
        else:
            draw=checkdraw(xStates, oStates)
            if draw:
                board(xStates, oStates)
                break
        turn*=-1

if __name__=='__main__':
    main()


            


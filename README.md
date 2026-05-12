# TIC-TAC-TOE
#### **Video Link**: https://youtu.be/07tQ5il1qS0
#### **Prerequisites**: Python 3.x installed in system and random module
#### **Description**:
This project is a terminal based Tic Tac Toe game written in C. It spports two modes of playing: 
- Human vs Human
- Human vs AI
Human vs AI mode further supports two modes of playing:
- Level 1 (Easy)
- Level 2 (Hard)

The project has two files;
- project.py that is the actual game
- test_project.py that tests all the functions of the game

The program first prompts the user to choose the mode of playing. if the user chooses Human vs AI, the program will prompt the user to choose the difficulty level (1 or 2). If the user chooses Human vs Human, the program will start the game automatically, with X as first turn and O as second turn. 

The function board() is called in main loop prints the board in the terminal, updating it after every move. Players enter the position of the square (listed from 0-8 with 0 representing the top left square and 8 representing the bottom right square). The input is checked, ensuring the position is withing the bounds of list and not occupied already. Then the corresponding symbol is printed in the board for next turn. xStates and oStates are used to keep track of the moves for respective symbols, are are passed as arguments to board() and other functions for calculations.

The checkwin() function is called in the main loop to check if the game is won by any of the players post every move. It defines a list of winning combinations and checks if either player has succeded in achieving any of the combinations. If neither player has won, main loop calls the checkdraw() function to check if the game is draw. It checks whether the board is completely full of symbols or not. if it is, the game is a draw and that is printed.

Within the main loop, the board is printed and the first prompt for X is asked to user. Based on user inputs regarding modes and levels 3 cases are handled: if human vs human was selected, the loop prompts for O placement to user. If not, then AI cases are handled. AI is always O in this game. The level 1 difficulty of ai is quite simple. Of all available moves tracked by moves_available() function, it picks a random move and plays it. The level 2 difficulty of ai is implemented using minimax algorithm. In the main loop, ai_move() function is called to get the move. For all available moves, minimax() is called to calculate the best score and move with best score is played. The minimax() function recursively appplies each move of ai and best countermove a human could use and based on that, it delivers the score. A winning move gets 1 (best move of O), a draw gets 0 and losing move gets -1 (best move of X).
The moves are checked with the same checkwin() and checkdraw() functions that check if the game is won or drawn.



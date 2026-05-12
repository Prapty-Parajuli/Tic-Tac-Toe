import pytest
from project import board, checkwin, checkdraw, moves_available, minimax, ai_move
def test_checkdraw():
    xStates=[1,1,0,0,1,1,1,0,0]
    oStates=[0,0,1,1,0,0,0,1,1]
    assert checkdraw(xStates, oStates)==1
def test_moves_available():
    xStates=[1,0,0,0,0,0,0,0,1]
    oStates=[0,0,0,0,1,0,0,0,0]
    assert moves_available(xStates, oStates)==[1,2,3,5,6,7]
def test_checkwin():
    xStates=[1,0,0,0,1,0,0,0,1]
    oStates=[0,0,1,0,0,1,0,0,0]
    assert checkwin(xStates, oStates)==1
def test_ai_move():
    xStates = [1,1,0,0,0,0,0,0,0]
    oStates = [0,0,0,0,0,0,0,0,0]
    assert ai_move(xStates, oStates) == 2
def test_minimax():
    xStates = [1,1,0,0,0,0,0,0,0]
    oStates = [0,0,1,0,0,0,0,0,0]
    assert minimax(xStates, oStates, False) == -1
def test_board(capsys):
    xStates = [1,1,0,0,0,0,0,0,0]
    oStates = [0,0,1,0,0,0,0,0,0]
    board(xStates, oStates)
    captured = capsys.readouterr()
    expected = (
        " X | X | O \n"
        "---+---+---\n"
        "   |   |   \n"
        "---+---+---\n"
        "   |   |   \n"
    )
    assert captured.out == expected

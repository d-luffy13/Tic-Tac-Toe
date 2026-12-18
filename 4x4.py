from prettytable import PrettyTable
from prettytable import HRuleStyle
import subprocess


def safe_index(func):
    def wrapper(*arges, **kwarges):
        while True:
            try:
                result = func(*arges, **kwarges)
                return result
            except IndexError as I:
                print(I)

    return wrapper


def safe_input(func):
    def wrapper(*arges, **kwarges):
        while True:
            try:
                result = func(*arges, **kwarges)
                return result
            except NameError as n:
                print(n)

    return wrapper


class Tic_Tac_Toe:
    def __init__(self):
        self.board = [
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
            " ",
        ]
        self.win_list = [
            (0, 1, 2),
            (4, 5, 6),
            (8, 9, 10),
            (12, 13, 14),
            (1, 2, 3),
            (5, 6, 7),
            (9, 10, 11),
            (13, 14, 15),
            (3, 7, 11),
            (2, 6, 10),
            (1, 5, 9),
            (0, 4, 8),
            (4, 8, 12),
            (5, 9, 13),
            (6, 10, 14),
            (7, 11, 15),
            (0, 5, 10),
            (5, 10, 15),
            (3, 6, 9),
            (6, 9, 12),
        ]
        self.current_player = "X"
        self.vs_AI = False

    def show_board(self):
        table = PrettyTable()
        table.header = False
        table.padding_width = 4
        table.hrules = HRuleStyle.ALL
        row1 = []
        for i, cell in enumerate(self.board[:4]):
            if cell == " ":
                cell = i + 1
                row1.append(cell)
            else:
                row1.append(cell)
        for i, cell in enumerate(self.board[4:8]):
            if cell == " ":
                cell = 4 + i + 1
                row1.append(cell)
            else:
                row1.append(cell)
        for i, cell in enumerate(self.board[8:12]):
            if cell == " ":
                cell = 8 + i + 1
                row1.append(cell)
            else:
                row1.append(cell)
        for i, cell in enumerate(self.board[12:16]):
            if cell == " ":
                cell = 12 + i + 1
                row1.append(cell)
            else:
                row1.append(cell)
        table.add_row(row1[:4])
        table.add_row(row1[4:8])
        table.add_row(row1[8:12])
        table.add_row(row1[12:16])
        print(table)

    @safe_index
    def get_move(self):
        while True:
            index = input("Enter number of index (1-16): ")
            try:
                index = int(index)
                if index > 16:
                    raise IndexError("Please enter a number in 1-16!")
                elif index < 1:
                    raise IndexError("Please enter a number in 1-16!")
                index -= 1
                if self.board[index] == "X" or self.board[index] == "O":
                    raise IndexError("please enter anothder index that index is full!")
                break
            except ValueError:
                print("Enter a number please!")
        return index

    def play(self, index):
        self.board[index] = self.current_player

    def check_win(self):
        for index in self.win_list:
            if self.board[index[0]] == " ":
                continue
            if (
                self.board[index[0]]
                == self.board[index[1]]
                == self.board[index[2]]
            ):
                return self.board[index[0]]

    def check_draw(self):
        if " " not in self.board:
            return True
        return False

    def minmax(self, player, depth):
        if self.check_win() == "O":
            return 1
        if self.check_win() == "X":
            return -1
        if self.check_draw():
            return 0
        if depth == 0:
            return 0
        if player == "O":
            best = -float("inf")
        elif player == "X":
            best = float("inf")
        empty_spots = []
        for index, cell in enumerate(self.board):
            if cell == " ":
                empty_spots.append(index)
        for i in empty_spots:
            self.board[i] = player
            if player == "O":
                next_player = "X"
            else:
                next_player = "O"
            score = self.minmax(next_player, depth - 1)
            if player == "O":
                if score > best:
                    best = score
            else:
                if score < best:
                    best = score
            self.board[i] = " "
        return best

    def best_move(self):
        best_score = -float("inf")
        best_move1 = None
        empty_spots = []
        for index, cell in enumerate(self.board):
            if cell == " ":
                empty_spots.append(index)
        for i in empty_spots:
            self.board[i] = "O"
            score = self.minmax("X", 3)
            self.board[i] = " "
            if score > best_score:
                best_score = score
                best_move1 = i
        return best_move1

    @safe_input
    def Vs_AI(self):
        while True:
            play = input("do you want to play with 1.AI 2.Freind? ")
            try:
                play = int(play)
                if play > 2 or play < 1:
                    raise NameError("Please enter a number in 1-2")
                return play
            except ValueError:
                print("Please enter a number in 1-2")

    def play_game(self):
        play_AI = self.Vs_AI()
        if play_AI == 1:
            self.vs_AI = True
        while True:
            subprocess.run("cls", shell=True)
            self.show_board()
            if self.current_player == "O" and self.vs_AI == True:
                index = self.best_move()
            else:
                index = self.get_move()
            self.play(index)
            winner = self.check_win()
            if winner:
                print(winner, "Win!")
                self.show_board()
                break
            elif self.check_draw():
                print("draw")
                self.show_board()
                break
            if self.current_player == "X":
                self.current_player = "O"
            else:
                self.current_player = "X"


t = Tic_Tac_Toe()
t.play_game()
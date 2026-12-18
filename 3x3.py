from prettytable import PrettyTable as PT
from prettytable import HRuleStyle
import os


class TicTacToe:
    def __init__(self):
        self.board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
        self.current_player = "X"
        self.vs_AI = False
        self.win_list = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (2, 4, 6),
            (0, 4, 8),
        ]

    def show_board(self):
        table = PT()
        table.header = False
        table.padding_width = 4
        table.hrules = HRuleStyle.ALL
        table.add_row(self.board[:3])
        table.add_row(self.board[3:6])
        table.add_row(self.board[6:9])
        print(table)

    def get_move(self):
        while True:
            index = input("Enter index of table (1-9): ")
            try:
                index = int(index)
                if index > 9:
                    continue
                elif index < 1:
                    continue
                index -= 1
                if self.board[index] == "X" or self.board[index] == "O":
                    continue
                break
            except:
                print("please enter a number!(we have it)")
        return index

    def play(self, index):
        self.board[index] = self.current_player

    def check_win(self):
        for i in self.win_list:
            if self.board[i[0]] == " ":
                continue
            if self.board[i[0]] == self.board[i[1]] == self.board[i[2]]:
                return self.board[i[0]]

    def check_draw(self):
        if " " not in self.board:
            return True
        else:
            return False

    def minimax(self, player,depth):
        if self.check_win() == "O":
            return 1
        elif self.check_win() == "X":
            return -1
        elif self.check_draw():
            return 0
        elif depth==0:
            return 0
        if player == "O":
            best = -float("inf")
        if player == "X":
            best = float("inf")
        empty_spots = []
        for index, cell in enumerate(self.board):
            if cell == " ":
                empty_spots.append(index)   
        for spot in empty_spots:
            self.board[spot] = player
            if player == "O":
                next_player = "X"
            if player == "X":
                next_player = "O"
            score = self.minimax(next_player,depth-1)
            if player == "O":
                if score > best:
                    best = score
            elif player == "X":
                if score < best:
                    best = score
            self.board[spot] = " "
        return best

    def best_move(self):
        best_score = -float("inf")
        best_move1 = None
        empty_spots = []
        for index, cell in enumerate(self.board):
            if cell == " ":
                empty_spots.append(index)
        for spot in empty_spots:
            self.board[spot] = "O"
            score = self.minimax("X",9)
            self.board[spot] = " "
            if score > best_score:
                best_score = score
                best_move1 = spot
        return best_move1

    def play_game(self):
        choice = input("do you want to play with 1.AI or 2.frinde? ")
        if choice == "1":
            self.vs_AI = True
        while True:
            os.system("cls")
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
            if self.check_draw():
                print("draw!")
                self.show_board()
                break
            if self.current_player == "X":
                self.current_player = "O"
            else:
                self.current_player = "X"


play_game = TicTacToe()
play_game.play_game()

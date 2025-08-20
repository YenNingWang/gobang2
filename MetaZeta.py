# MetaZeta.py
# 五子棋 GUI 遊戲，支援玩家 vs AI、AI vs AI

import tkinter as tk
from tkinter import messagebox
import numpy as np
import random
from Board import Board
from AIplayer import MCTSPlayer

class GameGUI(tk.Tk):
    def __init__(self, board_size=15, n_in_row=5):
        """
        初始化GUI
        :param board_size: 棋盤大小
        :param n_in_row: 幾子連線獲勝
        """
        super().__init__()
        self.board_size = board_size
        self.n_in_row = n_in_row
        self.board = Board(board_size, board_size, n_in_row)
        self.title("五子棋遊戲")
        self.geometry("500x500")
        self.cell_size = 30
        self.canvas = tk.Canvas(self, width=self.board_size*self.cell_size, height=self.board_size*self.cell_size)
        self.canvas.pack()
        self.current_player = 1
        self.game_mode = None
        self.ai_player = None
        self.ai_move_in_progress = False
        self.game_running = True

        self.mode_button_frame = tk.Frame(self)
        self.mode_button_frame.pack()
        self.human_button = tk.Button(self.mode_button_frame, text="單人對弈 (玩家 vs AI)", command=self.set_human_mode)
        self.ai_button = tk.Button(self.mode_button_frame, text="雙人對弈 (AI vs AI)", command=self.set_ai_mode)
        self.human_button.pack(side=tk.LEFT)
        self.ai_button.pack(side=tk.LEFT)

        self.reset_button = tk.Button(self, text="結束對弈", command=self.reset_game)
        self.reset_button.pack()
        self.draw_board()

    def set_human_mode(self):
        self.game_mode = 1
        self.current_player = random.choice([1, -1])
        self.ai_player = MCTSPlayer(self.dummy_policy_value_fn)
        self.game_running = True
        self.display_start_message()
        self.play_game()

    def set_ai_mode(self):
        self.game_mode = 2
        self.current_player = 1
        self.ai_player = MCTSPlayer(self.dummy_policy_value_fn)
        self.game_running = True
        self.play_game()

    def display_start_message(self):
        if self.current_player == 1:
            messagebox.showinfo("遊戲開始", "由您開始 (藍色玩家)。")
        else:
            messagebox.showinfo("遊戲開始", "電腦先 (紅色玩家)。")
        if self.current_player == -1:
            self.ai_move_in_progress = True
            self.after(500, self.ai_move)

    def draw_board(self):
        self.canvas.delete("all")
        for i in range(self.board_size + 1):
            self.canvas.create_line(i * self.cell_size, 0, i * self.cell_size, self.board_size * self.cell_size)
        for i in range(self.board_size + 1):
            self.canvas.create_line(0, i * self.cell_size, self.board_size * self.cell_size, i * self.cell_size)
        for x in range(self.board_size):
            for y in range(self.board_size):
                if self.board.board[x][y] == 1:
                    self.canvas.create_oval(x * self.cell_size + 5, y * self.cell_size + 5,
                                            (x + 1) * self.cell_size - 5, (y + 1) * self.cell_size - 5,
                                            fill="blue")
                elif self.board.board[x][y] == -1:
                    self.canvas.create_oval(x * self.cell_size + 5, y * self.cell_size + 5,
                                            (x + 1) * self.cell_size - 5, (y + 1) * self.cell_size - 5,
                                            fill="red")

    def on_board_click(self, event):
        if not self.game_running:
            return
        if self.game_mode == 1 and not self.ai_move_in_progress:
            x = event.x // self.cell_size
            y = event.y // self.cell_size
            if self.board.board[x][y] == 0:
                self.board.place_piece(x, y, self.current_player)
                self.draw_board()
                if self.board.check_win(self.current_player):
                    messagebox.showinfo("勝利", f"玩家 {self.current_player} 勝利!")
                    self.reset_game()
                elif self.board.is_full():
                    messagebox.showinfo("平局", "平局！")
                    self.reset_game()
                else:
                    self.current_player = -self.current_player
                    if self.game_mode == 1 and self.current_player == -1:
                        self.ai_move_in_progress = True
                        self.after(500, self.ai_move)

    def ai_move(self):
        if not self.game_running:
            return
        available_moves = self.board.get_empty_positions()
        if available_moves:
            move = self.ai_player.get_move(self.board)
            x, y = move
            self.board.place_piece(x, y, self.current_player)
            self.draw_board()
            if self.board.check_win(self.current_player):
                messagebox.showinfo("勝利", f"AI ({self.current_player}) 勝利!")
                self.reset_game()
                return
            elif self.board.is_full():
                messagebox.showinfo("平局", "平局！")
                self.reset_game()
                return
            if self.game_mode == 2:
                self.current_player = -self.current_player
                self.after(1000, self.ai_move)
            else:
                self.current_player = 1
            self.ai_move_in_progress = False

    def play_game(self):
        self.game_running = True
        self.canvas.bind("<Button-1>", self.on_board_click)
        if self.game_mode == 2:
            self.ai_move_in_progress = True
            self.after(500, self.ai_move)

    def dummy_policy_value_fn(self, board):
        available_moves = board.get_empty_positions()
        if available_moves:
            policy = np.ones(len(available_moves)) / len(available_moves)
        else:
            policy = np.zeros(1)
        value = np.array([0])
        return policy, value

    def reset_game(self):
        self.game_running = False
        self.board = Board(self.board_size, self.board_size, self.n_in_row)
        self.current_player = 1
        self.ai_move_in_progress = False
        self.draw_board()

if __name__ == "__main__":
    gui = GameGUI()
    gui.mainloop()
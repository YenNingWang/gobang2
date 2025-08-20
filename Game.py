# Game.py
# 五子棋遊戲主邏輯，包含玩家對弈、自我對弈（RL訓練資料生成）

import numpy as np

class Game:
    def __init__(self, board):
        """
        初始化遊戲
        :param board: Board 實例
        """
        self.board = board
        self.current_player = 1  # 1: 玩家1, -1: 玩家2

    def play_game(self, player1, player2):
        """
        雙方對弈（AI或人都可），直到分出勝負或平局
        :param player1: 玩家1物件
        :param player2: 玩家2物件
        :return: 1(玩家1勝), -1(玩家2勝), 0(平局)
        """
        while not self.board.is_full():
            if self.current_player == 1:
                move = player1.get_move(self.board)
            else:
                move = player2.get_move(self.board)
            self.board.place_piece(move[0], move[1], self.current_player)
            if self.board.check_win(self.current_player):
                return self.current_player
            self.current_player *= -1
        return 0  # 平局

    def self_play(self, player, temp=1.0):
        states, pis, results = [], [], []
        board_size = self.board.width
        total_positions = board_size * board_size

        while not self.board.is_full():
            state = [row[:] for row in self.board.board]
            move, pi = player.get_move(self.board, return_pi=True)
            # pi 是 "合法位置分布"，要轉成全盤分布
            full_pi = np.zeros(total_positions)
            empty_positions = self.board.get_empty_positions()
            for idx, (x, y) in enumerate(empty_positions):
                pos = x * board_size + y
                full_pi[pos] = pi[idx]  # 將合法落子機率對應到正確位置
            self.board.place_piece(move[0], move[1], self.current_player)
            result = self.current_player if self.board.check_win(self.current_player) else 0
            states.append(state)
            pis.append(full_pi)  # full_pi shape = (225,)
            results.append(result)
            self.current_player *= -1
        return list(zip(states, pis, results))
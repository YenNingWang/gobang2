# test.py
# 測試腳本，驗證 AI 訓練效果

from PolicyNN import PolicyValueNet
from AIplayer import MCTSPlayer
from Game import Game
from Board import Board

BOARD_SIZE = 15
N_IN_ROW = 5

board = Board(BOARD_SIZE, BOARD_SIZE, N_IN_ROW)
game = Game(board)
policy_value_net = PolicyValueNet(board_size=BOARD_SIZE)
ai_player = MCTSPlayer(policy_value_net.policy_value_fn)

winner = game.play_game(ai_player, ai_player)
print(f"AI vs AI winner: {winner}")
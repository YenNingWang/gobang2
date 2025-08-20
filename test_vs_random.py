import random
from PolicyNN import PolicyValueNet
from AIplayer import MCTSPlayer
from Game import Game
from Board import Board

class RandomPlayer:
    def get_move(self, board):
        moves = board.get_empty_positions()
        return random.choice(moves)

BOARD_SIZE = 15
N_IN_ROW = 5
N_GAMES = 50

policy_value_net = PolicyValueNet(board_size=BOARD_SIZE)
ai_player = MCTSPlayer(policy_value_net.policy_value_fn)
wins = {1: 0, -1: 0, 0: 0}
for i in range(N_GAMES):
    board = Board(BOARD_SIZE, BOARD_SIZE, N_IN_ROW)
    game = Game(board)
    winner = game.play_game(ai_player, RandomPlayer())
    wins[winner] += 1
print(f"AI勝: {wins[1]}, 隨機勝: {wins[-1]}, 平局: {wins[0]}")
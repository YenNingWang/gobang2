# train.py
# RL 訓練腳本，負責自我對弈資料生成、網路訓練、模型儲存

from PolicyNN import PolicyValueNet
from AIplayer import MCTSPlayer
from Game import Game
from Board import Board
from utils import save_model

BOARD_SIZE = 15
N_IN_ROW = 5
N_MCTS_SIMS = 400
C_PUCT = 1.0

board = Board(BOARD_SIZE, BOARD_SIZE, N_IN_ROW)
game = Game(board)
policy_value_net = PolicyValueNet(board_size=BOARD_SIZE)
ai_player = MCTSPlayer(policy_value_net.policy_value_fn, c_puct=C_PUCT, n_playout=N_MCTS_SIMS)

for iteration in range(100):
    print(f"Starting iteration {iteration + 1}...")
    self_play_data = game.self_play(ai_player)
    policy_value_net.train_step(self_play_data, batch_size=128, epochs=1)
    save_model(policy_value_net, f"models/iteration_{iteration + 1}.h5")
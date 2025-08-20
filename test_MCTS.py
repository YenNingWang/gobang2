# test_MCTS.py
# 單步驟測試 MCTS 運作

from Game import Game
from Board import Board
from MCTS import MCTS, MCTSNode
from PolicyNN import PolicyValueNet

board = Board(15, 15, 5)
game = Game(board)
policy_value_net = PolicyValueNet(board_size=15)
mcts = MCTS(policy_value_net.policy_value_fn, c_puct=1.0, n_playout=400)
root = MCTSNode(None, board)
best_action, pi = mcts.search(root)
print(f"Best action: {best_action}, pi: {pi}")
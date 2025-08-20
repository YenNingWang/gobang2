# AIplayer.py
# 封裝 MCTS + PolicyNN 成 AI 玩家物件

from MCTS import MCTS, MCTSNode

class MCTSPlayer:
    def __init__(self, policy_value_fn, c_puct=1.0, n_playout=400):
        """
        初始化 MCTS 玩家
        :param policy_value_fn: 策略/價值函數
        """
        self.mcts = MCTS(policy_value_fn, c_puct, n_playout)

    def get_move(self, board, return_pi=False):
        """
        用 MCTS 搜尋選擇下一步
        :param board: Board 實例
        :param return_pi: 是否返回 pi 分布
        :return: (move, pi) 或 move
        """
        root = MCTSNode(None, board)
        move, pi = self.mcts.search(root)
        if return_pi:
            return move, pi
        else:
            return move
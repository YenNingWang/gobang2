# MCTS.py
# 蒙地卡羅樹搜尋演算法，結合策略/價值網路

import numpy as np

class MCTSNode:
    def __init__(self, parent, state, action=None):
        """
        MCTS樹節點
        :param parent: 父節點
        :param state: Board棋盤物件
        :param action: 該節點代表的落子
        """
        self.parent = parent
        self.state = state
        self.action = action
        self.visits = 0
        self.value = 0
        self.children = []
        self.is_expanded = False

    def expand(self, policy):
        """
        擴展子節點
        :param policy: 策略分布（每格機率）
        """
        empty_positions = self.state.get_empty_positions()
        self.children = []
        for idx, pos in enumerate(empty_positions):
            child = MCTSNode(self, self.state, action=pos)
            child.policy_score = policy[idx]  # 記錄策略分數
            self.children.append(child)
        self.is_expanded = True

    def is_fully_expanded(self):
        """判斷該節點是否已擴展所有可能子節點"""
        return self.is_expanded

class MCTS:
    def __init__(self, policy_value_fn, c_puct=1.0, n_playout=400):
        """
        初始化 MCTS
        :param policy_value_fn: 策略/價值函數
        :param c_puct: 探索常數
        :param n_playout: 模擬次數
        """
        self.policy_value_fn = policy_value_fn
        self.c_puct = c_puct
        self.n_playout = n_playout

    def search(self, root):
        """
        從根節點開始做多次模擬
        :param root: MCTSNode
        :return: 最佳 action, pi (MCTS行動分布)
        """
        for _ in range(self.n_playout):
            node = self.select(root)
            value = self.simulate(node)
            self.backpropagate(node, value)
        actions, visits = [], []
        for child in root.children:
            actions.append(child.action)
            visits.append(child.visits)
        sum_visits = sum(visits) + 1e-6
        pi = [v / sum_visits for v in visits]
        best_idx = np.argmax(visits)
        return actions[best_idx], pi

    def select(self, node):
        """
        選擇路徑（UCB），直到遇到未擴展節點
        """
        while node.is_fully_expanded() and node.children:
            best_score = -float('inf')
            best_child = None
            for child in node.children:
                # UCB: Q + U
                Q = child.value / (child.visits + 1e-6)
                U = self.c_puct * child.policy_score * np.sqrt(np.log(node.visits + 1) / (child.visits + 1e-6))
                score = Q + U
                if score > best_score:
                    best_score = score
                    best_child = child
            node = best_child
        if not node.is_fully_expanded():
            policy, value = self.policy_value_fn(node.state)
            node.expand(policy)
        return node

    def simulate(self, node):
        """
        用策略/價值網路估算局面價值
        """
        _, value = self.policy_value_fn(node.state)
        return value[0]

    def backpropagate(self, node, value):
        """
        反向傳播更新每個節點的 value/visit
        """
        while node is not None:
            node.visits += 1
            node.value += value
            node = node.parent
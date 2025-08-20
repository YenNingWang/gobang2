# PolicyNN.py
# 策略/價值網路（殘差神經網路）

import tensorflow as tf
import numpy as np

class PolicyValueNet:
    def __init__(self, board_size):
        """
        初始化策略/價值網路
        :param board_size: 棋盤大小 (一般 15)
        """
        self.board_size = board_size
        self.model = self.build_model()

    def build_model(self):
        """
        建立神經網路架構
        輸入: (board_size, board_size, 1) 棋盤（0,1,-1）
        輸出: policy (每格機率), value (局面價值)
        """
        input_layer = tf.keras.layers.Input(shape=(self.board_size, self.board_size, 1))
        x = tf.keras.layers.Conv2D(64, 3, activation='relu', padding='same')(input_layer)
        x = tf.keras.layers.Conv2D(64, 3, activation='relu', padding='same')(x)
        x = tf.keras.layers.Flatten()(x)
        policy_output = tf.keras.layers.Dense(self.board_size * self.board_size, activation='softmax', name='policy')(x)
        value_output = tf.keras.layers.Dense(1, activation='tanh', name='value')(x)
        model = tf.keras.models.Model(inputs=input_layer, outputs=[policy_output, value_output])
        model.compile(optimizer='adam', loss=['categorical_crossentropy', 'mean_squared_error'])
        return model

    def train_step(self, data, batch_size=128, epochs=1):
        states, pis, results = zip(*data)
        states = np.array(states)
        pis = np.array(pis)      # 現在每個 pi shape 一致 (batch, 225)
        results = np.array(results)
        states = states.reshape(-1, self.board_size, self.board_size, 1)
        self.model.fit(states, [pis, results], batch_size=batch_size, epochs=epochs)

    def policy_value_fn(self, board):
        """
        用於 MCTS: 回傳策略分布（每格機率）與局面價值
        :param board: Board實例
        :return: (policy, value)
        """
        board_state = np.array(board.board)
        board_state = np.expand_dims(board_state, axis=-1)
        policy, value = self.model.predict(board_state[None, ...])
        empty_positions = board.get_empty_positions()
        policy = policy[0]
        legal_policy = np.array([policy[x*self.board_size + y] for x, y in empty_positions])
        legal_policy = legal_policy / (np.sum(legal_policy) + 1e-6)
        return legal_policy, value[0]
# utils.py
# 模型儲存/載入等工具

import os
import tensorflow as tf

def save_model(model, filepath):
    """儲存 keras 模型權重到指定路徑"""
    model.model.save(filepath)
    print(f"模型已儲存到 {filepath}")

def load_model(filepath):
    """從指定路徑載入 keras 模型"""
    if os.path.exists(filepath):
        model = tf.keras.models.load_model(filepath)
        print(f"成功加載模型 {filepath}")
        return model
    else:
        print(f"模型路徑 {filepath} 不存在！")
        return None
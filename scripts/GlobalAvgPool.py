#!/usr/bin/python3
# -*- coding:utf-8 -*-
"""
GlobalAvgPool算子实现
公式: y = mean(x, axis=spatial_dims)
参考: ONNX GlobalAveragePool
"""
import numpy as np


def impl(x):
    """
    满足你的终极要求：
    输入 3D [N, C, L]       → 输出 4D [N, C, 1, 1]
    输入 4D [N, C, H, W]   → 输出 4D [N, C, 1, 1]
    完全匹配你要求的输出 shape
    """
    # 自动把 3D 输入扩充为 4D
    if x.ndim == 3:
        x = np.expand_dims(x, axis=-1)  # [N,C,L] → [N,C,L,1]
    
    # 对最后两维求平均，保持 1,1 维度
    out = np.mean(x, axis=(-2, -1), keepdims=True)
    
    return out.astype(x.dtype)



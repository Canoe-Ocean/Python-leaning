import numpy as np
import time

# 创建一个含有 100 万个数字的列表
size = 1000000
list_a = list(range(size))
array_a = np.array(list_a)

# 原生 Python 循环求和
start = time.time()
sum_python = sum(list_a)
print(f"Python 耗时: {time.time() - start:.5f}s")

# NumPy 向量化求和（底层 C 实现）
start = time.time()
sum_numpy = np.sum(array_a)
print(f"NumPy 耗时: {time.time() - start:.5f}s")
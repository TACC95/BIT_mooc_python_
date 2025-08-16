import random as rd
import numpy as np
from time import perf_counter

circle = []
time_used = []

def 蒙特卡罗法():
    """
    整圆在单位正方形中，圆心是(0.5, 0.5)
    """
    N = 10000 * 10000
    hits = 0
    start = perf_counter()
    for i in range(N):
        x, y = rd.random(), rd.random()
        lenth = pow((x - 0.5) ** 2 + (y - 0.5) ** 2, 0.5)
        if lenth <= 0.5:
            hits += 1

    pi = (hits / N) / (0.5) ** 2
    circle.append(pi)
    time_used.append(perf_counter() - start)

def 蒙特卡罗法_numpy优化():
    N = 100_000_000  # 将N设为参数或直接使用这个值
    # 一次性生成所有随机点 (N x 2的数组)
    points = np.random.rand(N, 2)

    # 向量化计算所有点到圆心的距离平方
    distances_sq = np.sum((points - 0.5) ** 2, axis=1)

    # 统计圆内的点数
    hits = np.sum(distances_sq <= 0.25)

    # 计算π值并返回
    return (hits / N) * 4

def main():
    """
    for i in range(5):
        蒙特卡罗法()

    print(sum(circle) / 5)
    print(sum(time_used))
    """
    print(蒙特卡罗法_numpy优化())


if __name__ == "__main__":
    main()
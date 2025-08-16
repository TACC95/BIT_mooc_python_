from random import random
from time import perf_counter

def 公式法():
    pi = 0
    N = 100
    for k in range(N):
        pi += 1 / pow(16, k) * (4 / (8 * k + 1) - 2 / (8 * k + 4) - 1 / (8 * k + 5) - 1 / (8 * k + 6))
    print(pi)

def 蒙特卡特罗法_随机数法():
    DARTS = 10000 * 10000   #在单位为1的正方形上撒了总共的点数
    hits = 0.0  #命中单位园的点数总数
    start = perf_counter()  #开始给程序计时
    for i in range(1, DARTS + 1):   #模拟撒点过程
        x, y = random(), random()   #随即生成撒点的坐标，数值均小于1，而图形正好也是一个边长为1的单位正方形
        dist = pow(x ** 2 + y ** 2, 0.5)    #从(0,0)，即正方形的左下角到撒的点，计算长度，如果小于等于1，说明点在圆内，hits加1
        if dist <= 1.0:
            hits += 1
    #设正方形内的圆（四分之一的圆）的面积为S，半径为1，因此4S = π.
    pi = 4 * (hits / DARTS) #为了凸显出点在圆中的概率，需要除去总的正方形内的点数，不除的话最终的值是314167596.0
    print(f"圆周率：{pi}")
    print(f"运行时间：{perf_counter() - start: .5f}")

def main():
    蒙特卡特罗法_随机数法()

if __name__ == '__main__':
    main()

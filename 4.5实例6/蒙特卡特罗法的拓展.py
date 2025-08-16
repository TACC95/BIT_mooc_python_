import random as rd

"""
利用卡特蒙特罗法计算其他函数的面积，以单位正方形为例
"""
def 计算x的平方的面积():
    DARTS = 1000 * 1000
    hits = 0.0
    for i in range(DARTS):
        x, y = rd.random(), rd.random()
        if y <= x ** 2:  #如果y在x^2中，hits加1
            hits += 1

    area = hits / DARTS
    print(f"x^2的面积为{area}")

def 计算x的平方的面积_x从0到2():
    DARTS = 1000 * 1000
    hits = 0.0
    for i in range(DARTS):
        x, y = rd.uniform(0, 2), rd.uniform(0, 4)
        if y <= x ** 2:
            hits += 1

    area = hits / DARTS * 8 #整个图形是一个2*4的矩形，x^2，x从0到2包含在其中，因此最终结果要乘上矩阵面积系数，否则结果是错的
    print(f"x^2的面积为{area}")

def main():
    计算x的平方的面积_x从0到2()

if __name__ == "__main__":
    main()


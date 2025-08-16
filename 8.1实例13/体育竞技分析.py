import random as rd

# 打印程序介绍信息
def printInfo():
    print("这个程序模拟两个选手A和B的某种竞技比赛")
    print("程序需要A和B的能力值（介于0到1）")

# 获取用户输入：选手A和B的能力值，以及模拟比赛场次
def getInputs():
    a, b, N = map(str, input().split())
    return float(a), float(b), int(N)

# 模拟N场比赛，返回A和B的胜利次数
def simNGames(probA: int, probB: int, N: int):
    winsA, winsB = 0, 0
    for i in range(N):
        scoreA, scoreB = simOneGame(probA, probB)
        if scoreA > scoreB:
            winsA += 1
        elif scoreA < scoreB:
            winsB += 1
    return winsA, winsB

# 模拟单场比赛，返回A和B的得分
def simOneGame(probA: int, probB: int):
    scoreA, scoreB = 0, 0
    serving = rd.choice(["A", "B"])  # 随机选择发球方
    while not GameOver(scoreA, scoreB):
        if serving == "A":
            if rd.random() < probA:  # A发球并得分
                scoreA += 1
            elif rd.random() > probA:  # A发球但B得分
                scoreB += 1
        else:
            if rd.random() < probB:  # B发球并得分
                scoreB += 1
            elif rd.random() > probB:  # B发球但A得分
                scoreA += 1
    return scoreA, scoreB

# 判断比赛是否结束（先得15分者胜）
def GameOver(a: int, b: int):
    return a == 15 or b == 15

# 打印比赛结果统计信息
def printSummary(winsA: int, winsB: int, N: int):
    print(f"在{N}场比赛中，")
    print(f"选手A获胜{winsA}场，胜率为{winsA / N: .2f}")
    print(f"选手B获胜{winsB}场，胜率为{winsB / N: .2f}")

# 主函数，程序入口
def main():
    printInfo()
    probA, probB, N = getInputs()
    winsA, winsB = simNGames(probA, probB, N)
    printSummary(winsA, winsB, N)

if __name__ == '__main__':
    main()
"""
这个程序没有接入pypi判断输入的包名是否匹配，等后面学了爬虫再回来补
"""

import os.path  # 导入路径处理模块

# 打开文件用于写入需要安装的库列表
with open("待安装库.txt", "w") as f:
    print("输入需要安装的库，将内容保存为配置文件，输入exit退出")
    a = 0  # 计数器，记录用户输入的库数量

    # 主循环：收集用户输入的库名
    while True:
        a += 1  # 增加计数器
        content = input(f"安装第{a}个库：")  # 获取用户输入

        # 检查退出条件
        if content == "exit":
            a -= 1  # 调整计数器（因为exit不算一个库）
            break

        # 确认循环：让用户确认是否安装当前输入的库
        while True:
            ask = input(f"你确定安装{content}吗(y/n)")  # 获取确认

            # 处理用户确认
            if ask == "y":
                f.write(f"{content}\n")  # 写入文件
                break
            elif ask == "n":
                a -= 1  # 调整计数器（取消当前库）
                break
            else:
                print("输入内容有误")  # 无效输入提示
                continue

    # 获取并显示配置文件的绝对路径
    file_path = os.path.abspath("待安装库.txt")
    print(f"你输入了{a}个库，\n配置文件已经保存至{file_path}")

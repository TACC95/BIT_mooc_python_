import os  # 导入操作系统模块

# 尝试打开包含待安装库列表的文件
try:
    f = open("待安装库.txt", "r")  # 以只读模式打开文件
except FileNotFoundError:
    print("该文件可能不存在，重新检查目录")  # 文件不存在时的错误处理
    exit(0)  # 退出程序
except Exception as e:
    print(f"未知的问题发生在{e}")  # 其他未知错误的处理

# 读取文件内容并处理
libs = f.read()  # 读取文件全部内容
f.close()  # 关闭文件
libs = libs.split("\n")  # 按换行符分割成列表
if libs and libs[-1] == '':  # 处理最后一行可能为空的情况
    del libs[-1]  # 删除空行
libs = set(libs)  # 转换为集合去重

# 尝试安装每个库
try:
    for lib in libs:  # 遍历库集合
        os.system(f"pip install {lib}")  # 使用系统命令安装库
except:
    pass  # 静默处理所有异常（当前实现方式）
"""
except不起作用，终端会直接输出错误，与os没有任何关系
except Exception as e:
    print(f"安装{lib}时出现问题{e}")
"""




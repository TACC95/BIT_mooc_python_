import turtle as t
def autoTraceDraw():
    t.title('自动轨迹绘制')
    t.setup(1000, 1000)
    t.pencolor("red")
    t.pensize(5)

    #轨迹绘制
    getdata = []
    """
    f = open("data.txt", 'r')
    for line in f:
        line = line.replace("\n", "")
        getdata.append(list(map(int, line.split(','))))
    f.close()
    """

    #用with管理文件，不需要手动close()
    with open('data.txt', 'r') as f: #f是_io.TextIOWrapper的对象，要读取内容需要用过f对象中的方法
        for line in f:
            line = line.replace("\n", "")
            getdata.append(list(map(int, line.split(','))))

    #根据getdata中的数值指令进行绘制
    for i in range(len(getdata)):
        t.pencolor(getdata[i][3], getdata[i][4], getdata[i][5])
        t.fd(getdata[i][0])
        if getdata[i][1]:
            t.right(getdata[i][2])
        else:
            t.left(getdata[i][2])

    t.hideturtle()
    t.done()

def main():
    autoTraceDraw()

if __name__ == '__main__':
    main()
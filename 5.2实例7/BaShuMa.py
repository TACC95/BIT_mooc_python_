import turtle as t
from datetime import datetime
def drawGap():
    t.penup()
    t.fd(5)

def drawLine(draw):
    drawGap()
    t.pendown() if draw else t.penup()
    t.fd(40)
    drawGap()
    t.right(90)

def drawDigit(digit):
    drawLine(True) if digit in [2, 3, 4, 5, 6, 8, 9] else drawLine(False)
    drawLine(True) if digit in [0, 1, 3, 4, 5, 6, 7, 8, 9] else drawLine(False)
    drawLine(True) if digit in [0, 2, 3, 5, 6, 8, 9] else drawLine(False)
    drawLine(True) if digit in [0, 2, 6, 8] else drawLine(False)
    t.left(90)
    drawLine(True) if digit in [0, 4, 5, 6, 8, 9] else drawLine(False)
    drawLine(True) if digit in [0, 2, 3, 5, 6, 7, 8, 9] else drawLine(False)
    drawLine(True) if digit in [0, 1, 2, 3, 4, 7, 8, 9] else drawLine(False)

    t.left(180)
    t.penup()
    t.fd(20)

def drawDate(date: str):
    t.pencolor("red")
    for i in date:
        if i == 'a':
            t.write("年", font=('Arial', 18, 'normal'))
            t.fd(40)

        elif i == 'b':
            t.write("月", font=('Arial', 18, 'normal'))
            t.fd(40)

        elif i == 'c':
            t.write("日", font=('Arial', 18, 'normal'))
            t.fd(50)

        else:
            drawDigit(eval(i))

def drawWeek(week: int):
    t.write("星期", font=('Arial', 30, 'normal'))
    t.fd(90)
    drawDigit(week)

def main():
    t.setup(1400, 350, 10, 100)
    t.penup()
    t.goto(-500, 1)
    t.pensize(5)
    t.bgcolor("black")
    date = datetime.now().strftime("%Ya%mb%dc")
    week = datetime.now().isoweekday()
    drawDate(date)
    drawWeek(week)
    t.done()

if __name__=='__main__':
    main()
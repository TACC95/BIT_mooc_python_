import turtle as t
def koch_triangle(size, n):
    if n == 0:
        t.fd(size)

    else:
        for angle in [0, 90, 270, 270, 90]:
            t.left(angle)
            koch_triangle(size/3, n-1)

def closed_graphic():
    koch_triangle(300, 3)
    t.right(90)
    koch_triangle(300, 3)
    t.right(90)
    koch_triangle(300, 3)
    t.right(90)
    koch_triangle(300, 3)

def main():
    t.setup(1200, 1200)
    t.penup()
    t.goto(-200, 100)
    t.pendown()
    #koch_triangle(600, 2)
    closed_graphic()

    t.hideturtle()
    t.done()

if __name__ == '__main__':
    main()
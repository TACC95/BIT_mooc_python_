import turtle as t
import time
def koch(size, n):
    if n == 0:
        t.fd(size)

    else:
        for angle in [0, 60, -120, 60]:
            t.left(angle)
            koch(size/3, n-1)

def accident():
    """
    没有形成预期的雪花，但看起来也不错
    """
    koch(400, 3)
    t.left(120)
    koch(400, 3)
    t.left(120)
    koch(400, 3)

def snowflake():
    koch(400, 3)
    t.right(120)
    t.write("120")
    koch(400, 3)
    t.right(120)
    t.write("120")
    koch(400, 3)

def main():
    t.setup(1200, 1200)
    t.penup()
    t.goto(-500, 1)
    t.pendown()
    snowflake()
    t.hideturtle()
    t.done()


if __name__ == '__main__':
    main()
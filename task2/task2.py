import turtle
import math


def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
        return
    size /= 3
    koch_curve(t, order - 1, size)
    t.left(60)
    koch_curve(t, order - 1, size)
    t.right(120)
    koch_curve(t, order - 1, size)
    t.left(60)
    koch_curve(t, order - 1, size)


def draw_snowflake(order, size=300):
    screen = turtle.Screen()
    screen.title(f"Сніжинка Коха — рівень {order}")
    screen.bgcolor("white")
    screen.setup(width=700, height=700)

    t = turtle.Turtle()
    t.speed(0)
    t.pencolor("blue")
    t.hideturtle()

    start_x = -size / 2
    start_y = size * math.sqrt(3) / 6
    t.penup()
    t.goto(start_x, start_y)
    t.pendown()

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    screen.mainloop()


def get_order():
    while True:
        try:
            order = int(input("Введіть рівень рекурсії (0–7): "))
            if 0 <= order <= 7:
                return order
            print("Введіть число від 0 до 7.")
        except ValueError:
            print("Введіть ціле число.")


if __name__ == "__main__":
    level = get_order()
    draw_snowflake(level)

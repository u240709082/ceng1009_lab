import turtle


# etkinlik1
def fizz_buzz(n):
    for s in range(1, n + 1):
        if s % 3 == 0 and s % 5 == 0:
            print("FizzBuzz")
        elif s % 3 == 0:
            print("Fizz")
        elif s % 5 == 0:
            print("Buzz")
        else:
            print(s)


# etkinlik2
def digit_sum(n):
    top = 0
    while n > 0:
        top += n % 10
        n //= 10
    return top


# etkinlik3
def alternate_case(s):
    yeni = ""
    for idx in range(len(s)):
        if idx % 2 == 0:
            yeni += s[idx].upper()
        else:
            yeni += s[idx].lower()
    return yeni


# etkinlik4
def draw_polygon(t, sides, length):
    aci = 360 / sides
    for k in range(sides):
        t.forward(length)
        t.left(aci)


# etkinlik5
def filled_square(t, size, color):
    t.fillcolor(color)
    t.begin_fill()
    for k in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()


# etkinlik6
def draw_square(t, size):
    for k in range(4):
        t.forward(size)
        t.left(90)


# etkinlik7
def draw_checker_square(t, size, filled):
    if filled:
        t.fillcolor("black")
        t.begin_fill()
    for k in range(4):
        t.forward(size)
        t.left(90)
    if filled:
        t.end_fill()


fizz_buzz(16)
print(digit_sum(1234))
print(digit_sum(0))
print(alternate_case("hello world"))

ekran = turtle.Screen()
ekran.bgcolor("lightgreen")

kalem = turtle.Turtle()
kalem.pensize(3)
kalem.speed(0)

sekiller = [
    (3, "red", (-150, -30)),
    (4, "yellow", (-30, -30)),
    (5, "blue", (90, -30)),
]
for kenar, renk, yer in sekiller:
    kalem.penup()
    kalem.goto(yer)
    kalem.setheading(0)
    kalem.pendown()
    kalem.pencolor(renk)
    draw_polygon(kalem, kenar, 60)

renkler = ["red", "blue", "red", "blue", "red"]
for j in range(5):
    kalem.penup()
    kalem.goto(-165 + j * 70, -25)
    kalem.setheading(0)
    kalem.pendown()
    kalem.pencolor("black")
    filled_square(kalem, 50, renkler[j])

kalem.pensize(2)
for j in range(12):
    kalem.penup()
    kalem.goto(0, 0)
    kalem.setheading(j * 30)
    kalem.pendown()
    draw_square(kalem, 80)

for satir in range(6):
    for sutun in range(6):
        kalem.penup()
        kalem.goto(-120 + sutun * 40, -120 + satir * 40)
        kalem.setheading(0)
        kalem.pendown()
        dolu_mu = (satir + sutun) % 2 == 0
        draw_checker_square(kalem, 40, dolu_mu)

ekran.mainloop()
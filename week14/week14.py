# 1
f = open("studentdata.txt", "r")
for line in f:
    parts = line.split()
    name = parts[0]
    grades = [int(x) for x in parts[1:]]
    avg = sum(grades) / len(grades)
    print(name, avg)
f.close()


# 2
f = open("studentdata.txt", "r")
for line in f:
    parts = line.split()
    name = parts[0]
    grades = [int(x) for x in parts[1:]]
    print(name, min(grades), max(grades))
f.close()


# 3
import turtle

t = turtle.Turtle()
f = open("mystery.txt", "r")

for line in f:
    parts = line.split()
    if parts[0] == "UP":
        t.up()
    elif parts[0] == "DOWN":
        t.down()
    else:
        t.goto(int(parts[0]), int(parts[1]))

f.close()
turtle.done()


# 4
f = open("numbers.txt", "w")
for i in range(5):
    num = input("Enter a number: ")
    f.write(num + "\n")
f.close()

f = open("numbers.txt", "r")
total = 0
for line in f:
    total += int(line.strip())
f.close()
print(total)


# 5
f = open("text.txt", "r")
content = f.read()
f.close()
count = content.split().count("Python")
print(count)


# 6
f = open("students.txt", "r")
names = []
for line in f:
    names.append(line.strip())
f.close()

names.sort()

f = open("sorted_students.txt", "w")
for name in names:
    f.write(name + "\n")
f.close()


# 7
def remove_blank_lines(source, destination):
    f1 = open(source, "r")
    f2 = open(destination, "w")
    for line in f1:
        if line.strip() != "":
            f2.write(line)
    f1.close()
    f2.close()


# 8
def filter_even(filename):
    f = open(filename, "r")
    for line in f:
        for num in line.split():
            if int(num) % 2 == 0:
                print(num)
    f.close()
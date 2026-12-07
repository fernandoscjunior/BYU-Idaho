import math

square = float(input("What is the size of a side of the square?: "))
l_rectangle = float(input("What is the length of the rectangle?: "))
w_rectangle = float(input("What is the width of the rectangle?: "))
circle = float(input("What is the radious of the circle?: "))

print(f"The area of the square is {square * square}.")
print(f"The area of the rectangle is {l_rectangle * w_rectangle}")
pi = math.pi
a_circle = pi * circle * circle
print(f"The are of the circle is {a_circle:.2f}.")
# create a calculator
# import math module
import math

# different areas

# rectangle area
def rectangle_area(length, width):
    return length * width

# square area
def square(side):
    return side ** 2

# triangle area
def triangle(base, height):
    return (1/2) * base * height

# circle area
def circle(radius):
    return math.pi * (radius ** 2)

print("==================\nAREA CALCULATOR 📐\n==================")


# ask the question and provide case by case answers
shape = input("1) Triangle\n2) Rectangle\n3) Square\n4) Circle\n5) Quit\nWhat area shape would you like to calculate? ")

# triangle area
if shape == "1":
    base = float(input("Base: "))
    height = float(input("Height: "))
    print(f'The area of the triabngle is, {triangle(base, height)}')

# rectangle area
elif shape == "2":
    length = float(input("Length: "))
    width = float(input("Width: "))
    print(f'The area of the rectangle is, {rectangle_area(length, width)}')

# square area
elif shape == "3":
    side = float(input("Side: "))
    print(f'The area of the square is, {square(side)}') 

# circle area
elif shape == "4":
    radius = float(input("Radius: "))
    print(f'The area of the circle is, {circle(radius)}')   

# quit
elif shape == "5":
    print("You have chosen to quit the program.")   

# anything else should return an invalid response
else:
    print("Invalid option selected.")

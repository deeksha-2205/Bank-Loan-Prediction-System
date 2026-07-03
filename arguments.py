#Positional Arguments

def rectangle_area(length, width):
    print("Area of rectangle =", length * width)

rectangle_area(10, 5)


#Keyword Arguments


def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Deeksha")


#Default Arguments


def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Fisher")


#*args


def total_marks(*marks):
    print("Total Marks =", sum(marks))

total_marks(80, 75, 90, 85)


#**kwargs


def person(**info):
    print(info)

person(name="Dev", age=20, department="IoT")
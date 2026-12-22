def say_hello():
    print("Hello, Francis!")
    print("Welcome to Python.")

say_hello()
say_hello()

def greet(name):
    print(f"Hello, {name}!")
greet("Francis")
greet("John")
greet("Mary")

'''Remember the difference
def greet(name):
name = Parameter

greet("Francis")
"Francis" = Argument'''

def calculate_total(price, quantity):
    total = price * quantity
    print(total)

calculate_total(100, 3)

def calculate_area(width,height):
    area = width * height
    print(area)
calculate_area(10, 5)
calculate_area(7, 3)

def multiply(a, b):
    result = a * b
    return result # return

answer = multiply(5, 4)

print(answer + 10)

def calculate():
    price = 100 #local
    print(price)

calculate()

name = "Francis"#global

def introduce():
    print(name)

introduce()

'''However, as a beginner, prefer passing values 
hrough parameters rather than depending
heavily on global variables.'''
def introduce(name):
    print(f"My name is {name}.")
introduce("Francis")
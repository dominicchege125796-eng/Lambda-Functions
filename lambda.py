#addition
add = lambda a, b: a + b
x = int(input("Enter x \n"))
y = int(input("enter y \n"))
print("Sum = ",add(x, y))

#Subtract
subtract = lambda a, b: a - b
x = int(input("Enter the value of x \n"))
y = int(input("Enter the value of y \n"))
if (x >= y):
    print("Subtraction = " , subtract(x,y))
else:
    print("The value of x must be greater or equal to y")


#multiply
multiply = lambda a, b: a * b
x = int(input("Enter x \n"))
y = int(input("enter y \n"))
print("Multiplication = ",multiply(x, y))

#Division
devide = lambda a, b: a / b
x = int(input("Enter the value of x \n"))
y = int(input("Enter the value of y \n"))
if (x >= y):
    print("Division = " , devide(x,y))
else:
    print("The value of x must be greater or equal to y")

#square
square = lambda x: x ** 2
numb = int(input("Enter the number to square \n"))
print("The square of " , numb, " is " ,square(numb))

#Cube
cube = lambda x: x ** 3
number = int(input("Enter the number to Cube \n"))
print("The Cube of " , numb, " is " ,cube(number))

#filter()
numbers = [10, 15, 20, 25, 30]

above_20 = list(filter(lambda x: x > 20, numbers))

print(above_20)
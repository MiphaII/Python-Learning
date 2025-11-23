# exercise 1.1
name = "Noah"
age = 22
country = "France"

print(
    "Hello, my name is {}, I am {} years old and I live in {}.".format(
        name, age, country
    )
)

# exercise 1.2
print(type(5))
print(type(5.0))
print(type("5"))
print(type(True))
print(type([1, 2, 3]))
print(type((1, 2, 3)))

# exercise 1.3
x = 3
print(x, type(x))
x = "trois"
print(x, type(x))

# exercise 1.4
print(int("123"))
print(str(123))
print(float("123.45"))

# exercise 1.5
a = 5
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)

# exercise 1.6
radius = 5
area = 3.14 * radius**2
print(area)

# exercise 2.1

x, y, z = 7, 4, 1
x = x + 5
y = y - 10
z = z * 2
print(x, y, z)

# exercise 2.2
first_name = "Noah"
last_name = "Ozenne"

full_name = f"{first_name} {last_name}"

print("My name is", full_name)

# exercise 2.3
firstname = input("What is your name ?")
print(type(firstname))
lastname = input("What is your last name ?")

fullname = firstname + " " + lastname

print("My name is", fullname)

# exercise 2.4
number1 = input("Enter a first number:")
number2 = input("Enter a second number:")

sum = int(number1) + int(number2)
diff = int(number1) - int(number2)
product = int(number1) * int(number2)
div = int(number1) / int(number2)

print(sum, diff, product, div)

# exercise 2.5
value = 4
value = value * 5
value = f"{value} is a big number"
print(value)

# exercise 3.1
age_ = input("What is your age ?")
future = input("How many years into the future do you want to look ?")

age_future = int(age_) + int(future)

print(f"In {future} years, you will be {age_future}")

# exercise 3.2


# ask user for two numbers
number_1 = input("Enter a number: ")
number_2 = input("Enter another number: ")

# convert the two numbers to integers
number_1_int = int(number_1)
number_2_int = int(number_2)

a = number_1_int
b = number_2_int

# swap the values of a and b
# first method
temp = a
a = b
b = temp

print(f"After swapping using first method: a = {a}, b = {b}")

# second method
a = number_1_int
b = number_2_int
a, b = b, a

print(f"After swapping using second method: a = {a}, b = {b}")

32  # Exercise 1.1
a_str = input("Enter first number: ")
a = int(a_str)
if int(a) > 10:
    print("The number is greater than 10")
else:
    print("The number is less than or equal to 10")

# Exercise 1.2

age = input("What is your age ? ")

if int(age) > 18:
    print("You are an adult")

else:
    print("You are a minor")

# Exercise 1.3

grade = input("Grade from 0 to 100 ")

if int(grade) > 90:
    print("A")
elif int(grade) > 80:
    print("B")
elif int(grade) > 70:
    print("C")
elif int(grade) > 60:
    print("D")
else:
    print("F")

# Exercise 1.4
a = 5
b = 10
if a < 8 and b > 8:
    print("Both conditions are true")

# Exercise 1.5
x = 5

if x == 5:
    print("x is 5")

# Exercise 2.1

amount = input("Enter the amount: ")

if float(amount) > 50 and float(amount) < 100:
    amount = float(amount) * 0.90
    print("You get a 10% discount")
    print("Total amount after discount:", amount)
elif float(amount) >= 100:
    amount = float(amount) * 0.80
    print("You get a 20% discount")
    print("Total amount after discount:", amount)
else:
    print("No discount applied")

# Exercise 2.2

age2 = input("Enter your age: ")

if int(age2) < 12:
    price = 5
    print("Ticket price is $5")

if int(age2) < 59:
    price = 10
    print("Ticket price is $10")

if int(age2) >= 60:
    price = 7
    print("Ticket price is $7")

# 2.3
A = input("lenght of side A: ")
B = input("lenght of side B: ")
C = input("lenght of side C: ")

# Can A B and C form a valid triangle?
if (
    (int(A) + int(B) > int(C))
    and (int(A) + int(C) > int(B))
    and (int(B) + int(C) > int(A))
):
    print("Yes, the sides can form a triangle")
else:
    print("No, the sides cannot form a triangle")

# 2.4
weight = input("Enter your weight in kg: ")
height = input("Enter your height in meters: ")
bmi = float(weight) / (float(height) * float(height))
print(bmi)

if bmi < 18.5:
    print("underweight")
elif bmi < 24.9:
    print("normal weight")
elif bmi < 29.9:
    print("overweight")
else:
    print("obesity")

# 2.5
# Ask the user for two numbers
num1_str = input("Enter the first number: ")
num2_str = input("Enter the second number: ")

# Convert the numbers (using float allows for decimals)
num1 = float(num1_str)
num2 = float(num2_str)

# Check the signs without multiplying
# c. Check for zero first (if either is zero, the product is zero)
if num1 == 0 or num2 == 0:
    print("The result is 0.")
# a. Check if both have the same sign (both positive OR both negative)
elif (num1 > 0 and num2 > 0) or (num1 < 0 and num2 < 0):
    print("The result is positive")
# b. Otherwise, they must have different signs
else:
    print("The result is negative")
# 3.1


income_str = input("Enter your annual income: ")
income = float(income_str)

tax = 0

if income > 0:
    tax_bracket1 = min(income, 10000)
    tax += tax_bracket1 * 0.10

if income > 10000:
    tax_bracket2 = min(income - 10000, 30000)
    tax += tax_bracket2 * 0.15

if income > 40000:
    tax_bracket3 = min(income - 40000, 40000)
    tax += tax_bracket3 * 0.20

if income > 80000:
    tax_bracket4 = income - 80000
    tax += tax_bracket4 * 0.25

print(f"you owe {tax} to the goverment")

# 3.2
year_str = input("Enter a year: ")
year = int(year_str)

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# 3.3
weight = input("Enter your weight in kg: ")
if float(weight) >= 1000:
    print("Did you mean to enter your weight in grams?")
    weight = float(weight) / 1000  # Convert grams to kg
    print(f"Your weight in kg is: {weight} kg")
height = input("Enter your height in meters: ")
if float(height) >= 100:
    print("Did you mean to enter your height in centimeters?")
    height = float(height) / 100  # Convert cm to meters
    print(f"Your height in meters is: {height} meters")
bmi = float(weight) / (float(height) * float(height))
print(bmi)

if bmi < 18.5:
    print("underweight")
elif bmi < 24.9:
    print("normal weight")
elif bmi < 29.9:
    print("overweight")
else:
    print("obesity")

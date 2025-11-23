# Exercise 2-1

integers = [0, 1, 3]
integers.append(4)  # first method -> add element at the end of the list


integers = [0, 1, 3]
integers.insert(3, 4)  # second method -> add element where I want


integers.insert(2, 2)  # add element "2" in the 3rd position of the list
print(integers)

integers1 = [5, 6, 7, 8]  # new list

numbers = integers + integers1  # add the 2 lists
numbers.remove(0)  # remove the first element
print(numbers)

# Exercise 2-2

floats = [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7, 8.8]

a = floats[1:4]  # question 2
b = floats[2:]  # question 3
c = floats[:5]  # question 4
d = floats[::-1]  # question 5

# Exercise 2-3

my_list = ["abc", False, 1, 3.14159]

# my_list[1] = True  # How to do it in one operation ?
# my_list[2] = 0
# answer
my_list[1:3] = [True, 0]
print(my_list)

abc = my_list.pop(
    0
)  # -> assign the first element to a variable AND remove it from the original list
print(abc)
var1, var2, var3 = my_list  # 3 variables -> 3 elements in the list

print(var1)
print(var2)
print(var3)

# Exercise 2-4
numbers = [3, 4, 5, 1, 2]

a = int(input("Enter a number: "))

if a > max(numbers):  # first method
    print("Higher")
else:
    print("Lower or equal")

b = int(input("Enter a number: "))

numbers.sort()
max_value = numbers[-1]

if b > max_value:  # Second Method
    print("Higher")
else:
    print("Lower or equal")


# Exercise 2-5

sports = ["Football", "Basketball", "Swimming", "Tennis"]

fav = input("What is you fav sport ?: ").capitalize()

if fav in sports:
    print("We love that too")
else:
    print("Sorry idk this sport")



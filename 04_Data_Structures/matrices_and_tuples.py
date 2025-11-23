# Exercise 3-1

a = int(input("First Number: "))
b = int(input("Second Number: "))
c = int(input("Third Number: "))

numbers = (a, b, c)

if a + b > c:
    reversed_numbers = numbers[::-1]
    print(reversed_numbers)
else:
    print(numbers)


# Exercise 3-2

values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(values[0:2][::-1])


# Exercise 3-3

matrix = [
    [1, 2, 3],  # index 0 (Ligne 1)
    [4, 5, 6],  # index 1 (Ligne 2)
    [7, 8, 9],  # index 2 (Ligne 3)
]

print(matrix[2][1])  # print 8 element

print(matrix[1])  # print 2nd row

print(matrix[0][2], matrix[1][2], matrix[2][2])

print(matrix[0][0], matrix[1][1], matrix[2][2])


# Exercise 3-4

first_list = [0, 1]  # maniere non "pythonique"
second_list = ["on", "off"]
third_list = [True, False]

# make each line and then mix them in a single tuple

# first line
element1_line1 = first_list[0]
element2_line1 = first_list[-1]
element3_line1 = tuple(first_list[::-1])

line_1 = [element1_line1, element2_line1, element3_line1]
print(line_1)

# second line
element1_line2 = second_list[0]
element2_line2 = second_list[-1]

line_2 = tuple([element1_line2, element2_line2])

print(line_2)

# third line

element1_line3 = second_list[-1]
element2_line3 = second_list[0]
element3_line3 = third_list[0]
element4_line3 = third_list[-1]

line_3 = [element1_line3, element2_line3, element3_line3, element4_line3]

print(line_3)

# fourth line

element1_line4 = third_list[0]
element2_line4 = third_list[-1]

line_4 = [element1_line4, element2_line4]

print(line_4)


final = (line_1, line_2, [line_3, line_4])

print(final)


# Données de départ
a = [0, 1]  # manière pythonique
b = ["on", "off"]
c = [True, False]

# Ton objectif : reconstruire ceci en utilisant des opérations sur a, b et c
# ([0, 1, (1, 0)], ('on', 'off'), [['off', 'on', True, False], [True, False]])

part_1 = a + [tuple(a[::-1])]

part_2 = b[::-1] + c

final_1 = (part_1, tuple(b), [part_2, c])

print(final_1)

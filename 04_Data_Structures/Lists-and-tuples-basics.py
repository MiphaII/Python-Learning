# Exercise 1-1

fruits = ["apple", "banana", "cherry"]
print(fruits)
vegetables = ("carrot", "broccoli", "lettuce")
print(vegetables)

# Exercise 1-2

colors = ["red", "blue", "green", "yellow", "pink"]
print(colors[1], colors[-2])
grades = ("A", "B", "C", "D", "F")
print(grades[0], grades[-1])

# Exercise 1-3

days = ["Monday", "Tuesday", "Wendesday", "Thursday", "Friday"]

days[2] = "Wednesday"

print(days)

# Exercise 1-4

animals = ["cat", "dog", "apple"]

del animals[2]
print(animals)
animals.append("rabbit")
print(animals)

# faster way to do it -> replace apple by rabbit in 1 line
animals[2] = "rabbit"
print(animals)

# Exercise 1-5

months_tuple = ("Jan", "Feb", "Mach", "Apr")

# months[2] = "March" -> can't modify a typle>

months_list = list(months_tuple)

months_list[2] = "March"

print(months_list)

# Exercise 1-6

fishes = ["catfish", "perch", "cod", "carp"]

# first way to show the last element

print(fishes[-1])

# Second way to show the alst element
print(fishes[3])  # there is pbbly another way but idk it

fishes[1] = "clownfish"
print(fishes)

# Exercise 1-7

tuple_number = (0, 0, 1, 0, 1, 1)

print(tuple_number.count(0))

print(tuple_number.index(1))

del tuple_number

# Exercise 1-8

first_list = [0, 1, 3, 4]

copy_list = first_list

# copy_list[-1] = 100   -> also modifies first list ?? -> only a new name fot first_list

copy_list = first_list[:]  # creates a new entire list
copy_list = (
    first_list.copy()
)  # another way to create a new list similar to the firs_list

copy_list[-1] = 100
print(first_list)
print(copy_list)

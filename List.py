# Lists are used to store multiple items in a single variable.
# List items are ordered, changeable, and allow duplicate values.
# If you add new items to a list, the new items will be placed at the end of the list.

# Create some lists
numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "mango", "banana", "cherry", "watermelon"]
vehicles = ["car", "bus", "bike", "train", "flight"]
names = ["john", "doe", "deve", "kevin", "smith"]

# Printing lists
print(f"These are the numbers: {numbers}")
print(fruits)
print(vehicles)
print(names)

# Printing based on index
print(fruits[2])
print(numbers[4])
print(fruits[4])
print(vehicles[3])
print(names[2])

# Append and iterate
fruits.append("apple")
print(fruits)

# Find length of a list
print(len(fruits))
print(len(vehicles))
print(len(names))
fruits.append("#$%^")
for n in fruits:
    print(n)

# Add items to a list (avoid using the name `list` which shadows the built-in)
my_list = []
my_list.append("first")
my_list.append("2nd")
my_list.append("3rd")
my_list.append("4th")
my_list.append("5th")
my_list.append("6th")
print(my_list)

# Take list input from user
# NOTE: This will prompt 5 times. If running non-interactively, comment out.
num = []
for i in range(5):
    n = input("Enter any number/name: ")
    num.append(n)
print(num)

# Find sum of list elements (avoid shadowing built-in `sum`)
add = [10, 20, 30, 40, 50]
x = len(add)
total_sum = 0
for i in range(x):
    total_sum = total_sum + add[i]
    # prints sum of values for each iteration
    print(total_sum)
print(total_sum)  # prints final sum of values

plus = [10, 20, 30, 40]
total = 0
for n in plus:
    total = total + n
print(f"sum of numbers in list is :  {total}")

# Find largest number in a list
largenum = [32, 17, 21, 77, 24, 67]
large = largenum[0]
for ln in largenum:
    if ln > large:
        large = ln
print("Largest in largenum:", large)

numbers2 = [12, 45, 7, 89, 23]
largest = numbers2[0]
for num_ in numbers2:
    if num_ > largest:
        largest = num_
print("Largest number:", largest)

# Find smallest number in a list
smallest = [32, 17, 21, 77, 24, 67]
small = smallest[0]
for sm in smallest:
    if sm < small:
        small = sm
print("Smallest number:", small)

#Lists are used to store multiple items in a single variable.
# List items are ordered, changeable, and allow duplicate values.
# List items are ordered, changeable, and allow duplicate values.
# If you add new items to a list, the new items will be placed at the end of the list.
# The list is changeable, meaning that we can change, add, and remove items in a list after it has been created.
# Since lists are indexed, lists can have items with the same value
# Ex : thislist = ["apple", "banana", "cherry"]

# Create some lists
numbers = [1,2,3,4,5]
fruits = ["apple","mango","banana","cherry","watermelon"]
vehicles = ["car","bus","bike","train","flight"]
names = ["john","doe","deve","kevin","smith"]

# Printing List
print(f"thses are the numbers {numbers}")
print(fruits)
print(vehicles)
print(names)

# Printing based on index

print (fruits[2])
print (numbers[4])
print (fruits[4])
print (vehicles[3])
print (names[2])

fruits.append("apple")
print(fruits)
# Find Length of a List
print(len(fruits))
print (len(vehicles))
print (len(names))
fruits.append("#$%^")
# fruits.remove("")
for n in fruits:
    print(n)

#  Add Items to a List
list = []
list.append("first")
list.append("2nd")
list.append("3rd")
list.append("4th")
list.append("5th")
list.append("6th")
print(list)

# Take List Input From User
num=[]
for i in range(5):
    n = input("Enter any number/name: ")
    num.append(n)
    print(num)

# Find Sum of List Elements
add = [10, 20, 30, 40, 50]
x = len(add)
sum = 0
for n in range(x):
    sum=sum+add[n]
    print(sum)#prints sum of values for each iteration
print(sum) #prints final sum of values

plus = [10,20,30,40]
total = 0
for num in plus:
    total = total+num
print(f"sum of numbers in list is :  {total}")

# Find Largest Number in a List
largenum = [32, 17, 21, 77, 24, 67]
large = largenum[0]

for ln in largenum:
        if ln > large:
             large = ln
             print(ln)

numbers = [12, 45, 7, 89, 23]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print("Largest number:", largest)

#  Find Smallest Number in a List
smallest = [32, 17, 21, 77, 24, 67]
small = smallest[0]

for sm in smallest:
     if sm<small:
          small = sm
print(small)
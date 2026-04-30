# 1. Check if a number is positive, negative, or zero
try:
    num = int(input("enter a number = "))
    if num > 0:
            print(f"Given number is positive = {num}")
    elif num<0:
            print(f"Given number is Negative = {num}")
    elif num==0:
            print(f"given number is zero = {num}")
    
except:
    print("You entered value is not numeric")

# 2. Check if a number is even or odd
# using above number for this program as well

if num%2==0:
      print("Given number is even")
else:
      print("Given number is odd")

# 3. Check voting eligibility
age = int(input("Enter you age: ")) 

if age >=110:
      print("Age is invalid")
elif age>=18:
      print("You are eligible for voting, utilize your voting right")
else:
      print ("You are not eligible")

# 4. Find the largest of two numbers
num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))

if num1>num2:
      print(f"{num1} is big")
elif num1<num2:
      print(f"{num2} is big")
else:
      print(f"both are equal {num1} = {num2}")

# 5. Simple login check
username = input("enter username :")
password = input("Enter password :")

if username == "admin" and password=="12345":
      print("User login success")
else:
      print("Login failed")

# Grade Calculator With Fail Condition
marks = int(input("Enter marks"))
if marks == 0 or marks >100:
      print ("invalid marks")
elif marks <35:
      print ("You are failed")
elif marks == 36:
      print ("You are just passed")
elif marks >=60:
      print ("You passed with 1st class")
elif marks >=75:
      print ("You passed with distinction")
else:
      print ("You are passed")

# Electricity Bill Calculator
# per 100 units bill is 200
# more than 100 units bill is 200 + extra units*4
# more than 200 units bill is 200 for 1st 100 units + till 200 units bill is 400 + remaining more than 200 bill is bill*3 extra units*4

units = float(input("enter your power bill: ")) 

if units<100:
      print("your electricity bill zero")
elif units <=100:
      bill = units*2      
      print(f"your electricity bill  = {bill}")
elif units <=300:
      bill = (100*2)+(units-100)*4
elif units <=500:
      bill = (100*2)+(200*4)+(units-300)*6
else:bill = (100 * 2) + (200 * 4) + (200 * 6) + (units - 500) * 8
print("Total bill:", bill)

      
# Leap Year Checker
year = int(input("Enter year: "))

if year%4==0:
      print(f"Year you entered is Leap Year {year}")
elif year%400==0:
      print(f"Year you entered is Leap Year {year}")
elif year%100==0:
      print(f"Year you entered is Not Leap Year {year}")
else:
      print(f"Year you entered is Not Leap Year {year}")

# ATM Withdrawal Program
balance = 10000
amount = int(input("Enter amount to withdraw: "))

if amount <= 0:
    print("Invalid amount")
elif amount % 100 != 0:
    print("Amount must be multiple of 100")
elif amount > balance:
    print("Insufficient balance")
else:
    balance = balance - amount
    print("Withdrawal successful")
    print("Remaining balance:", balance)

# Login With Role
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "admin123":
    print("Welcome Admin")
elif username == "teacher" and password == "teach123":
    print("Welcome Teacher")
elif username == "student" and password == "stud123":
    print("Welcome Student")
else:
    print("Invalid login details")

# Discount Calculator
amount = int(input("Enter purchase amount: "))

if amount < 0:
    print("Invalid amount")
elif amount >= 10000:
    discount = amount * 0.30
elif amount >= 5000:
    discount = amount * 0.20
elif amount >= 2000:
    discount = amount * 0.10
else:
    discount = 0

if amount >= 0:
    final_amount = amount - discount
    print("Discount:", discount)
    print("Final amount:", final_amount)

# Password Strength Checker
password = input("Enter password: ")

if len(password) < 8:
    print("Weak password")
elif password.isalpha():
    print("Medium password: add numbers or symbols")
elif password.isdigit():
    print("Medium password: add letters or symbols")
else:
    print("Strong password")

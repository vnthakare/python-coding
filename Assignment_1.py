#1. Check if a number is positive, negative, or zero.

n = 45
if n > 0 :
   print("No. is positive")

elif n < 0:
   print("No. is negative")

else:
   print("ZERO")


#2. Check whether a number is even or odd.

n = 45
if n % 2 == 0 :
   print("Number is even")

else:
   print("Number is odd")


#3. Find the greater of two numbers.

n1 = 23
n2 = 45

if n1 > n2 :
   print(f"{n1} is greater")

else : 
   print(f"{n2} is greater")


#4. Find the greatest of three numbers.

n1 = 23
n2 = 45
n3 = 34

if n1 > n2 and n1 > n3 :
   print(f"{n1} is greater")

elif n2 > n1 and n2 > n3 :
   print(f"{n2} is greater")

elif n3 > n1 and n3 > n2 :
   print(f"{n3} is greater")

else :
   print("all no are equal")



#5. Check if a person is eligible to vote (age ≥ 18).

age = int(input("Enter the age of Person : "))

if age >= 18 :
    print("Person is eligible to vote")

else:
    print("Person is not  eligible to vote")


#6. Check whether a year is a leap year.

year = input("Enter the year")

if year % 400 :
    print(f" {year} is leap year")
elif year % 100 != 0 and year % 4 == 0:
    print("Leap year")

else:
    print("Not a leap year")

#7. Check if a character is a vowel or consonant.

char = input("Enter the character  : ")

if char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u':
    print(f"{char} character is a vowel")

else:
    print(f"{char} character is a consonant") 



#8. Check whether a number is divisible by 5 and 11

num = int(input("Enter the num : "))

if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by 5 and 11")

else:
    print(f"{num} is not divisible by 5 and 11")


#9. Check if a number is a multiple of both 3 and 7

num = int(input("Enter the num : "))

if num % 3 == 0 and num % 7 == 0:
    print(f"{num} is multiple by 3 and 7")

else:
    print(f"{num} is not multiple of both 3 and 7")


# 10. Assign grades based on marks:
# 90–100: A
# 80–89: B
# 70–79: C
# 60–69: D
# Below 60: F

Marks = int(input("Enter the marks : "))

if Marks >= 90 and Marks <= 100:
    print("A")

elif Marks >= 80 : # and Marks <= 89:
    print("B")

elif Marks >= 70 : #and Marks <= 79:
    print("C")

elif Marks >= 60 : # and Marks <= 69:
    print("D")

elif Marks < 60 :
    print("F")

else:
    print("Invalid marks")


# 11. Check if a character is uppercase or lowercase.

char = input("Enter the character : ")

if(char == char.upper()):
    print("character is uppercase")

else:
    print("character is lowercase")


# 12. Find whether the entered alphabet is a vowel using if-elif.

char = input("Enter the character  : ")

if char == 'a':
    print("Alphabet is a vowel")

elif char == 'e':
    print("Alphabet is a vowel")

elif char == 'i':
    print("Alphabet is a vowel")

elif char == 'o':
    print("Alphabet is a vowel")

elif char == '':
    print("Alphabet is a vowel")

else :
    print("Not Vovel")


# 13. Check if three sides can form a triangle.

side_1 = int(input("Enter the value for side 1: "))
side_2 = int(input("Enter the value for side 2: "))
side_3 = int(input("Enter the value for side 3: "))

if side_1 + side_2 > side_3 and side_2 + side_3 > side_1 and side_1 + side_3 > side_2 :
    print("Three sides can form a triangle")

else:
    print("three sides can not form a triangle")


# 14. Determine the type of triangle (Equilateral, Isosceles, Scalene).

side_1 = int(input("Enter the value for side 1: "))
side_2 = int(input("Enter the value for side 2: "))
side_3 = int(input("Enter the value for side 3: "))

if side_1 == side_2 == side_3 :
    print("Triangle is Equilateral")

elif side_1 == side_2 or side_1 == side_3 or side_2 == side_3 :
    print("Triangle is Isosceles")

else:
    print("Triangle is Scalene")


# 15. Find the largest among four numbers.

a = 23
b = 45
c = 48
d = 20

if a > b and a > c and a > d :
    print(f"{a} is grater among four")

elif b > a and b > c and b > d :
    print(f"{b} is grater among four")

elif c > b and c > a and c > d :
    print(f"{c} is grater among four")

elif d > b and d > c and d > a :
    print(f"{d} is grater among four")

else :
    print("not valid")


# 16. Check whether a number is a three-digit number.

num = int(input("Enter the number: "))
count = 0

while num > 0:
    num = num // 10
    count += 1

if count == 3:
    print("Number is a three-digit number")
else:
    print("Number is not a three-digit number")
    


# 17. Calculate electricity bill using slab rates

slab_unit = int(input("Enter the slab rates : "))

print("Electricity bill using slab rates")

if slab_unit >0 and slab_unit <= 100:
    bill = slab_unit * 5
    print(bill)

elif slab_unit >100 and slab_unit <= 200:
    bill = slab_unit * 7
    print(bill)

elif slab_unit > 200:
    bill = slab_unit * 10
    print(bill)

else:
    print("Invalid number.")


# 18. Calculate income tax based on income slabs

income = int(input("Enter your Income : "))

if income >0 and income <= 300000:
    tax_rate = 0 
    tax = (income * tax_rate) / 100

    print(tax)

elif income >= 300001 and income <= 600000:
    tax_rate = 5 
    tax = (income * tax_rate) / 100

    print(tax)

elif income >= 600001 and income <= 1000000:
    tax_rate = 10 
    tax = (income * tax_rate) / 100

    print(tax)

elif income > 1000000 :
    tax_rate = 20 
    tax = (income * tax_rate) / 100

    print(tax)

else:
    print("Invalid Amount")


# 19. Check if a student passes (minimum 35 marks in each subject)

m1 = int(input("Enter marks in Sub 1: "))
m2 = int(input("Enter marks in Sub 2: "))
m3 = int(input("Enter marks in Sub 3: "))

if m1 < 0 or m1 > 100 or m2 < 0 or m2 > 100 or m3 < 0 or m3 > 100:
    print("Invalid marks")

elif m1 >= 35 and m2 >= 35 and m3 >= 35:
    print("Student Passed")

else:
    print("Student Failed")


# 20. Find whether a number is within a given range.

num = int(input("Enter the no.: "))

if num >= 1 and num <= 20:
    print(f"{num} is in given range")

else:
    print("Not in range")



# 21. Build a simple calculator using if-elif-else (+, -, *, /).

a = int(input("Enter the no.: "))
b = int(input("Enter the no.: "))

op = input("Enter the operator : ")

if op == '+':
    print(a + b)

elif op == '-':
    print(a - b)

elif op == '*':
    print(a * b)

elif op == '/':
    print(a / b)

else:
    print("Invalid Operator")


# 22. Check if a year is a century leap year.

century_year = int(input("Enter the year : "))

if century_year % 400 == 0  and century_year % 100 == 0 :
    print("Year is a century leap year")

else :
    print("Not leap year")


# 23. Determine the season based on the month number.

month = int(input("Enter the month number : "))

if month == 3 or month == 4 or month == 5 or month == 6 :
    print("Summer...🌞")

elif month == 7 or month == 8 or month == 9 or month == 10 :
    print("Monsoon...⛈️")

elif month == 11 or month == 12 or month == 1 or month == 2 :
    print("Winter...☃️")

else:
    print("Invalid Month")


# 24. Find the number of days in a month.

month = int(input("Enter the month number : "))
year = int(input("Enter the year : "))

if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12 :
    print(f"{month} month is having 31 days ")

elif month == 4 or month == 6 or month == 9 or month == 11 :
    print(f"{month} month is having 30 days ")

elif month == 2 :
    if year % 400 == 0 :
        print("February has 29 days")

    elif year % 100 != 0 and year % 4 == 0:
        print("February has 29 days")

    else:
        print("February has 28 days")

else:
    print("Invalid month number")



# 25. Check whether a password meets minimum conditions (length, digits, etc.).

password = input("Enter your password: ")

digit = 0
uppercase = False

for char in password:
    if char.isdigit():
        digit = True

    if char.isupper():
        uppercase = True

if len(password) >= 8 and digit and uppercase :
    print("valid password")

else:
    print("Invalid password")


# 26. Determine ticket price based on age category.

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")

elif age < 5:
    print("Ticket is free")

elif age <= 12:
    print("Ticket price is Rs. 50")

elif age <= 59:
    print("Ticket price is Rs. 100")

else:
    print("Ticket price is Rs. 70")


# 27. Calculate discount based on purchase amount.

amount = int(input("Enter the amount : "))

if amount >0 and amount < 1000 :
    print("No Discount")

elif amount >= 1000 and amount <= 4999:
    discount_percent = 5

elif amount >= 1000 and amount <= 4999:
    discount_percent = 10

elif amount >= 1000 and amount <= 4999:
    discount_percent = 15

else :
    print("Invalid purchase amount")

discount = (amount * discount_percent ) / 100
final = amount - discount

print(f"Final amount of product is : {final} ")



# 28 Check if a person is eligible for a driving license (age and eyesight condition).

age = int(input("Enter the age : "))

eyesight = input("Eyesigh is normal or not (yes / no): ")

if age >= 18  and eyesight == 'yes' :
    print("Eligible for a driving license")

elif age < 18 :
    print("Not eligible for a driving license due to age")

elif eyesight == "no" :
    print("Not eligible for a driving license due to eyesight")

else:
    print("Invalid age is given")



# 29. Create a login system with username and password validation.

username = input("Enter username : ")

passward = input("Enter passward : ")

if username =="admin" and passward == "Pass123" :
    print("Login Successful")

elif username !="admin" and passward != "Pass123" :
    print("Invalid username and password")

elif username != "admin":
    print("Invalid username")

elif passward != "Pass123" :
    print("Incorrect password")

else:
    print("invalid info")


# 30  Create a menu-driven program using if-elif-else with options like:
# Addition
# Subtraction
# Multiplication
# Division
# Exit


print("         Menu         ")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplicatio")
print("4.Division")
print("5.Exit")

choice = int(input("Enter your choice :  "))

if choice == 1 or choice == 2 or choice == 3 or choice == 4:

    num1 = int(input("Enter the num1 : "))
    num2 = int(input("Enter the num2 : "))

    if choice == 1 :
        print(f"Result is : {num1 + num2} ")

    elif choice == 2 :
        print(f"Result is : {num1 - num2} ")

    elif choice == 3 :
        print(f"Result is : {num1 * num2} ")

    elif choice == 4 :

        if num2 == 0 :
            print("Cannot divide by zero")

        else:
            print(f"Result is : {num1 / num2} ")

elif choice == 5:
        print("Exiting program")

else:
    print("Invalid choice")
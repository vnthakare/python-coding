# 1. Write a function is_even(n) that returns "Even" if the number is even, otherwise "Odd".

#n= int(input("Enter the n : "))

def is_even(n):
    if n % 2 == 0 :
        print("Even")

    else:
        print("Odd")

is_even(22)


# 2. Largest of Two Numbers
        #Write a function largest(a, b) that returns the larger number.

def largest(a, b):
    if a > b :
        print(f"largest no. is : {a}")

    else:
        print(f"largest no. is : {b}")
        
largest(23, 45)



#  3. Print Numbers
#       Write a function print_numbers(n) that prints numbers from 1 to n using a loop.


def print_numbers(n):
    for i in range(1 , n+1):
        print(i)

print_numbers(7)


#  3. Sum of Numbers
#        Write a function sum_n(n) that returns the sum of numbers from 1 to n. 

def sum_n(n):
    sum = 0
    for i in range (1 , n+1):
        sum = sum + i

    print(sum)
sum_n(10)



# 4.  Multiplication Table
#         Write a function table(n) that prints the multiplication table of n from 1 to 10.

def table(n):
    for i in range (1,11):
        print(f"{i} x {n}  = {i*n}")

table(2)


# 5. Count Even Numbers
# Write a function that takes a list and returns how many even numbers it contains.
# Example:
# count_even([1, 2, 3, 4, 6])
# Output:3

def even_count():
    l = [1, 2, 3, 4, 6]
    count = 0

    for i in range (len(l)):
        if l[i] % 2 == 0:
            count +=1

    print(count)

even_count()



#  6.  Find Maximum
#  Without using max(), write a function that returns the largest number in a list.
 
l = [25,5,10,47,63, 2]
def larger() :
    large = 0
    for i in range (len(l)):
       
       if l[i] > large:
           large = l[i]

    print(f"{large} is the largest no. in the list")

larger()


# 7. FizzBuzz
# Write a function that prints numbers from 1 to 100.
# If divisible by 3, print "Fizz".
# If divisible by 5, print "Buzz".
# If divisible by both, print "FizzBuzz"


def fizzBuzz():
    for i in range (1,101):
        if i % 3== 0 and i % 5 == 0 :
            print("FizzBuzz")

        elif i % 3 == 0 :
            print("Fizz")

        elif i % 5 == 0 :
            print("Buzz")

        else:
            print("not")

fizzBuzz()


#  8. Palindrome Checker
#  Write a function that returns True if a string is a palindrome.


def palindrome():
    s = "radar"
    org = s
    rev = ""
    while len(s) > 0 :
        
        rev =rev + s[-1]
        s = s[ : -1]

    print (rev)
    if org == rev:
        print("string is a palindrome")
        print(org == rev)

palindrome()


# 9. Count Vowels
# Write a function that counts the vowels in a string.

def c_vovel():

    s = "vaishnavi"
    count =0

    for ch in s:

       if ch in "aeiou" : 
           count += 1
    print(count)

c_vovel()


# 10. Second Largest Number
# Write a function that returns the second largest number in a list without using sort().

l = [25,5,10,47,63, 2]

def sec_large_no():
    larger = 0
    sec_larger = 0

    for i in l:

        if i > larger:
            sec_larger = larger
            larger = i

        elif i > sec_larger:
            sec_larger = i 
        

    print(f"{larger} is largest no.")
    print(f"{sec_larger} is second largest no.")

sec_large_no()



# 11. Guessing Game
# Generate a random number between 1 and 10.
# Keep asking the user to guess until they get it right.
# Use a loop, conditionals, and functions.


import random

def guessing_game():
    num = random.randint(1, 10)

    while True:
        guess = int(input("Guess the number between 1 to 10: "))

        if guess == num:
            print("Correct Guess...!")
            break

        else:
            print("Try again...")

            if guess > num:
                print("Your guess is too high!")

            elif guess < num:
                print("Your guess is too low!")

guessing_game()


# 15.  Write a function grade(marks) that:
# Returns "A" for marks ≥ 90
# Returns "B" for marks ≥ 80
# Returns "C" for marks ≥ 70
# Returns "D" for marks ≥ 60
# Otherwise returns "F"
 
def grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 60:
        return "D"

    else:
        return "F"

print(grade(8))
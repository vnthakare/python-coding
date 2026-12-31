x=4
y=7

# print(x==y)
# print(x>y)
# print(x<y)
# print(x>=y)


# print(x==y and x<y)
# print(x==y or x<y)
# print(not x==y)

# x+=4
# print (x)

# x=5
# print(x)

# x-= 3
# print(x)

# x/=2
# print(x)

# x=10
# x //= 2
# print(x)

# x=10
# x %= 2
# print(x)

# a= 3
# b =4

# print(a is b)
# print(a is not b)

# b=a
# print(a is b)


# a= "This is Vaishnavi Thakare"
# print("Thakare" in a)
# print("Thakare" not in a)




# if Statement

# age = 18

# if age >18 :
#     print("you can vote")

# else:
#     print("you can't vote")


# age=int(input("Enter your age"))

# if age > 18 :
#      print("you can vote")

# else:
#    print("you can't vote")


# age=input("Enter your age")
# print(type(age))





# nested if 


# age=int(input("Enter your age : "))

# country = input("Enter your country : ")

# if age >=18:
#     if country.lower() == "india":
#         print("you are Indian")
#         print("you can start business")

#     else:
#         print("you are not Indian")

# else:
#     print("you can not start business")



# country = input("Enter country name = ")
# state = input("Enter state name = ")
# city = input("Enter city name = ")

# if country == "india":
#     if state == "maharashtra":
#         if city == "pune":
#             print("you can vote")

#         else:
#             print("you should be from pune")

#     else:
#         print("you should be from maharashtra")

# else:
#     print("Indian citizenship is req")



age = int(input("Enter age = "))

if age > 10 and age <= 20:
    print("You are too young")

elif age > 20 and age <= 30:
    print("You are adult")

elif age > 30 and age <= 40:
    print("You are about to old")

elif age > 40 and age <= 50:
    print("You are running to old")

elif age > 50 and age < 60:
    print("very old")

else:
    print("Invalid...")
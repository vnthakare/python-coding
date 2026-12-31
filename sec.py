# color = input("Enter a color: ")

# match color:
#     case "red":
#         print("color is red")

#     case "blue":
#         print("color is blue")

#     case "green":
#         print("color is green")

#     case "pink":
#         print("color is pink")

#     case _:
#         print("you have no color")


# type conversion 
# implicit 
# explicit

# loops
# n=10
# for i in range(n):
#     print(i)



# for i in range(1,11,2):
#     print(i)

# for i in range(1,11):
#     print(i * 2)

# formated strings  <-----

# a = 5
# b = 6

# print(f"Addition of the {a} + {b} = {a + b}")


# num = int(input("Enter the number : "))
# for i in range (1,11):
#     print(f"{i} * {num} = { i * num}")


#  Break , continue , pass    
# print("continue")
# for i in range(1,11):
#     if i == 4:
#         continue

#     print(i)

# print("break")
# for i in range(1,11):
#     if i == 4:
#         break

#     print(i)

# print("pass")
# for i in range(1,11):
#     if i == 4:
#         pass

#     print(i)



sentence = "I am vaishnavi thakare , student of snjb kbj coe chandwad"
# print(len(sentence))

# print(sentence[56])


# for i in range(57):

#   print(sentence[i])


result = ""


# for i in range(len(sentence)):
#   if sentence[i] == " ":
#     result += "9"
      
#     continue
#   result += sentence[i]

# print(result)


for i in range(len(sentence)):
    if sentence[i] == " ":
        result = sentence.replace(" " , "9")


print(result)
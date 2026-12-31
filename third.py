# list = ["Apple","Banana","Mango","Kivi"]

# for i in list:
#     print(i.upper())


# While loop

# i = 0

# while(i <= 10):
#     print(i)

#     i+=1


# l = "I am vaishnavi thakare , student of snjb kbj coe chandwad"
# i=0
# while (i< len(l)):
#     print(l[i])

#     i+=1


# while(i < len(l)):
#     print(l[i])
#     if (i == 4):
#        break
#     i+=1

# while(i < len(l)):
#     print(l[i])
#     if (i == 4):
#        pass
#     i+=1

# result =""
# while (i < len(l)):
#     if l[i] == " ":
#             result = l.replace(" " , "9")
#     print(result)

#     i+=1



#******   DSA     ******


# List 
#      mutable, mix, empty

# fruits = ["mango","apple","Banana","Cherrty", True , 21 , 23.5]
# f2= ["abc","cdf","efg"]
# print(fruits[2:6])
# print(fruits[-1])
# print(fruits[::-1])
# print(fruits[:])

# fruits.append("Sugar")
# fruits.insert(3,"ghee")
# print(fruits)
# fruits.extend(f2)

# print(fruits)

# fruits.pop(5)
# fruits.remove(21)
# fruits.remove("ghee")

# print(fruits)



# fruits = ["mango","apple","Banana","Cherrty"]
# fruits.sort()
# print(fruits)

# Dictionary

#person = { "Name" : "vaishnavi" , "salary":50000 , "city":"nashik" }
# print (person["city"])
# person["hobbies"]=("phone","reading","travel")
# print(person)
# person.pop("hobbies")
# print(person)

# print (person["city"][1])

# print (person.keys())
# print (person.values())
# print (person.items())




# practice

# list = ["Apple", "Banana", "Mango", "Kiwi"]
# list.append("Orange")
# list.insert(2, "Grapes")
# list.remove("Banana")
# print(list)


# person = {
#     "Name": "Vaishnavi",
#     "salary": 50000,
#     "city": "Nashik"
# }
# print(person["Name"])
# person["salary"]=60000
# person["hobbies"]=["Reading", "Travel", "Coding"]
# print(person.keys())
# print(person.values())



# sentence = "I am learning Python"

# i=0
# while(i< len(sentence)):
#     print(sentence[i])
#     i+=1


sentence = "I love Python and AI"
result =""
for i in range (len(sentence)):
    if (sentence[i]==" "):
        result += "9"

        continue

    result

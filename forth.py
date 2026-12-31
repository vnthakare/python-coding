l = (1,2,"Hi",4,True,6)
# print(l)
# print(type(l))
# print(l[1:4])

# # unpacked the tuple

# a,b,c,d,e,f = l
# print(a,b,c,d,e,f)
# print(type(a))


# l = list(l)
# l.append(34)
# print(l)
# print(type(l))
# l = tuple(l)
# print(l)
# print(type(l))



# Set

# fruits = {"a","b","c"}
# fruits2 = {"aa","bb","cc"}

# fruits.update(fruits2)

# print(fruits)
# fruits.add("mango")
# print(fruits)

# fruits.remove("aa")
# fruits.discard("a")
# fruits.discard("aa")
# print(fruits)

# numbers = {50, 10, 40, 20, 30}
# result = sorted(numbers)
# print(result)


# A = {1, 2, 3, 4}
# B = {3, 4, 5, 6}

# print(A.union(B))
# print(A.intersection(B))
# print(A.symmetric_difference(B))
# print(A.difference(B))



# function

# def  table(num):
#     for i in range(1,11):
#         print(f"{i*num}")

# table(2)


# def greetings ():
#     print("hiii...")

# greetings()


# # return                if we use return then print the call function

# def greet():
#     return "Good Morning!!!"


# print(greet())


# def add(a,b,c):
#     return a+b+c

# print(add(34,67,2))

# def sub(a,b,c):
#     return a-b-c

# print(sub(34,67,2))

# def mul(a,b,c):
#     return a*b*c

# print(mul(34,67,2))


# def greet(name):
#     return f"hello {name} !!!!"

# print(greet("Vaishnavi"))

# def greet(name = "XYZ"):
#     return f"hello {name} !!!!"

# print(greet("Vaishnavi"))
# print(greet())



# lambda function              same as function but the one line code

# sub = lambda a,b : a-b

# print(sub(4,2))


# def add_numbers(*args):
#     print(type(args))

#     return sum(args)

# print(add_numbers(1,2,3))
# print(add_numbers(1,2,3,5,6))



#   practice

# i = 1
# while(i<11):
#     print(i)
#     i+=1

# i = 2

# while(i<21):
#    print(i)
      
#    i+=2

# i=10
# while(i>0):
#    print(i)
#    i-=1

# i = 1
# sum = 0
# while(i<11):
#    sum = sum + i

#    i += 1
# print(sum)

# i = 1
# while(i<= 10):
#     print(7 * i)
#     i+=1


# num = 12345
# count = 0
# while(num > 0 ):
#     num = num // 10
#     count += 1
# print(count)


num = 1234
val =0
while ( num > 0):
    digit = num % 10
    val = val * 10 + digit
    num = num // 10
print(val)


num = 121
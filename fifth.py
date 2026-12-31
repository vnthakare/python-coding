# OOPs 


# class person():                    # class
#     def greeting(self):            # function
#         print("Helllooo...")       # methods
                                   
# p = person()                       
                                   
# p.greeting()                       # envoke



# class Home:
#     def fridge(self):
#         print("Coldrinks")

#     def sofa(self):
#         print("Relax")

#     def Tv(self):
#         print("watching movie")

#     def AC(self):
#         print("Cool the temp")

# h = Home()

# h.AC()
# h.sofa()
# h.Tv()
# h.fridge()


# class Home:
#     def fridge(self , choice):
#         print(f"I want {choice}")

#     def sofa(self , choice):
#             print(f"I want to {choice}")

#     def Tv(self , choice):
#             print(f"I want to watch {choice}")

#     def AC(self , choice):
#             print(f"temp is at {choice} °C")


# h = Home()

# h.AC("20")
# h.sofa("relax")
# h.Tv("movie")
# h.fridge("ice cream")

# h.AC("40")
# h.sofa("Sleep")
# h.Tv("news")
# h.fridge("juice")



# class Person:

#     def __init__(self, p_name , p_age , p_designation):
#         self.name = p_name
#         self.age = p_age
#         self.designation = p_designation

# p = Person("Vaishnavi", 19 ,"Engineer")
# p2 = Person("pooja" , 19 , "doctor")
        
# print(p.name, p.age)
# print(p2.name, p2.age , p2.designation)


# class person:
#     def __init__(self, p_name, p_age , p_salary):
#         self.name = p_name
#         self.age = p_age
#         self.salary = p_salary

#     def info (self):
#         print(f"I am {self.name}")
#         print(f"my age is {self.age}")
#         print(f"my salary is {self.salary}")
#         print()

# p =person("vaishnavi", 19 , 70000)
# p2 =person("pooja" , 20 , 50000)

# p.info()
# p2.info()



# class student :
#     def __init__(self, stud_name, stud_mark , stud_age, stud_rollno):

#         self.name= stud_name
#         self.mark = stud_mark
#         self.age = stud_age
#         self.rollno = stud_rollno

#     def info(self):

#         print(f"Name of the student : {self.name}")
#         print(f"marks of the student : {self.mark} SGPA")
#         print(f"age of the student : {self.age}")
#         print(f"Rollno of the student : {self.rollno}")
#         print()


# s = student("PYQ" , 9.0 ,19, 67)
# s2 = student("XYZ" , 8 , 20, 101)
# s.info()
# s2.info()




# Practice

# num = 121
# main = num
# rev = 0

# while (num >0):
#     digit = num % 10
#     rev = rev * 10 + digit

#     num = num // 10

# if main == rev:
#         print("palindrome")

# else:
#         print(" not palindrome")


# n = 12345
# count =0

# while n > 0:
#        digit = n % 10
#        n = n // 10

#        count +=1
# print(count)

# n = 1234567
# total =0

# while n > 0:
#        digit = n % 10
       
#        total = total + digit
#        n = n // 10
# print(total)


# n = 1234567
# count =0

# while n > 0:
#        digit = n % 10
       
#        if digit % 2==0:
#         count += 1

#        n = n // 10
       
# print(count)


# n = 1234567
# count = 0
# while n> 0:
#     digit = n % 10

#     if digit % 2 != 0:
#        print(digit)
#        count +=1
   
#     n = n // 10
# print()
# print(count)











#**************   OOP   *****************#

# class car:
#     def brand (self):
#        print("toyota")

# c = car()
# c.brand()

# class Home:
#     def AC(self , temp):
#        print(f"The temp is : {temp} °C")

# h = Home()
# h.AC(20)
# h.AC(40)


# class employee:
#     company = "TCS"

#     def __init__(self, empl_name , empl_salary):
#        self.name = empl_name
#        self.salary = empl_salary

#     def info(self):
#        print(f"Employee name : {self.name}")
#        print(f"Employee salary : {self.salary}")
#        print(f"Company : {self.company}")
#        print()


# s = employee("vaishnavi", 60000)
# s2 = employee("sakshi",55000)
       
# s.info()
# s2.info()



# class BankAccount:
#     def __init__(self, bank_owner , bank_balance):
#        self.owner = bank_owner
#        self.balance = bank_balance

#     def deposite(self, amount):
#        self.balance = self.balance + amount

#     def withdraw(self , amount):
#        self.balance = self.balance - amount

#     def show_balance(self):
#        print(f"Account owner : {self.owner}")
#        print(f"current balance : {self.balance}")

# b = BankAccount("XYZ" , 12000)

# b.deposite(12000)
# b.withdraw(1000)
# b.show_balance()



# class product:
#     def __init__(self, product_name , price):
#        self.pname = product_name
#        self.price = price

#     def discount(self , percent):
#        discount_amount = self.price * percent / 100
#        self.price = self.price - discount_amount

#     def show(self):
#        print(f"The product name is : {self.pname}")
#        print(f"The price is : {self.price}")

# p =product("TV",15000)

# p.discount(10)
# p.show()


# class student:
#    def __init__(self, name, marks):
#       self.name = name
#       self.marks = marks

#    def check_result(self):
#       if self.marks >= 40 :
#          print(f"{self.name} : {self.marks} => Pass")

#       else:
#          print(f"{self.name} : {self.marks} => Fail")

# s1 = student("A" , 75)

# s2 = student("B" , 30)      
        

# s1.check_result()
# s2.check_result()    


class ShoppingCart:
   def __init__(self, total = 0 ):
      self.total = total

   def add_item(self , price):
      self.total += price

   def remove_item(self , price):
      self.total -= price

   def show_total(self):
      print(f"Total : ₹ {self.total}")

s =ShoppingCart()
s.add_item(500)
s.add_item(300)
s.add_item(200)
s.remove_item(300)
s.show_total()
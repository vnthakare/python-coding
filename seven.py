# Encapsulation          make the things private that outside the class cant change by anyone ex. __name

# class bank:

#     def __init__(self , owner_name , acc_no , amount):
#         self.__owner_name = owner_name
#         self.__acc_no = acc_no
#         self.__balance = amount

#     def get_balance (self):
#         print(f"{self.__owner_name} your available baklance is : {self.__balance}")
#         print()

#     def credit (self , amount):
#         self.__balance += amount
#         print(f"Rs {amount} credited to your acc : {self.__acc_no}")
#         self.get_balance()
#         print()


#     def withdraw(self , amount):
#         self.__balance -= amount
#         print(f"Rs {amount} withdraw from your acc : {self.__acc_no}")
#         self.get_balance()
#         print()


# b = bank("vaishnavi" , "ABC123" , 2000)
# b.get_balance()
# b.credit(456)
# b.withdraw(500)

# #this gives error while access the personal info work due to encapsulation 
# print(b.__owner_name)    # cant access the info we use protection of data
# print(b.__balance)

# b.__balance = -20
# print(b.__balance)



# Inheritance

# class Ironman:
#     def tech(self):
#        print("Having the power of iron...")

# class thor(Ironman):
#     def godofthunder(self):
#         print("thunder strom")


# class loki(thor):
#     def muktiverse(self):
#         print("handling multiverse")

# class shaktiman(loki):
#     def garghar(self):
#         print("ghar ghar ghar gharr")

# t = shaktiman()
#                # can acess all the classes prop due to inheritance
# t.garghar()
# t.muktiverse()
# t.godofthunder()
# t.tech()



#  UPI   

class UPI :
    def payment(self):
        print("your payment is done successfully...!!")
        

class phonePay(UPI):
    def pay(self , amount):
        self.payment()
        print(f"Rs. {amount} payment is done bt phonePay")
        print()

class googlePay(UPI):
    def pay(self , amount):
        self.payment()
        print(f"Rs. {amount} payment is done bt googlePay")
        print()

p = phonePay()
p.pay(200)

g= googlePay()
g.pay(399)
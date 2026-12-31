#  OOPS methods 

#    

# class student :
#     def __init__(self , stud_name , stud_age , stud_roll_no):
#         self.name = stud_name
#         self.age = stud_age
#         self.rollno = stud_roll_no

#     def get_info(self):
#         print(f"Student name : {self.name}")
#         print(f"Student age : {self.age}")
#         print(f"Student rollno : {self.rollno}")
#         print("-----")

# s = student("vaishnavi" , 19 , 101)
# s2 = student("Arpita " , 20 ,102)
# s3 = student("Sakshi" , 20 ,103)

# s.get_info()
# s2.get_info()
# s3.get_info()

#   ****     Task     ****    

# class MyBank:
#     def __init__(self , owner_name , acc_no , Amount):
#         self.owner_name = owner_name
#         self.acc_no = acc_no
#         self.balance = Amount

#     def get_balance(self):

#         print(f"HII... {self.owner_name} your available balance is : Rs. {self.balance}")

#     def deposite_money (self , amount):

#         if amount <= 0:
#             print("Invalid Deposite amount")

#         else:
#             self.balance += amount
#             print(f" Rs. {amount} is credited to your acc : {self.acc_no}")
            
#             self.get_balance()
            
#         print("----")

#     def withdraw_money (self , amount):
    
#             if amount <= 0 :
#                  print("Invalid Amount")


#             elif amount >=10000:
#                 print(f"Fraud alert and transaction blocked")

#             elif amount > self.balance:
#                 print("Insufficient balance")


#             else:
#              self.balance -= amount
#              print(f" Rs. {amount} is debited to your acc : {self.acc_no}")
    
#              self.get_balance()
#             print("----")

   

# m = MyBank("Trump","123XXX" , 2000)
# m2 = MyBank("Modi","564XXX" , 50000)

# # m.get_balance()
# # m.deposite_money(250)
# m.withdraw_money(3000)
# m.withdraw_money(30000)
# m.withdraw_money(300)

# m.deposite_money(0)
# m.deposite_money(2506)



#    ****    Task - 2   ****    

class ATM:
    def __init__(self , card_owner  , card_pin , ATM_Balance):
        self.card_owner = card_owner
        self.card_PIN = card_pin
        self.atm_Balance = ATM_Balance
        self.attempt =0
        self.blocked = False

    def check_balance(self , entered_pin):

        if self.blocked :
            print("Account Blocked")
            return False

        if entered_pin == self.card_PIN:
            print("Correct PIN ")
            self.attempt = 0
            return True

        else :
            self.attempt += 1
            print("Incorrect PIN ")
            print("Please Try Again Later !!!")

            if self.attempt >=3 :
                self.blocked = True
                print("Acc Blocked after 3 incorrect attempts")

            return False

    def withdraw(self, amount , entered_pin):
            if self.blocked:
                print("Account Blocked")
                return

            
            if not self.check_balance(entered_pin):
                 return 
        
 
            if amount <= 0 :
                print("Invalid amount .... ")

            elif amount >= 10000 :
                print("Suspicious transaction blocked")
            

            elif amount > self.atm_Balance :
                 print("Insufficient amount .... ")

            else:
                self.atm_Balance -= amount

                print(f"{self.card_owner} your available balance is : {self.atm_Balance}")


            else :
                print("Incorrect PIN ")
            print("Please Try Again Later !!!")

a = ATM("Alex", 1234, 15000)

a.check_balance(1234)
a.withdraw(2000, 1234)
a.withdraw(500, 1111)
a.withdraw(500, 2222)
a.withdraw(500, 3333)
a.check_balance(1234)
        
# class ElectronicDevice:
#     def PowerOn(self):
#         print("Powering On")
    
# class Laptop(ElectronicDevice):
#     def code(self):
        
#         print("Code on  Laptop")
# lap1=Laptop()
# lap1.PowerOn()     
# lap1.code()      
        
# class Camera:
#     def takePhoto(self):
#         print("taking Photo")

# class Phone:
#     def makeCall(self):
#         print("Calling Someone")      
    
# class smartPhone(Camera,Phone):
#     pass
        
# phone1= smartPhone()
# phone1.makeCall()
# phone1.takePhoto()

# class Vehicle:
#     def move(self):
#         print("Moving")
# class Car(Vehicle):
#     def drive(self):
#         print("Driving a car")
# class EV(Car):
#     def charge(self):
#         print("Charging battery")       
        
# class work(EV, Car,Vehicle):
#     pass
# c1= work()    
# print(c1.move())   
# c1.charge()
# c1.drive()

# class Appliance:
#     def power_on(self):
#         print("Appliance is ON")
# class Fan(Appliance):
#     def rotate(self):
#         print("Fan rotating")
# class AC(Appliance):
#     def cool(self):
#         print("Ac Cooling")
# DC=AC()
# DC.cool()
# DC.power_on()
# a= AC()
# a.power_on()
# a.cool()

# class 
#+++++++===Encapsulation ===++++++++++++++#
# binding of data and methods into one unit(class).
# Hides internal object details using access modifiers 
# class BankAccount:
#     def __init__(self):
#         self.__balance =0
#     def deposit(self,amt):
#         self.__balance+=amt
#     def get_balance(self):
#         return self.__balance
# acc = BankAccount()
# acc.deposit(10000000)
# print(acc.get_balance())

# import math
# import random
# print(math.factorial(7))
# print(math.ceil(11.5))
# print(math.ceil(9.3))

# print(random.random())
# print(random.randint(1,1000))
# print(random.choice(['A','B','C','D','E','F','G']))

# from math import *
# print(factorial(5))
# def login(userName, password):
#     if(userName =="Ajab khan" and password=="70901"):
#         print("Login Successfull")
#     else:
#         print("Invalid username Password")

# ==========Let's partictics ============#
# Create class BankAccount class(with private balance) where each customer can deposit, withdraw, and 
# display their account details























        
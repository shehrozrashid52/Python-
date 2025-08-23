# class Student: #Class 
#     name = "Shez"
# s1 = Student() #Object 
# print(s1.name) 
# s2 = Student()
# print(s2.name)




# class student:

#     uni_name = "SSUET" #Class attribute or variable

#     def __init__(self, name, marks):
#         self.name = name #Instance attribute or variable (Object attribute)
#         self.marks = marks
#         print("Adding new Students data...")

#     def welcome(self):
#         print(f"Welcome {self.name} to {self.uni_name}")

#     def get_marks(self):
#         return self.marks

# s1 = student("Shez", 98)
# print(s1.name, s1.marks)

# s2 = student("Wahab", 79)
# print(s2.name, s2.marks) 

# s3 = student("Ayan", 84)
# print(s3.name, s3.marks)

# print(s2.uni_name)
# print ("University name: " , student.uni_name) #Accessing class attribute

# s1.welcome()
# print (s1.get_marks())
# print ("All Students data added successfully...") 


# class Student:
#     uni_name = "SSUET"
#     def __init__ (self, name, marks):
#         self.name = name
#         self.marks = marks

#     @staticmethod #decorator
#     def hello():
#         print("Hello")
    
#     def avg(self):
#         sum = 0
#         for i in self.marks:
#             sum += i
#         print("HI! ", self.name, " your average is: ", sum/len(self.marks), "out of 100 at ", self.uni_name)

# s1 = Student("Shez", [90, 80, 70])
# s2 = Student("Wahab", [90, 80, 70])
# s3 = Student("Ayan", [90, 80, 70])

# s1.avg()
# s2.avg()
# s3.avg()
# s1.hello()

#          Abstraction

# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False
#     def start(self):
#         self.acc = True
#         self.clutch = True
#         print("Car started..")
#     def stop(self):
#         self.acc = False
#         self.clutch = False
#         print("Car stopped..")

# car1 = Car()
# car1.start()
# car1.stop()

# class Bank:
#     def __init__(self, acc, bal):
#         self.account = acc
#         self.balance = bal

#     def deposit(self, amount):
#             self.balance += amount
#             print("Deposited: ", amount, " New balance: ", self.balance,"\nAccount: " , self.account)

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient balance")
#         else:
#             self.balance -= amount
#             print("Withdrawn: ", amount, " New balance: ", self.balance ,"\nAccount: " , self.account)

#     def check_balance(self):
#         print("Your balance is: ", self.balance,"\nAccount: " , self.account)

# acc1 = Bank(111, 10000)
# print (acc1)
# acc1.deposit(10000)
# acc1.withdraw(5000)
# acc1.check_balance()
# acc1.withdraw(800000)

# class Bank:
#     def __init__(self, acc, bal):
#         self.account = acc
#         self.balance = bal

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount, "\nNew balance:", self.balance, "\nAccount:", self.account)

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient balance")
#         else:
#             self.balance -= amount
#             print("Withdrawn:", amount, "\nNew balance:", self.balance, "\nAccount:", self.account)

#     def check_balance(self):
#         print("Your balance is:", self.balance, "\nAccount:", self.account)


# # Example usage
# acc1 = Bank(111, 10000)
# acc1.deposit(10000)
# acc1.withdraw(5000)
# acc1.check_balance()

#private:

# class person:
#     __name = "anonymous"
#     def __hello(self):
#         print ("Hello Person!")
#     def Welcome(self):
#         self.__hello()

# p1 = person()
# print(p1.Welcome())

# INHERITENCE (Single Inheritence)

# class Car:
#     color = "Black"
#     @staticmethod
#     def start():
#         print ("Car Started")
#     @staticmethod
#     def stop():
#         print ("Car Stopped")
# class Toyota(Car):
#     def __init__(self,name):
#         self.name = name
# car1 = Toyota("Grandi")
# car2 = Toyota("Fortuner")
# print (car1.start())
# print (car1.name)
# print(car1.color)
# print (car1.stop())
# print (car2.start())
# print (car2.name)
# print(car2.color)
# print (car2.stop())

# INHERITENCE (Multiple Inheritence)

# class A:
#     varA = "Welcome to class A"
# class B:
#     varB = "Welcome to class B"
# class C(A,B):
#     varC = "Welcome to class C"
# C1 =  C()
# print (C1.varA)
# print (C1.varB)
# print (C1.varC)

# Super Method() 

# class Car:
#     def __init__(self, type):
#         self.type = type
#     @staticmethod
#     def start():
#         print ("Car Started")
#     @staticmethod
#     def stop():
#         print ("Car Stopped")
# class Toyota(Car):
#     def __init__(self,name,type):
#         super().__init__(type)
#         self.name = name
#         super().start()

# car1 = Toyota( "Prius", "Electric")
# print (car1.type)   

#Class Method @classmethod

# class Person:
#     name = "Anonymous"
#     @classmethod
#     def changeName(cls,name):
#         cls.name = name
# P1 = Person()
# P1.changeName("Shez")
# print(P1.name)
# print(Person.name)

# Property Method @Property

# class Student:
#     def __init__(self,phy,chem,maths):
#         self.phy = phy
#         self.chem = chem
#         self.maths = maths

#     @property
#     def calper(self):
#         return str((self.phy + self.maths + self.chem)/3)+ " %"
    
# stu1 = Student(98,89,59)
# print(stu1.calper)
# stu1.chem = 74
# print(stu1.calper)

# Polymorphism (__add__ [Dunder Function])

# class Complex:
#     def __init__(self,real,img):
#          self.real = real
#          self.img = img
#     def Shownum(self):
#          print(self.real, "i +", self.img, "j")
#     def __add__ (self,num2):
#          newReal = self.real + num2.real
#          newImg = self.img + num2.img
#          return Complex(newReal,newImg)
#     def __sub__ (self,num2):
#          newReal = self.real - num2.real
#          newImg = self.img - num2.img
#          return Complex(newReal,newImg)

# num1 = Complex(1,2)
# num1.Shownum()
# num2 = Complex(3,3)
# num2.Shownum()
# num3 = num1 - num2
# num3.Shownum()
# num3 = num1 + num2
# num3.Shownum()

# Practice Questions:

# class circle:
#     def __init__(self, radius):
#         self.radius = radius
#     def area(self):
#         return  3.142 * self.radius ** 2
#     def perimeter(self):
#         return 2 * 3.142 * self.radius
# C1 = circle(21)
# print (C1.area())
# print (C1.perimeter())

# class Employee:
#     def __init__(self, role, department, salary):
#         self.role = role
#         self.department = department
#         self.salary = salary
#     def show_details(self):
#         print ("Role: ", self.role)
#         print("Department: ", self.department)
#         print ("Salary: ", self.salary)
# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "AI","90,000")
#     def show(self):
#         print("Name: ",self.name)
#         print("Age: ", self.age)

# E1 = Engineer("Shez", 19)
# E1.show()
# E1.show_details()

class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price
    def __gt__(self, ord2):
        return self.price > ord2.price

ord1 = Order("Pizza" , 1000)
ord2 = Order("Tea", 200)
print (ord1>ord2)
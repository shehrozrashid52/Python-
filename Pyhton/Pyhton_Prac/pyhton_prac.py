# str = "Shez"
# str2 = "Rashid"
# fstr = str + " " + str2  
# print (len(str))
# print (len(str2))
# print (len(fstr))
# print (fstr)
# print (fstr[-1:-5])
# str = "i am a coder"
# print (str.endswith( "app"))
# str = (str.capitalize())
# print (str) 
# print (str.replace("i", "They are"))
# str = "everything is possilbe is"
# print (str.replace("everything","Nothing"))
# print (str.find("is"))
# print (str.count("s"))
# str = input ("Write name: ")
# print (str)
# print ("Length = ", len(str))
# occ = input("Enter a sentence $: " )
# print (occ, "\n" , occ.count("$"))
# marks = int(input ("enter your marks: "))
# print (marks)
# if (marks >= 90 and marks <= 100):
#     print ("A grade: ")
# elif (marks >= 80 and marks <= 89):
#     print ("B grade")
# elif (marks >= 70 and marks <= 79):
#     print ("C grade")
# elif (marks >= 60 and marks <= 69):
#     print ("D grade")
# else:
#     print ("Failed")

# num =  int(input ("Enter a number: "))
# if (num % 2 == 0):
#     print ("Even number")
# else:
#     print ("Odd number")

# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter a number: "))
# num3 = int(input("Enter a number: "))
# num4 = int(input("Enter a number: "))
# if (num1 > num2 and num1 > num3 and num1 > num4) :
#     print (num1, "is the largest number")
# elif (num2 > num1 and num2 > num3 and num2 > num4):
#     print (num2, "is the largest number")
# elif(num3 > num1 and num3 > num2 and num3 > num4):
#     print (num3, "is the largest number")
# else:
#     print (num4, "is the largest number")

# x = int (input("Enter a number: "))
# if (x % 7 == 0):
#     print ("Number is divisible by 7")
# else:
#     print ("Number is not divisible by 7")
#     print ("Thank you")

# marks = [98.3, 80.1, 76.78, 99.0, 55.5]
# print (marks)
# print (marks [3])
# marks[2] = 40.1
# print (marks)
# print (marks [2])

# student1 = ["Shez", 90.2, 20, "Karachi" ]
# print(student1)
# print (student1[0])
# student1[1] = 24.5 
# print (student1)
# print ((student1[1] / 25) * 100) 

# list = [90,22,80,80]
# print (list)
# list.append(60)
# print (list)
# list.sort()
# print (list)
# list.sort(reverse= True)
# print (list) 
# list.insert (2, 75)
# list.insert(1,1)
# print (list)  
# list.remove(1)
# list.pop(1)
# print(list)

# list = []
# list.append(input( "Enter a movie name: "))
# list.append(input ("Enter a movie name: "))
# list.append(input ("Enter a movie name: "))
# print (list) 

# list1 = [1,2,3,2,1]
# list2 = [1,2,3,4,5]
# copy_list1 = list1.copy()
# copy_list1.reverse()
# copy_list2 = list2.copy()
# list2.reverse()
# if (list1 == copy_list1):
#     print("Palindrome")
# else:
#     print("Not a palindrome")
# if (list2 == copy_list2):
#     print("Palindrome")
# else:
#     print("Not a palindrome"

# grade = ["C","A", "A","B", "D", "A", "B"]
# print(grade.count("A"))
# grade.sort()
# print (grade)
# grade.sort(reverse = True)
# print (grade) 



# Sets and Dictionary

# info = {
#     "name": "John",
#     "age": 30,
#     "city": "New York",
#     "country": "USA",
#     "Profession": "Software Engineer",
#     "Marks": [90, 80, 70, 60, 50],
#     "Skills": ("Pyhton", "Java", "C++")
# }
# print (info)

# student = {
#     "name": "John",
#     "Subject": {
#         "Math": 90,
#         "Science": 80,
#         "English": 70,
#         "History": 60
#     }
# }
# print(student)
# print(student["Subject"])
# print(student["Subject"]["Math"])
# print (list(student.keys()))
# print (len(student))
# print (type(student))
# new_dict ={"name": "Shehroz", "Age": 19 }
# student.update(new_dict)
# print(student)

#SETS
# set = {1, 2, 3, 4, 5, 6,6, 7,3,4,2,1}
# print(set)
# set.add(60)
# set.add((3,6,9,8,7,"Shez"))
# print (set)
# set.remove (6)
# set.remove(60)
# print (set)
# print(len(set))
# print(set.pop())
# print(set.pop())
# print(set.pop())

# set1 = {1,2,3,4}
# set2 = {3,4,5,6}
# print(set1.union(set2)) 
# print(set1.intersection(set2))

#Practice

# dict = {
#     "Table" : "BED",
#     "Figures" : ["large", "small"] ,
#     "Cat": "A small animal"
# }
# print (dict)

# cl= {"Python", "Java","C++", "Python", "Js", "Java","Python", "Java", "C++" , "C" }
# print(type(cl))
# print (len(cl))
# print(cl)

# marks = {}
# phy =  int (input ("Enter your physics marks:"))
# marks.update({"Physics": phy })
# chem = int (input ("Enter your chemistry marks:"))
# marks.update ({"Chemistry" : chem})
# math = int (input ("Enter your math marks:"))
# marks.update ({"Math" : math})
# print (marks)

# val ={9 , ("value",9.0)}
# print (val) 

# LOOPS 
# i = 1
# while ( i <= 100):
#     print(i)
#     i += 1

# i =  100
# while (i >= 1):
#     print(i)
# #     i -= 1

# n = int(input("Enter the num: "))
# i = 1
# while (i <= 10):
#     print (n, " x ", i , " = ", n * i)
#     i += 1

# list = [1,4,9,16,87,96,87,63,25]
# indx = 0 
# while (indx < len(list)):
#     print (list[indx])
#     indx += 1

# heros = ["Thor", "Iron Man", "Captain America", "Black Widow", "Hulk"]
# len = len(heros) 
# while (len > 0):
#     print (heros[len - 1])
#     len -= 1

# o = int (input ("Enter the number: "))
# tup = (1,6,9,7,3,6,4,2,55,99, 100,81)
# i = 0
# while (i < len(tup)):
#     if (tup[i] == o):
#         print ("Number found at index: ", i)
#         break
#     else:
#         print ("Finding...")
#     i += 1

# i = 1
# while i <= 10:
#     if (i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1

#For Loop
# veg = ["Potato", "Tomato", "Cucumber", "Carrot", "Broccoli"]
# for i in veg:
#     print (i)

# n = (6,4,9,2,4,7,3)
# for i in n:
#     print (i)

# num = [1,4,9,16,25,3649,64,81,100]
# for i in num:
#     print (i)

# x = int (input ("Enter the number: "))
# indx = 0
# num = (1,4,9,16,25,36,64,81,100)
# for i in num:
#     if (i ==x ):
#         print ("Number found: ",  i, indx)
#         break
#     indx += 1
# else:
#     print ("Not found")

# for i in range(10,20,2):
#     print (i)

# x = int (input("Enter num: "))
# for i in range (1,11):
#     print (x ," x", i, " = ", x*i)

# n = 5
# sum = 0
# for i in range(1 , n+1):
#     sum += i
# print (sum)

# n = int(input("Enter the number: "))
# i = 0
# sum = 0
# while (i <= n):
#     sum += i
#     i += 1
# print (sum)

# n = int (input ("Enter a number: "))
# fac = 1
# i = 1
# for i in range(1 , n+1):
#     fac *= i
#     i += 1
# print ("Factorial: ", fac )

# Funtions

# def cal_sum(a, b):
#     sum = a + b
#     print (sum)
#     return sum
# s = int (input ("Enter the first number: "))
# t = int (input ("Enter the second number: "))
# cal_sum (s,t)

# def avg (a,b,c):
#     av = (a +b+c)/3
#     return av
# num1 = int (input ("Enter num1: "))
# num2 = int (input ("Enter num2: "))
# num3 = int (input ("Enter num3: "))

# print (avg(num1,num2,num3))

# def cal_len(a):
#     return len(a)
# list = [2,3,4,5,6,7,3,1]
# print (cal_len(list))

# def pri_ele(list):
#     for items in list:
#         print(items, end = " ")

# heros = ["Spiderman", "Batman", "Ironman", "Superman"]
# pri_ele(heros)  # Output: Spiderman Batman Ironman Superman
# food = ["Pizza", "Burger", "Fries", "Soda"]
# pri_ele(food)  # Output: Pizza Burger Fries Soda

# def fac(n):
#     fact = 1
#     if n == 0:
#         return 1
#     else:
#         for i in range(1 , n+1):
#             fact *= i
#     return fact
# num = int (input ("Enter a number: "))
# print (fac (num))

# def cer(n):
#     return n * 282.25
# amount =  int (input("write amount in $: "))
# print (cer(amount)) 

# def check(num):
#     if (num % 2 ==0):
#         print (num, " = Even")
#     else:
#         print(num, " = Odd")
# n = int (input("Enter the number: "))
# check(n)

# Recursion

# def rec(n):
#     if n == 0:
#         return
#     print (n)
#     rec (n - 1)
# num = int(input ("Enter a number: "))
# rec(num)  

# def fac (n):
#     if (n == 0 or n == 1 ):
#         return 1
#     else:
#         return fac(n-1) * n
# num = int (input ("Enter the number: "))
# print (fac(num))

# def sum_nat(n):
#     if (n == 0):
#         return 0
#     else:
#         return n + sum_nat(n -1)
# num = int (input("Enter number: "))
# print (sum_nat(num))

# def read(list, idx = 0 ):
#     if (idx == len(list)):
#         return 
#     print (list[idx])
#     read(list, idx + 1)
# list = [1, 2, 3, 4, 5]
# print(read(list))  

# f = open("data.txt", "r")
# data =  f.read()
# print (data)
# print (type(data))
# f.close

# f = open ("data.txt","r")
# l1 = f.readline()
# print (l1)
# l2 = f.readline()
# print (l2)
# l3 = f.readline()
# print (l3)
# l4 = f.readline ()
# print(l4)
# f.close

# f = open("data.txt", "a") # "w" fot overwrite, "a" for append
# f.write("\n I have learnt Pyhton")
# f.close 

# with open ("data.txt", "a") as f:
#     data = f.write("Hello, world!")

# with open ("data.txt","w") as f:
#     f.write("New Data")

# import os
# os.remove("data.txt")

# with open("practice.txt", "w") as f:
#     f.write("Hi! everyone \nWe are learning File I/O \nusing Java \nI like programming in Java" )

# with open("practice.txt", "r") as f:
#     data = f.read()
# print(data)
# new_data = data.replace("Java", "Pyhton")
# print (new_data)
# with open ("practice.txt", "w") as f:
#     f.write(new_data)

# word = "HI!"
# with open("practice.txt", "r") as f:
#     data = f.read()
#     if (data.find(word) != -1):
#         print ("Found")
#     else:
#         print ("Not found")

# def find_line():
#     word = "learning"
#     data = True
#     line = 1
#     with open("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print (line)
#                 return
#             line += 1
#     return -1
# find_line()            

# with open("practice.txt", "w") as f:
#     f.write("1,2,4,5,6,7,8,9,0,2,1,2,34,45")

# with open("practice.txt", "r") as f:
#     data = f.read()
#     print(data)
#     num =""
#     for i in range(len(data)):
#         if data[i] == ",":
#             print (int (num))
#             num = ""
#         else:
#             num += data[i]

Even_count=0
Odd_count=0
with open ("practice.txt", "r") as f:
    data = f.read()
    print (data)
    num = data.split(",")
    for val in num:
        if (int(val)%2 ==0):
            Even_count += 1
        else:
            Odd_count += 1
print("Even Coun: ", Even_count)
print ("Odd Coun: ", Odd_count)
#1 # positive negative or zero
# num = int(input("Enter a number: "))
# if num > 0:
#     print("positive number")
# elif num < 0:
#     print("negative number")
# else:
#     print("zero")


# 2# Smallest Among three numbers
# a= int(input("Enter first number:"))
# b= int(input("Enter second number:"))
# c= int(input("Enter third number:"))

# if a<b and a<c:
#     print ("A is smallest")
# elif b<a and b<c:
#     print ("B is smallest")
# else:
#     print ("C is smallest")


#3 # Divisible by 7
# num = int(input("Enter a number: "))
# if num % 7 == 0:
#     print("The number is divisible by 7")
# else:
#     print("The number is not divisible by 7")

#4 # Eligible for voting
# age = int(input("Enter age:"))
# if age >= 18:
#     print("Eligible for voting")
# else:
#     print("Not eligible for voting")


# 5#Two digit number
# num = int(input("Enter a number: "))
# if 10 <= abs(num) <= 99:
#     print("Two-digit number")
# else:
#     print("Not a two-digit number")


#6 #Largest Among two numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# if a > b:
#     print("A is largest")
# elif b>a:
#     print("B is largest")
# else:
#     print("Both numbers are equal")



#7 # Even or odd
# num = int (input("Enter a number:"))
# if num %2 == 0:
#     print ("Even number")
# else:
#     print (" odd number")


#8 # Check or fail
# marks = int(input("Enter marks:"))
# if marks >=35:
#     print("pass")
# else:
#     print("fail")



# 9#Leap year
# year = int(input("Enter year: "))
# if year % 400 == 0 or (year % 4 == 0 and year % 100 !=0):
#     print("Leap year")
# else:
#     print("Not a leap year")


# 10#Electricity Bill
# units = int(input("Enter units: "))
# if units <= 100:
#     bill = units * 2
# elif units <= 200:
#     bill = 100 * 2 + (units - 100) * 4
# else:
#     bill = 100 * 2 + 100 * 4 + (units - 200) * 6
# print("Electricity bill:", bill)


# 11#print Number 1 to 20
# for i in range (1, 21):
#     print (i)


#12 #Even Number 1 to 20
# for i in range (1, 21):
#     if i % 2 == 0:
#      print (i)


#13 #Odd Number 1 to 20
# for i in range (1, 21):
#     if i % 2 != 0:
#         print(i)

#14 #Sum of Numbers 1 to 10
# total = 0
# for i in range (1, 11):
#     total = total + i
#     print("sum:" , total)


# 15# Multiplication Table
# num = int(input("Enter a number:"))
# for i in range (1, 11):
#     print(num, "x", i, "=", num * i)


# 16#count Number Divisible by 5
# count = 0
# for i in range(1, 51):
#     if i % 5 == 0:
#         count = count + 1
#         print (" count:", count )


#17 #Sum of Even Number 1 to 20
# total = 0
# for i in range (1, 21):
#     if i % 2 == 0:
#         total = total + i
#         print("sum:", total)


# 18 #Sum of Odd Number 1 to 20
# for i in range (20, 0, -1):
#     print (i)

#19 # Factorial of a Number
# num = int(input("Enter a number: "))
# fact =1
# for i in range(1, num + 1):
#         fact = fact * i
# print("Factorial:", fact)


#20 # Count Number Divisible by 3
# count = 0
# for i in range (1, 51):
#     if i % 3 == 0:
#         count = count + 1
#         print ("count:", count)


#21 # Print positive number for list
# numbers = [10, -5, 20, -8, 30]
# for i in numbers :
#     if i > 0:
#         print (i)

# #22 Largest Number from List
# numbers = [12, 45, 23, 67, 34]

# largest = numbers[0]

# for i in numbers:
#     if i > largest:
#         largest = i

# print("Largest:", largest)


# #23. Count Even and Odd Numbers
# numbers = [10, 15, 20, 25, 30, 35]

# even = 0
# odd = 0

# for i in numbers:
#     if i % 2 == 0:
#         even = even + 1
#     else:
#         odd = odd + 1

# print("Even count:", even)
# print("Odd count:", odd)


# #24. Divisible by Both 3 and 5
# for i in range(1, 101):
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)


# #25. Sum of Numbers Divisible by 4
# total = 0

# for i in range(1, 51):
#     if i % 4 == 0:
#         total = total + i

# print("Total:", total)


# #26. Grades of 5 Students
# for i in range(1, 6):
#     marks = int(input("Enter marks: "))

#     if marks >= 75:
#         print("Grade A")
#     elif marks >= 60:
#         print("Grade B")
#     elif marks >= 35:
#         print("Grade C")
#     else:
#         print("Fail")


# #27. Count Positive, Negative and Zero
# numbers = [10, -5, 0, 20, -8, 0, 15]

# positive = 0
# negative = 0
# zero = 0

# for i in numbers:
#     if i > 0:
#         positive = positive + 1
#     elif i < 0:
#         negative = negative + 1
#     else:
#         zero = zero + 1

# print("Positive:", positive)
# print("Negative:", negative)
# print("Zero:", zero)


# #28. Numbers Greater Than 25
# numbers = [10, 30, 45, 20, 60, 15]

# for i in numbers:
#     if i > 25:
#         print(i)



# #29. Smallest Number from List
# numbers = [45, 12, 67, 23, 8, 34]

# smallest = numbers[0]

# for i in numbers:
#     if i < smallest:
#         smallest = i

# print("Smallest:", smallest)


#30. Even and Greater Than 10
numbers = [5, 12, 15, 20, 25, 30, 8]

total = 0

for i in numbers:
    if i % 2 == 0 and i > 10:
        total = total + i

print("Total:", total)
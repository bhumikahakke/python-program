#FUNCTIONS
# #1 Even or odd
# def even_or_odd(n):
#     if n % 2 == 0:
#         return f"{n} is even"
#     else:
#         return f"{n} is odd"
# result = even_or_odd(10)
# print(result) 


#2 # Positivr or Negative
# def positiveOrnegative(n):
#     if n> 0:
#         return f"{n} is positive"
#     elif n < 0:
#         return f"{n} is negative"
#     else:
#         return f"{n} is zero"
# print(positiveOrnegative(10))


#3 # Largest of Two numbers
# def largest(a,b):
#     if a > b:
#         return f"{a} is greater"
#     else:
#         return f"{b} is greater"
# print(largest(20,30))    


# #4 Find square
# def square(n):
#     return n*n
# print(square(5))


# #5 Find cube
# def cube(n):
#     return n*n*n
# print(cube(5))


# #6 check divisible by 5
# def divisible(n):
#     if n % 5 == 0:
#         return f"{n} is divisible by 5"
#     else:
#         return f"{n} is not divisible by 5"
# print(divisible(25))    


# #7 Find sum of two numbers
# def add(a,b):
#     return a+b
# print(add(10,20))


# #8 Find factorial
# def factorial(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact = fact * i
#     return fact
# print(factorial(5))    



# #9 check voting eligibility
# def voting(age):
#     if age >=18:
#         return "Eligible for voting "
#     else:
#         return " Not eligible for voting"
# print(voting(20))    



# #10 find area of rectangle
# def area (l,b):
#     return l*b
# print(area(10,5))


#CONDITIONAL STATEMENT
# #11 Largest of three numbers
# a = 10
# b = 20
# c = 30

# if a > b and a > c:
#     print(f"{a} is grater")
# elif b > c:
#     print(f"{b} is graeter")
# else:
#     print(f"{c} is greater")


# #12 check leap year
# year = 2024
# if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
#        print("Leap year")
# else:
#       print("Not leap year")   


# #13 Pass or Fail
# marks = 75
# if marks >= 35:
#     print("you are pass")
# else:
#     print("you are fail")


# #14 Vowel or consonant
# ch = 'a'
# if ch in 'aeiou':
#     print("vowel")
# else:
#     print("consonsnt")


# #15 check zero or non zero
# n = 0 
# if n == 0:
#     print("Number is zero")
# else:
#     print("Number is non zero")
    

# # 16 Divisible by 3
# n = 15 
# if n % 3 == 0:
#     print("Divisible by 3")
# else:
#     print("Not divisible by 3")


# # 17 check age category
# age = 15
# if age >=18:
#     print("Adult")
# else:
#     print("Minor")


# #18 check grade
# marks =85

# if marks >= 90:
#     print("A Grade")
# elif marks >=75:
#     print("B Grade")
# elif marks >=65:
#     print("C Grade")
# else:
#     print("Fail") 


# # 19 check divisible by 2 and 3
# n = 12 
# if n % 2 == 0 and n % 3 == 0:
#     print("Divisible by 2 and 3")
# else:
#     print("Not divisible")


# #20 check Temperature
# temp = 35 

# if temp >30:
#     print("Hot")
# elif temp < 20:
#     print("Cold")
# else:
#     print("Normal")


#LOOPS 
# #21 Print 1 to 10
# for i in range (1,11):
#     print(i)


# #22 Print Even Numbers
# for i in range(2, 21, 2):
#     print(i)


# 23# print odd numbers
# for i in range(1, 21, 2):
#     print(i)


# #24 Sum of 1 to 10 
# sum = 0

# for i in range(1, 11):
#     sum = sum + i

# print(sum)


# #25 Multiplication table
# n = 5
# for i in range(1, 11):
#     print(f"{n} x {i} = {n*i}")


# #26 Reverse counting 
# for i in range(10, 0, -1):
#     print(i)


# #27 Factorial using while loop
# n = 5 
# fact = 1
# while n > 0:
#     fact = fact * n 
#     n = n - 1
# print(fact)


# #28 Sum of even numbers
# sum = 0
# for i in range(2, 21, 2):
#     sum = sum + i
# print(sum)
 

# #29 Print star pattern 
# for i in range(1, 6):
#     print("*" * i)


# 30 Print number in reverse
i = 10 
while i >= 1:
    print(i)
    i = i - 1
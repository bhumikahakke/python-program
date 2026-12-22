# 1 # find the highest number in a list
# num=[20,40,70,100,50,80,90,60,33,75,45,]
# n=len(num)
# max=num[0]
# for i in range(n):
#     for j in range(n-1):
#         if num[j]>max:
#             max=num[j]
#             print(max)


# #2. Find the smallest number in a list
# num=[20,40,5,69,3,92,84,94,100,4,9]
# n=len(num)
# min=num[0]
# for i in range(n):
#     for j in range(n-1):
#         if num[j]<min:
#             min=num[j]
# print(min)



# 3.# Find all even number 
# num=[2,4,3,5,8,9,3,7,11,17]
# n=len(num)
# for i in range(n):
#     if num[i]%2==0:
#         print(num[i],"it is a even")


# 4 # Find all odd numbers
# num=[2,4,3,5,8,9,3,7,11,17]
# n=len(num)
# for i in range(n):
#     if num[i]%2!=0:
#         print(num[i],"it is a odd")


# 5 #Count even numbers        
# num=[2,4,3,5,8,9,3,7,11,17]
# even=0
# for i in range(len(num)):
#     if num[i]%2==0:
#         even+=1
# print(even)


# 6 #Count odd numbers
# num=[2,4,3,5,8,9,3,7,11,17]
# odd=0
# for i in range(len(num)):
#     if num[i]%2!=0:
#         odd+=1
# print(odd)

# #7  Find the sum of all elements
# num=[10,20,30,40,50]
# sum=0
# for i in range(len(num)):
#     sum+=num[i]
# print(sum)

# #8. Find the average of elements
# num=[10,20,30,40,50]
# sum=0
# for i in range(len(num)):
#     sum+=num[i]
# avg=sum/len(num)
# print(avg)


# #9. Find all positive numbers
# num=[-5,10,-3,20,0,30]
# for i in range(len(num)):
#     if num[i]>0:
#         print(num[i])


# #10. Find all negative numbers
# num=[-5,10,-3,20,0,30]
# for i in range(len(num)):
#     if num[i]<0:
#         print(num[i])

# #11. Count zero numbers
# num=[0,10,20,0,30,0,40]
# count=0
# for i in range(len(num)):
#     if num[i]==0:
#         count+=1
# print(count)


# #12. Search a number in a list
# num=[10,20,30,40,50]
# search=30
# found=0
# for i in range(len(num)):
#     if num[i]==search:
#         found=1
# if found==1:
#     print("Number found")
# else:
#     print("Number not found")



# #13. Count numbers greater than 50
# num=[20,60,80,30,90,10]
# count=0
# for i in range(len(num)):
#     if num[i]>50:
#         count+=1
# print(count)


# #14. Print numbers divisible by 5
# num=[10,12,15,22,25,30,33]
# for i in range(len(num)):
#     if num[i]%5==0:
#         print(num[i])


# #15. Print numbers divisible by 3
# num=[9,12,14,18,20,21,25]
# for i in range(len(num)):
#     if num[i]%3==0:
#         print(num[i])


# #16. Print square of each number
# num=[2,3,4,5,6]
# for i in range(len(num)):
#     print(num[i]*num[i])


# # #17. Print cube of each number
# num=[2,3,4,5,6]
# for i in range(len(num)):
#     print(num[i]*num[i]*num[i])


# #18. Find the first element
# num=[10,20,30,40,50]
# print(num[0])


# #19. Find the last element
# num=[10,20,30,40,50]
# n=len(num)
# print(num[n-1])


# #20. Print list in reverse order
# num=[10,20,30,40,50]
# for i in range(len(num)-1, -1, -1):
#     print(num[i])

# #21. Find the second highest number
# num=[10,40,20,60,30,50]
# max=num[0]
# second=num[0]
# for i in range(len(num)):
#     if num[i]>max:
#         second=max
#         max=num[i]
#     elif num[i]>second and num[i]!=max:
#         second=num[i]
# print(second)


# #22. Find the second smallest number
# num=[10,40,20,60,30,50]
# min=num[0]
# second=num[0]
# for i in range(len(num)):
#     if num[i]<min:
#         second=min
#         min=num[i]
#     elif num[i]<second and num[i]!=min:
#         second=num[i]
# print(second)


# #23. Count numbers less than 20
# num=[10,30,15,40,5,25]
# count=0
# for i in range(len(num)):
#     if num[i]<20:
#         count+=1
# print(count)



# #24 Find the frequency of a number
# num=[10,20,30,20,40,20,50]
# search=20
# count=0
# for i in range(len(num)):
#     if num[i]==search:
#         count+=1
# print(count)


# #25. Print common elements in two lists
# a=[10,20,30,40]
# b=[20,40,50,60]
# for i in range(len(a)):
#     for j in range(len(b)):
#         if a[i]==b[j]:
#             print(a[i])


# #26. Merge two lists
# a=[10,20,30]
# b=[40,50,60]
# c=[]
# for i in range(len(a)):
#     c.append(a[i])
# for j in range(len(b)):
#     c.append(b[j])
# print(c)


# #27. Remove duplicate elements
# num=[10,20,10,30,20,40]
# new=[]
# for i in range(len(num)):
#     if num[i] not in new:
#         new.append(num[i])
# print(new)


# #28. Sort list in ascending order
# num=[40,10,30,20,50]
# n=len(num)
# for i in range(n):
#     for j in range(n-1):
#         if num[j]>num[j+1]:
#             temp=num[j]
#             num[j]=num[j+1]
#             num[j+1]=temp
# print(num)


# #29. Sort list in descending order
# num=[40,10,30,20,50]
# n=len(num)
# for i in range(n):
#     for j in range(n-1):
#         if num[j]<num[j+1]:
#             temp=num[j]
#             num[j]=num[j+1]
#             num[j+1]=temp
# print(num)


#30. Find prime numbers in a list
num=[2,3,4,5,7,9,11,15,17]
for i in range(len(num)):
    count=0
    if num[i]>1:
        for j in range(1,num[i]+1):
            if num[i]%j==0:
                count+=1
        if count==2:
            print(num[i])
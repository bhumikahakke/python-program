# #1 Right Angled Triangle pattern
# n=5
# for r in range(n):
#     for c in range(r+1):
#         print("*", end=" ")
#     print()

# #2 Equilateral triangle pattern
# n=5
# for r in range(n):
#     for c in range(n-r-1):
#         print(" ", end=" ")
#     for c in range(2*r+1):
#         print("*", end=" ")
#     print()


# #3 Hollow equilateral triangle pattern
# n=5
# for r in range(n):
#     for s in range(n-r-1):
#         print(" ", end=" ")
#     for c in range(2*r+1):
#         if c==0 or c==2*r or r==n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


#4 Number triangle pattern
n=5
for r in range(n):
    for c in range(r+1):
        print(c+1, end=" ")
    print()
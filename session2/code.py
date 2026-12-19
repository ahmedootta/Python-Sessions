# x = [6, 5, 4, 3, 1, 2]
# un_sorted_list = [6, 3, 9, 1, 0]
# Selection Sort:
# - loop over all and get smallest one and put it at the right place
# sorted_list = [3, 6, 1, 0, 9]
# Bubble_sort:
# - loop over all list numbers and make that:
# 1- look at adjacent number, if bigger --> pass else: swap

# x = 20
# x = locker number 139886302039600 carry 20 inside it

# x = [2, 4, 6, 8, 10] # 5
# duplicates = [2, 3, 3, 2, 4, 11, 4, 7, 9, 4, 8, 3] #12

# x_length = len(x) # 5
# duplicates_len = len(duplicates) #12


# for x_num in x: #5
#     count = 0
#     #xnum = 2
#     for duplicate_num in duplicates: #12
#         if x_num == duplicate_num:
#             count += 1
#     print(f"I am a {x_num} and I repeated {count} times")        
#--------------------------------------------------

#####
#####
#####
#####
#####

# 1
## 2
### 3
#### 4
##### 5

# n = 5
# for i in range(n):
#     for j in range(n-i, 0, -1):
#         print(" ", end="")
#     for k in range(i+1):
#         print("#", end="")
#     print("")

# n = 9
# for i in range(n):
#     for j in range(0, i+1):
#         print("#", end="")
#     print()    

# outer as a number of rows
# 2 inner loops to draw every single line (spaces, hashes)
# space loop start from maximum to minimum and hashes makes the opposite 

# n = 9
# for i in range(9): # i = 2
#     # space loop
#     for j in range(n, i+1, -1): #6
#         print(" ", end="")
#     # hashes loop
#     for k in range(0, i+1): #3
#         print("#", end="")  
#     print()

# x = 1000 
# print(id(x))
# print(type(x))
# x =+ 10
# print(id(x))

# y = "Ahmed"
# print(type(y))
# answer = False
# print(type(answer))



# count = 1
# while count<=7:
#     print("hi")
#     count+=1
# print(count)
# print("loop ended")


# TO PRINT 1 TO 100
# i = 1
# while i<=100:
#     print(i)
#     i+=1


# TO PRINT 100 TO 1
# i= 100
# while i>=1:
#     print(i)
#     i-=1

# print the multiplication table of a n number
# n=int(input("enter number:"))
# i = 1
# while i<=10:
#     print(n*i)
#     i+=1

# to print given no. [1,4,9,16,.......] in loop
# num =[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while idx<len(num):
#     print(num[idx])
#     idx+=1
    
# num =[1,4,9,16,25,36,49,64,81,100]
# x = 36
# i=0
# while i < len(num):
#     if(num[i]==x):
#         print("FOUND:",i)
#     i+=1


#    BREAK & CONTINUE
# i = 1
# while i<=5:
#     print(i)
#     if(i==3):
#         break
#     i+=1

# i = 0
# while i<=6:
#     if(i==3):
#         i+=1
#         continue
#     print(i)
#     i+=1
    
# i=1
# while i<=10:
#     if(i%2==0):
#         i+=1
#         continue
#     print(i)
#     i+=1

# i=1
# while i<=10:
#     if(i%2!=0):
#         i+=1
#         continue
#     print(i)
#     i+=1


# FOR LOOP
# nums=[1,2,3,4,5,6]
# for val in nums:
#     print(val)

# str="sbdnkvbsvsnm"
# for char in str:
#     print(char)
# else:
#     print("End")

# nums=(1,2,3,4,5,6,7,8)
# for el in nums:
#     print(el)

# nums=(1,2,3,4,5,6,7,8,5)
# x=5
# idx=0
# for el in nums:
#     if(el==x):
#         print("number found at idx",idx)
#         break
#     idx +=1
#     print(el)


# RANGE
# seq = range(1,6)
# for i in seq:
#     print(i)

# for i in range(10):
#     print(i)

# for i in range(2,10,3):
#      print(i)

# for i in range(10,0,-1):
#      print(i)

# print num 1 to 100
# for i in range(1,101):
#     print(i)

# table
# n = int(input("enter num"))
# for i in range(1,11):
#     print(n*i)

# PASS
# for i in range(5):
#     pass
# print("sometthing")



# WAP TO find the sum of n numbers(using while)
# n = 5
# sum=0
# for i in range(1, n+1):
#     sum+=i
#     print(sum)

# factorial of n
n=5
fact=1
i=1
while i<=n:
    fact*=i
    i+=1
    print(fact)

# rows=4
# for i in range(rows,0,-1):
#     print('*' * i)

# for i in range(1,5):
#     print(i,end="")

# rows=8
# for i in range(0,rows,+1):
#     print('*'*i)
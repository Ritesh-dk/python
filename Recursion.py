# def show(n):
#     if(n==0):
#         return
#     print(n)
#     show(n-1)
# show(3)

def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * fact(n-1)
    
print(fact(5))


# Write a recursive function to calculate the sum of first n natural numbers
# def show(a,b):
#     sum = a+b
#     print(sum)
# print(show(1,2))

# def cal(n):
#     if(n==0):
#         return 0
#     return cal(n-1) + n
# print(cal(8))

# write a recursive funtion to print all elements in a list
# def print_list(list,idx=0):
#     if(idx == len(list)):
#         return
#     print(list[idx])
#     print_list(list, idx+1)

# fruits =("ap","ba","ma","stra","co")
# print_list(fruits)
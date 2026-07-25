# num=10
# num=num+10
# num-=10
# num*=10
# num/=2
# num**=3
# print("num:",num)

num = int(input("Enter a number: "))
if num <=1:
    print("not a prime")
else:
    for i in range(2,num):
        if num%i==0:
            print("not a prime")
            break
        else:
            print("prime ")
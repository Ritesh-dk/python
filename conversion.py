# num1= int(input("Enter  the num1:"))


# print("area =",4*num1)


# Get number from user
num = int(input("Enter a number: "))

# 1 or less are not prime numbers
if num <= 1:
    print("Not a prime number")
else:
    # Check if any number from 2 to num-1 divides num
    for i in range(2, num):
        if num % i == 0:
            print("Not a prime number")
            break
    else:
        # This else belongs to the for loop (runs if no break)
        print("Prime number")


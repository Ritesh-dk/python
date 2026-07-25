# a=5
# b=4
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# print(a**b)


# num=int(input("Enter a number"))
# if(num%2==0):
#     print("even")
# else:
#     print("odd")

# if num <= 1:
#     print(f"{num} is not a prime number.")
# else:
#     is_prime = True
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(f"{num} is a prime number.")
#     else:
#         print(f"{num} is not a prime number.")




# Input from user
number = int(input("Enter a number: "))

# Assume number is prime unless proven otherwise
is_prime = True

# 0 and 1 are not prime numbers
if number <= 1:
    is_prime = False
else:
    # Check for factors from 2 to number-1
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break  # No need to check further

# Output result
if is_prime:
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")





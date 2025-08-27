# Here's a function that will calculate the factorial
def factorail(x):
    fact = 1
    for i in range(1, num+1):
        fact = i * fact
        i = i+1
    return fact


num = int(input("Enter a number: "))
print(f"The factorial of {num} is {factorail(num)}")
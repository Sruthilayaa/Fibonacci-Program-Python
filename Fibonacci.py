# Python Program to Print Fibonacci Series

# Taking input from user
n = int(input("Enter the number of terms: "))

# First two Fibonacci numbers
a = 0
b = 1

print("Fibonacci Series:")

if n <= 0:
    print("Please enter a positive number")
elif n == 1:
    print(a)
else:
    print(a)
    print(b)
    for i in range(2, n):
        c = a + b
        print(c)
        a = b
        b = c

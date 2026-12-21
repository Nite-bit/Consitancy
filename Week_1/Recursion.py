# Recursion is a programming technique in which a function calls itself to solve a problem by breaking 
# it down into smaller versions of the same problem.

# In simple words, jab koi function khud ko baar-baar call karta hai until 
# a particular condition is satisfied, it is called recursion.

#1 Print numbers from 5 to 1 using recursion.
def countdown(n):
    if n == 0:
        return

    print(n)
    countdown(n - 1)

countdown(5)

#2 The Fibonacci series is a sequence in which each number is the sum of the previous two numbers.
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(8):
    print(fibonacci(i), end=" ")

#3 The factorial of a number is the multiplication of all positive integers from 1 to that number.
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(5))

#4 Calculate the sum of numbers from 1 to 5.

def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)

print(total(5))
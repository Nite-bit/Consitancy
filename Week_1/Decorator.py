# A decorator in Python is a function that is used to modify or extend the behavior of another function without changing its original code.

# In simple words, a decorator adds extra functionality to an existing function.

# Decorators are commonly used in Python for:
# - Logging
# - Authentication
# - Execution time calculation
# - Access control
# - Code reusability

def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello Nitesh!")


greet()
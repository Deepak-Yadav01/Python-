
def decorator(func):

    def wrapper():
        print("Before Function Execution")

        func()

        print("After Function Execution")

    return wrapper


def greet():
    print("Hello Deepak!")


result = decorator(greet)

result()
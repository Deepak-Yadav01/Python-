
# Decorator = किसी function में extra functionality add करना, बिना original function को modify किए।


# Function as an Object

def greet():
    print("Hello Deepak!")

# Function ko variable me store karna
message = greet

message()

# यहाँ message = greet का मतलब है कि message अब greet function को refer करता है।




# Function as an Argument

def greet():
    print("Hello Deepak!")

def display(func):
    func()

display(greet)




# Function Returning Another Function
def outer():

    def inner():
        print("This is Inner Function")

    return inner


result = outer()

result()
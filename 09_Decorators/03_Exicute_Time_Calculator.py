
import time

def calculate_time(func):

    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution Time:", end - start)

        return result

    return wrapper


@calculate_time
def hello():
    time.sleep(2)
    print("Hello Deepak!")


hello()
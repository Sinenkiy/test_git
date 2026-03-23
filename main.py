print('hello world')

def greet(name):
    return f"Hello, {name}!"


def calculate_sum(a, b):
    return a + b


if __name__ == "__main__":
    user_name = input("Enter your name: ")
    print(greet(user_name))

    x = 5
    y = 7
    print(f"Sum of {x} and {y} is {calculate_sum(x, y)}")
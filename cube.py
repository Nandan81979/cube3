# cube.py

def cube(num):
    """Returns the cube of a number."""
    return num ** 3

if __name__ == "__main__":
    num = float(input("Enter a number: "))
    print(f"The cube of {num} is {cube(num)}")

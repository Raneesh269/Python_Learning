a=10
b="a"
try:
    c=a/b
    print(c)
except TypeError:
    print("Please provide a integer value")
except ZeroDivisionError:
    print("Cannot divide by zero")       
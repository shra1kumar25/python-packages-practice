from calculator import add, sub, multiply, divide


try:
    print("Addition:", add(100, 200))
    print("Subtraction:", sub(200, 100))
    print("Multiplication:", multiply(10, 20))
    print("Division:", divide(100, 0))

except TypeError as error:
    print("Invalid input:", error)

except ZeroDivisionError as error:
    print("Math error:", error)

except Exception as error:
    print("Unexpected error:", error)

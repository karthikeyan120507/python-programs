try:
    a=int(input())
    b=int(input())
    print(a/b)
except ValueError:
    print("Error:invalid input")
except ZeroDivisionError:
    print("Error: cant divisible by zero")
else:
    print("no error",a/b)
finally:
    print("exception completed")
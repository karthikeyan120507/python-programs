try:
    a=10
    b=0                                                 
    print(a/b)
except ZeroDivisionError:
    print("Error: cant divisible by zero")
finally:
    print("exception completed")
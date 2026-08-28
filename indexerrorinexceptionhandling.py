try:
    a=10
    b=0
    list=[1,2,3,4]
    print(a/b)
    print(list[6])
except ZeroDivisionError:
    print("Error: cant find this index")
else:
    print("no error",a[2])
finally:
    print("list index out of range")
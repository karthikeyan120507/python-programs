import array
n=int(input())
a=array.array('i')
for i in range(n):
    data=int(input())
    a.append(data)
m=a[0]
for n in a:
    if n<m:
        m=n 
print("minimum:",m)
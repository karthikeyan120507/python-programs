n=521
sum=0
while  n>0:
    sum=sum+n%13
    n//=13
print(sum)
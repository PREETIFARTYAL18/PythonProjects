# find the greatest number taken from user
a=float(input("enter 1st number:"))
b=float(input("enter 2nd number:"))
c=float(input("enter 3rd number:"))
if(a>b and b>c):
 print("greatest number is :",a)
elif(b>a and b>c):
 print("greatest number is:", b)
elif(c>a):
 print("greatest number is :", c)
else:
 print("all values are equal")
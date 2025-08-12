x= int(input("enter the number:"))
if x > 1:
 for x1 in range (2,x):
    if x % x1 ==0:
         print("not prime number")
         break 
 else:
          print("prime number")
else:
     print("not prime number")




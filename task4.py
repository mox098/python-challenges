a=int(input("enter a value:"))
b=int(input("enter a value2:"))
c=int(input("enter a value3:"))

average=(a+b+c)/3
print("avg=",average)

if average >a and average>b and average>c:
    print("%d is higher than %d, %d, %d" %(average,a,b,c))
elif average>a and average>b:
     print("%d is higher than %d, %d" %(average,a,b))
elif average>a and average>c:
      print("%d is higher than %d, %d," %(average,a,c))
elif average>b and average>c:
      print("%d is higher than %d, %d," %(average,b,c))
elif average>a:
      print("%d is slightly higher than %d" %(average,a))
elif average>b:
      print("%d is  slightly higher than %d," %(average,b))
elif average>c:
      print("%d is slightly higher than %d"%(average,c))
else:
      print("Invalid!")
    
      



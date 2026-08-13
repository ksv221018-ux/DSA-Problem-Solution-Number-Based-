n=int(input("Enter the Number:"))
temp=n
sum=0

while temp>0:
    digit=temp%10
    sum=sum+digit
    temp=temp//10

product=1
temp1=n

while temp1 > 0:
    digit=temp1%10
    product=product*digit
    temp1=temp1//10

if sum==product:
    print("Spy Number")
else:
    print("Not Spy Number")
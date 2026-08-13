n=int(input("Enter the Number:"))
temp=n
sum=0
while temp > 0:
    digit=temp%10
    sum=sum+digit
    temp=temp//10

if n%sum==0:
    print("Harshad Number")
else:
    print("Not Harshad Number")
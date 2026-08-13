n=int(input("Enter the Number:"))
square=n*n
sum=0

while square>0:
    digit=square%10
    sum=sum+digit
    square=square//10

if sum==n:
    print("Neon Number")
else:
    print("Not Neon Number")
n=int(input("Enter the Number:"))
temp=n
count=0

while temp>0:
    digit = temp%10
    count=count+1
    temp=temp//10

temp=n
sum=0

while temp>0:
    digit = temp%10
    power=1
    for i in range(1,count+1):
        power=power*digit
    sum=sum+power
    temp=temp//10

if sum==n:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
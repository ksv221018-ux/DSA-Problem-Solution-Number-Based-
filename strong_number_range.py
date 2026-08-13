start=int(input("Enter the Number:"))
end=int(input("Enter the Number:"))

for i in range(start,end+1):
    num=i
    sum=0
    temp=num
    while temp > 0:
        digit=temp%10
        fact=1
        for j in range(1,digit+1):
            fact=fact*j
        sum=sum+fact
        temp=temp//10
    if sum==num:
        print(i)

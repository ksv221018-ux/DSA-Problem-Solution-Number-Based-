n=int(input("Enter the Number:"))
rev=0
temp=n

while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10

if temp==rev:
    print("Palindrome")
else:
    print("Not Palindrome")
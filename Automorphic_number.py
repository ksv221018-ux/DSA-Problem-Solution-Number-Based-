n=int(input("Enter the Number:"))
last=n%10
temp=n*n
lastdigit=temp%10

if lastdigit==last:
    print("Automorphic Number")
else:
    print("Not Automorphic Number")
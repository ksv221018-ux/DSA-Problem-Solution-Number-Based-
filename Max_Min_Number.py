n=int(input("Enter the Number:"))

max=0
min=9

while n>0:
    digit = n%10

    if digit > max:
        max=digit

    if digit < min:
        min=digit

    n=n//10

print("Maximum:",max)
print("Minimum:",min)
a=int(input("Enter A:"))
b=int(input("Enter B:"))

gcd=1

for i in range(1,a+1):
    if a%i==0 and b%i==0:
        gcd=i

lcm=(a*b)//gcd
print("LCM:",lcm)
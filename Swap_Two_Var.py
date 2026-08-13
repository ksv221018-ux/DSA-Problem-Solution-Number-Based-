a=int(input("Enter the A:"))
b=int(input("Enter the B:"))

print("---Before Swap---")
print("A:",a)
print("B:",b)

a=a+b
b=a-b
a=a-b

print("---After Swap---")
print("A:",a)
print("B:",b)

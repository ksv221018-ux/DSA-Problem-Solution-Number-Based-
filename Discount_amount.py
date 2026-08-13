'''
if the amount is less than the 5000 means 10 percent discount
if amount is greater than 5000 and less than 10000 15 percent discount
if amount greater than 10000 20 percent discount.

'''


amount=int(input("Enter the Amount:"))
temp1=amount
temp2=amount
temp3=amount

if temp1 <= 5000:
    while temp1 > 0:
        digit=temp1%10
        temp1=temp1//10
        break
    ten=temp1
    amount=amount-ten
elif temp2 > 5000 and temp2 <= 10000:
    while temp2>0:
        digit=temp2%10
        temp2=temp2//10
        break
    ten=temp2
    five=ten//2
    amount=amount-(ten+five)

elif temp3>10000:
    while temp3>0:
        digit=temp3%10
        temp3=temp3//10
        break
    ten=temp3
    amount=amount-(ten+ten)
print(amount)
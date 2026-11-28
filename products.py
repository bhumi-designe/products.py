amount=int(input("Enter purchaced amount"))
if amount<2000:
  discount=amount*5/100
elif amount<=5000:
   discount=amount*10/100
else:
   discount=amunt*15/100
final=amount-discount
print("Purchased amount:",amount)
print("Final bill",bill)

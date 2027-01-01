article=input("enter your article: ")
price= float(input("enter price: "))
quantity= int(input("enter quantity: "))
discount_rate= float(input("resume of %: "))

total= price*quantity 
discount=total*discount_rate/100 
final_price= total-discount

print(f"{article}x {price}")
print(f"total: {total:.2f} Dh")
print(f"remise: {discount:.2f} Dh")
print(f"à payer: {final_price:.2f} Dh")
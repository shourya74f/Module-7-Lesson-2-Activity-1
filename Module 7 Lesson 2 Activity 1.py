name="Chips"
price=150.0
quantity=2
availability=True

print("Snack: ", name)
print("Price: ", price)
print("Quantity: ", quantity)
print("Availability: ", availability)

print(type(name))
print(type(price))
print(type(quantity))
print(type(availability))

total=price*quantity
print("Total= ¥", total)
print("Sale price= ¥", total-(0.25*quantity))
print("Double Stock: ", quantity*2)

print("Is price under ¥500?", total<500)
print("More than 5 in stock?", quantity>5)
print("Is price ¥200?", total==200.0)

shop="Quick"+" "+"Bites"
print("Shop name: ", shop)
print("Letters in Snack Name: ", len(name))
print("3rd letter: ", name[2])

price_a=200
price_b=300
print("Price A: ¥", price_a)
print("Price B: ¥", price_b)
ch=price_a
price_a=price_b
price_b=ch
print("After Swapping: ", "¥", price_a, "¥", price_b)
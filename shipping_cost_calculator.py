# Shipping cost calculator
## Input package weight and shipping rate
weight = float(input("enter the package weight in kilograms:"))
rate = float(input("enter the shipping rate per kilogram:"))

## Calculate shipping cost
shipping_cost = weight * rate

##Display result
print(f"Shipping cost: {shipping_cost} USD")

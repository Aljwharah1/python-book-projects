print("Welcome to the Shopping Bill Calculator!")

name = input("Enter your name: ")
product = input("Enter your product: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price: "))
discount = float(input("Enter discount (%): "))

print("------------ Your Bill ------------")

print("Customer:", name)
print("Product:", product)
print("Quantity:", quantity)

total_price = price * quantity
print("Total price:", total_price)

discount_value = total_price * discount / 100
print("Discount:", discount_value)

final_price = total_price - discount_value
print("Final price:", final_price)
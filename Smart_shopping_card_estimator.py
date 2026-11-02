#Smart Shopping Cart Optimizer

item_price = float(input("Enter item price: "))
quantities = int(input("Enter quantities of item: "))
discount = float(input("Enter discount percent : "))
delivery_charge = int(input("Enter delivery charge: "))
Min_purchase = int(input("Enter minimum purchase value for free delivery: "))
Customer_budget = float(input("Enter your budget: "))
subtotal = (item_price*quantities)
discount_given = 0
delivery_fee = 0

if subtotal > Min_purchase:
    discount_given = (subtotal * discount)/100
    delivery_fee = 0

else:
    delivery_fee = delivery_charge

final = subtotal - discount_given + delivery_fee
differnce = Customer_budget - final
print("---------Item Bill----------")
print(f"Subtotal: {subtotal: .2f}")
print(f"Discount: {discount_given: .2f}")
print(f"Delivery Fee: {delivery_charge: .2f})
print("-----------------------")
print("Final amount: {final: .2f}")
print("------------")
if(differnce >0):
    print(f"Money remaining: Rs.{differnce: .2f}")
elif(differnce < 0):
    print(f"Budget exceeded by: Rs.{abs(differnce): .2f}")
else:
    print("You utilized your exact budget!")



    
    

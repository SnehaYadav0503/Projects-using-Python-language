#Project 1: Smart Electricity Bill Estimator


Consumer_name = input("Enter Your name: ")
Previous_reading = int(input("Enter Previous reading: "))
Current_reading = int(input("Enter current reading: "))
Price = float(input("Enter price per unit: "))


if Current_reading < Previous_reading:
    print("Error: Current reading cannot be greater than prevous, please enter the correct reading.")

else:
    Unit_consumed = Current_reading - Previous_reading
    Rate = Unit_consumed * Price
    average_consumption = Unit_consumed/30
    print()
    print(f"Preivous reading = {Previous_reading} current reading = {Current_reading} rate = {Price: .2f}.")
    print(f"{Unit_consumed} units and an energy charge of Rs.{Rate: .2f},excluding additional charges.")

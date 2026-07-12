# Basic Profit & Loss Calculator
# My final project in this beginner series! 
# A tool to calculate business margins for farm products or personal items.

print("--- Mini Business Calculator ---")

# Getting transaction details from the user
product_name = input("Enter the name of the product (e.g., Wheat, Honey, Books): ").strip().capitalize()
total_cost = float(input(f"Enter the total cost to produce/buy '{product_name}': "))
selling_price = float(input(f"Enter the final selling price for '{product_name}': "))

print("\n--- Financial Report ---")

# Calculating the difference
difference = selling_price - total_cost

# Evaluating the financial outcome
if difference > 0:
    print(f"Result: Profit! 📈")
    print(f"You made a net profit of: {difference:.2f}")
    print("Great job! Reinvest this money wisely.")

elif difference < 0:
    print(f"Result: Loss! 📉")
    # Multiplying by -1 (or using abs()) to show the loss as a positive number in the text
    loss_amount = difference * -1
    print(f"You lost: {loss_amount:.2f} on this transaction.")
    print("Review your pricing strategy or reduce your production costs.")

else:
    print(f"Result: Break-even. ⚖️")
    print("You didn't make any profit, but you didn't lose any money either.")
    print("You safely recovered your initial investment.")

print("\nThank you for using the calculator. Series complete!")
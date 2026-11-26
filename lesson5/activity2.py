actual_cost = float(input("Enter the amount it costed to make the item: "))
sale_amount = float(input("Enter the amount the item was sold for: "))
if (sale_amount > actual_cost):
    amount = sale_amount - actual_cost
    print("Total Profit = {0}". format(amount))
else:
    print("No Profit!")
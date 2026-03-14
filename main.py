actual_cost = float(input("Pease Enter the Actual Product Price: "))
sale_amount= float(input("Please Enter the Sales Amout: "))
if (sale_amount > actual_cost):
    amount = sale_amount - actual_cost
    print("total profit = {0}" .format(amount))
else:
    print("It is a loss")
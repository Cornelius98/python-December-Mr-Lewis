#Customer purchases
customer_shirts = 50
customer_shorts = 35
customer_cost = 250

'''
Function that adds customer purchases
Shows total bill 
Shows change 
'''
def customerCosts():
    total = customer_shirts + customer_shorts
    return total
costs = customerCosts()
print("Customer Costs", costs)
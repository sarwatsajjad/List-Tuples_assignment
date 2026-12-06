prices = (250, 400, 150)
# Step 1: This gives a TypeError because tuple canot add value directly using index
# prices[0] = 300
price_list = list(prices)
price_list[0] = 300
prices = tuple(price_list)
print(prices)
prices += (500,)
print(prices)
price_list = list(prices)
price_list.remove(400)
prices = tuple(price_list)
print(prices)

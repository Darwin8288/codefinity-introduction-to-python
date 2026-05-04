prices = [29.99, 45.50, 12.75, 38.20]
discount = [0.1,0.2,0.15,0.05]
for i in range(len(prices)):
    original_price = prices[i]
    new_price = original_price * (1 - discount[i])
    prices[i] = new_price
    print(f"Updated price for item {prices[i]}: ${new_price:.2f}")
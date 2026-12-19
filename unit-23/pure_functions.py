def pure_discount(price, discount):
    discount_amount = price * discount / 100
    final_price = price - discount_amount
    return final_price

running_total = 0

def impure_discount(price, discount):
    global running_total
    discount_amount = price * discount / 100
    final_price = price - discount_amount
    running_total += final_price
    return final_price

print("Pure function results:")

print(pure_discount(10000, 10))
print(pure_discount(20000, 20))
print(pure_discount(15000, 10))

print("Impure function result:")

print(impure_discount(10000, 10))
print(impure_discount(20000, 20))
print(impure_discount(15000, 10))

print("Running total:", running_total)

# The pure function only returns the discounted price without changing any external variable.
# The impure function returns the discounted price and also updates the global running_total



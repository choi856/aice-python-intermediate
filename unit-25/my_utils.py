SHOP_NAME = "Choicey's Store"
def calculate_total(price, delivery_fees):
    total = price + delivery_fees 
    return total
def calculate_discount(price, discount_percent):
    discount = price * discount_percent / 100
    return discount
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

import my_utils
import datetime

def generate_report():
    today = datetime.datetime.now()
    print("===== SHOP REPORT =====")
    print("Shop:", my_utils.SHOP_NAME)
    print("Date:", today.strftime("%d-%m-%Y"))

    total = my_utils.calculate_total(5000, 1000)
    print("Total amount:", total)

    discount = my_utils.calculate_discount(10000, 20)
    print("Discount amount:", discount)

    temperature = my_utils.celsius_to_fahrenheit(25)
    print("Temperature:", temperature)

if __name__ == "__main__": 
    generate_report()

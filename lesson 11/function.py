def greet_customer():
    print("Welcome to Lemonade stand")
    print("Fresh lemonade, made just for you")

greet_customer()
price_per_cup = int(input("Eenter the per_price_cup in dollars:"))
cup_sold = int(input("Enter the number of cups sold:"))

def calculate_total(price, cup):
    total = price*cup
    return total
total_cost = calculate_total(price_per_cup, cup_sold)
rounded_total = round(total_cost, 2)
print("Total cost:", rounded_total)

amount_paid = float(input("Enter the amount paid by the customer:"))
def calculate_change(paid, total):
    change = paid-total
    return change
change_due = calculate_change(amount_paid, rounded_total)
round_change = round(change_due, 2)

def thank_you_message(cups):
    if cups >= 5:
        return "Wow Big Order! Thank you so much for your support"
    else:
        return "Thank you for stooping by the stand!"

closing_message = thank_you_message(cup_sold)
print("")
print("############# LEMONADE STAND RECEIPT #############")
print("Price per cup", price_per_cup)
print("Cups sold", cup_sold)
print("Total cost", rounded_total)
print("Amount paid", amount_paid)
print("Change due", round_change)
print("Closing_Message")
print("###################################################")
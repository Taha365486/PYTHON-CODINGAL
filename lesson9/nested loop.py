print("############ ATM Cash Despenser #############/n")
total_100 = total_50 = total_20 = total_10 = total_5 = total_1 = 0
customer_served = 0
total_despensed = 0
serving = True
while serving :
    name = input("Enter customer name:")
    amount = int(input(f"Hello {name}: withdrawal amount:"))
    if amount <= 0:
        print("Invalid amount. Please enter a positive number./n")
        continue
    print(f"/nDispensing {amount} unit for {name}:")
    remaining = amount
    i = 1
    while i <= 6:
        if i == 1: value = 100
        elif i == 2: value = 50
        elif i == 3: value = 20
        elif i == 4: value = 10
        elif i == 5: value = 5
        else: value = 1
        count = remaining // value
        if count > 0:
            print(f"  {count} * {value}-unit note(s) = {count*value}")
            remaining -= count * value
            if value == 100: total_100 += count
            elif value == 50: total_50 += count
            elif value == 20: total_20 += count
            elif value == 10: total_10 += count
            elif value == 5: total_5 += count
            else: total_1 += count
        i += 1
    customer_served += 1
    total_despensed += amount
    print(f"Transaction complete. {name}/n")
    again = input("Next customer? (yess/no): ").strip().lower()
    if again != "yes":
        serving = False
        
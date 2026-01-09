age = 22
day = "Friday"

price = 12 if age >= 18 else 8
if day == "Wednesday":
    # price = price - 2
    price -= 2

print("Ticket price for u is $",price)
# Tip Calculator divide bill among the people

print("Welcome to the tip calculator")
bill = input("What was total bill? $")
Discount = input("How much tip would you give ? 10, 12, or 15?")
People = input("How many people to split the bill?")
Output = "Each person should pay: $"
Total = int(bill) * int(Discount) /100 / int(People)
print(f"Each person should pay: ${round(Total, 2)}")
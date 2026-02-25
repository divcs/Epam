import expenses

total = 0
count = 0

for i in range(3):
    amount = float(input("Enter the amount: "))
    total = expenses.add_expense(total, amount)
    count += 1

print("Total expense: ", total)
print("Average expense: ", expenses.average_expense(total, count))
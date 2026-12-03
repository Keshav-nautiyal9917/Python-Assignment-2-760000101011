# Q30. Write a program to calculate electricity charges using different slabs with nested if statements.
units = int(input("Enter units consumed: "))
if units <= 100:
    bill = units * 3
else:
    if units <= 200:
        bill = 100 * 3 + (units - 100) * 5
    else:
        bill = 100 * 3 + 100 * 5 + (units - 200) * 7
print("Electricity bill: Rs.", bill)

# Q38. Write a program to calculate the sum of digits of a given number.
num = int(input("Enter a number: "))
temp = abs(num)
total = 0
while temp > 0:
    total += temp % 10
    temp = temp // 10
print("Sum of digits:", total)

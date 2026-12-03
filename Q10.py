# Q10. Write a program to calculate the sum of the digits of a two-digit number.
num = int(input("Enter a two-digit number: "))
tens = num // 10
ones = num % 10
print("Sum of digits:", tens + ones)

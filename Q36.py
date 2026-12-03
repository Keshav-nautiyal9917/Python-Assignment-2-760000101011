# Q36. Write a program to reverse a given integer using a while loop.
num = int(input("Enter an integer: "))
temp = abs(num)
rev = 0
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10
if num < 0:
    rev = -rev
print("Reversed number:", rev)

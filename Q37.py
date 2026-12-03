# Q37. Write a program to count the number of digits in a given integer.
num = int(input("Enter an integer: "))
temp = abs(num)
count = 0
if temp == 0:
    count = 1
while temp > 0:
    temp = temp // 10
    count += 1
print("Number of digits:", count)

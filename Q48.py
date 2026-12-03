# Q48. Write a program to demonstrate the else clause of a for loop.
numbers = [1, 3, 5, 7]
for n in numbers:
    if n % 2 == 0:
        print("Even number found:", n)
        break
else:
    print("No even number found in the list")

numbers = [1, 3, 4, 7]
for n in numbers:
    if n % 2 == 0:
        print("Even number found:", n)
        break
else:
    print("No even number found in the list")

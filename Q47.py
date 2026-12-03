# Q47. Write a program to demonstrate the use of the pass statement inside a loop.
for i in range(1, 6):
    if i == 3:
        pass  # nothing to do here, pass is just a placeholder
    else:
        print("Number:", i)
print("Loop complete")

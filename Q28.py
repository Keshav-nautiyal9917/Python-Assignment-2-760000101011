# Q28. Write a program to check whether a character is a vowel or consonant.
ch = input("Enter a character: ")
if len(ch) != 1 or not ch.isalpha():
    print("Please enter a single alphabet")
elif ch.lower() in "aeiou":
    print(ch, "is a vowel")
else:
    print(ch, "is a consonant")

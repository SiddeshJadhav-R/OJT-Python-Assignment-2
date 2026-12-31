# Write a Python program to accept an integer from the user and check whether it is even or odd using the modulus (%) operator.

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")
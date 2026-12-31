# Write a Python program to accept an integer from the user, convert it into a float and display both values with their data types.

number = int(input("Enter an integer: "))

converted = float(number)

print("Original Value:", number)
print("Data Type:", type(number))

print("Converted Value:", converted)
print("Data Type:", type(converted))
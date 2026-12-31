# Write a Python program to accept two numbers from the user and swap their values using a third variable.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before Swapping:")
print("a =", a)
print("b =", b)

temp = a
a = b
b = temp

print("After Swapping:")
print("a =", a)
print("b =", b)
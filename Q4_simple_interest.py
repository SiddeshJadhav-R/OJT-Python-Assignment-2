# Write a Python program to accept the principal amount, rate of interest and time from the user. Calculate and display simple interest.

principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate: "))
time = float(input("Enter time in years: "))

simple_interest = (principal * rate * time) / 100

print("Simple Interest:", simple_interest)
# Write a Python program to accept time in seconds and convert it into minutes and remaining seconds using arithmetic operators.

seconds = int(input("Enter total seconds: "))

minutes = seconds // 60
remaining_seconds = seconds % 60

print("Minutes:", minutes)
print("Remaining Seconds:", remaining_seconds)
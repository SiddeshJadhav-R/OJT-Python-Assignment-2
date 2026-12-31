# Write a Python program to accept marks in three subjects, calculate the total marks and average, and display the result.

english = int(input("Enter English marks: "))
hindi = int(input("Enter Hindi marks: "))
marathi = int(input("Enter Marathi marks: "))

total = english + hindi + marathi
average = total / 3

print("Total Marks:", total)
print("Average Marks:", average)
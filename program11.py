"""
    11.Write a program to demonstrate conditional 
    statements using if if-else and if-elif-else. 
"""

marks = int(input("Enter your marks: "))

# if statement
if marks >= 0:
    print("Valid Marks")

# if-else statement
if marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")

# if-elif-else statement
if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")

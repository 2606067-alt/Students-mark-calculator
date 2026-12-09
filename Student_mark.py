# Students-mark-calculator# Student Marks Calculator

maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total marks
total = maths + python + chemistry

# Calculate average
average = total / 3

# Calculate grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display output
print("\n----- Student Mark Details -----")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)

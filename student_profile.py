name = input("Enter your name: ")
reg = input("Enter registration number: ")
program = input("Enter program: ")
semester = input("Enter semester: ")
cgpa = float(input("Enter CGPA: "))

if cgpa >= 3.5:
    status = "Excellent"
elif cgpa >= 3.0:
    status = "Good"
elif cgpa >= 2.0:
    status = "Average"
else:
    status = "Poor"

print("\n-------- Student Profile --------")
print("Name:          ", name)
print("Reg Number:    ", reg)
print("Program:       ", program)
print("Semester:      ", semester)
print("CGPA:          ", cgpa)
print("Status:        ", status)
print("---------------------------------")

'''student_name = input("Enter student name: ").title()
age = int(input("Enter age: "))
gpa = float(input("Enter GPA: "))
documents = input("Have you submitted all documents?(yes/no): ").strip().lower()
print("")
print("\n===== SCHOLARSHIP RESULT =====")

print(f"Student: {student_name}")

if age >= 18 and gpa >= 3.00 and documents == "yes":
    print("Result: Eligible for scholarship")
elif gpa > 4.00 or gpa < 0:
    print("Invalid GPA!")
else:
    print("Result: Not Eligible for scholarship")'''

# Update 

student_name = input("Enter student name: ").title()
age = int(input("Enter age: "))
gpa = float(input("Enter GPA: "))
documents = input(
    "Have you submitted all documents? (yes/no): "
).strip().lower()

print("\n===== SCHOLARSHIP RESULT =====")
print(f"Student: {student_name}")

# Step 1: Validate GPA
if gpa < 0 or gpa > 4:
    print("Invalid GPA!")

# Step 2: Check eligibility
elif age < 18:
    print("Age requirement not satisfied.")

elif gpa < 3.00:
    print("GPA requirement not satisfied.")

elif documents != "yes":
    print("Please submit all required documents.")

# Step 3: All requirements satisfied
else:
    print("Eligible for scholarship!")

'''My feedback as your instructor
A good engineer also considers:
- Invalid inputs.
- Boundary conditions.
- Readability.
- Maintainability.
- Unexpected user behavior.'''
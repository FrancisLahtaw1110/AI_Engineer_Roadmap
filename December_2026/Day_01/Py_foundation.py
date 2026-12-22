""" name = "Francis"
age = 22
university = "Thammasat University"
major = " Computer Engineering "
is_student = True
height = 169.5
print(type(name))
print(type(age))
print(type(is_student))
print(type(height))
print(university.title(),len(major))
print(major)
print(major.strip())
change = major.replace("Computer", "Digital") """

'''name = input("Enter your name: ").title()
#print(type(name))
age = int(input("Age: "))
height = float(input("Height: "))
next_year_age = age +1
print("Hello", name)
print(f"Next year, you will be {next_year_age} & current height is {height:.2f} cm")'''

print("===== STUDENT INFORMATION =====")
student_name = input("Enter your name: ").title()
student_age = int(input("Enter your age: "))
student_height = float(input("Enter your height (cm): "))
university = input("Enter your university: ")
next_5years = student_age + 5
print("==== YOUR PROFILE =====")
print(f"Your age in 5 years: {next_5years} ")
print("="*15)


#Exercise - Greeting Function
'''def greet_student(name):
    print(f"Welcome, {name}")
greet_student("Francis")
greet_student("Nelly")'''

#Exercise 2 - Scholarship Calculator
'''def calculate_average(gpa1,gpa2,gpa3):
    average = (gpa1 + gpa2 + gpa3) / 3
    return average

average_gpa = calculate_average(3.5,3.24,3.86)
print(f"average_gpa : {average_gpa:.2f}")'''

# Exercise3 - Video_Duration_Calculator
def calculate_duration(minutes, seconds):
    convert_mintosec = minutes * 60 + seconds
    return convert_mintosec
duration = calculate_duration(2,30)
print(f"duration : {duration:.2f} seconds")
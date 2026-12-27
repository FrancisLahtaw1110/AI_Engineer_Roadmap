'''students = ["John", "Mary", "David"]
students[1] = "Francis"
students.append("Nyo")
students.insert(1,"Than")
students.remove("Francis")

removed_student = students.pop(0) #dedault last index
print(removed_student)
print(students)
print(len(students))
print(max(students))
print(min(students))
print(sum(numbers))'''
'''numbers = [10,22,3,4,5,445]
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)'''

'''languages = {"Python", "Java", "Python", "SQL", "Java"}
languages.add("JavaScript")
languages.remove("Java")
print(languages)'''

'''student = {"name":"Francis", "age":22, "gpa":3.5, "university": "SIIT"}
#print(student["name"])
student["age"] = 23
student["major"] = "Computer Engineering"
#print(student.pop("gpa"))
#print(student)

for key, value in student.items():
    print(key, ":", value)'''

# Exercise 1 - Create and access a list
'''programming_languages = ["Python", "Java", "JavaScript", "SQL", "C++"]
print(programming_languages)
print(programming_languages[0])
print(programming_languages[-1])
print(len(programming_languages))
programming_languages[2] = "TypeScript"
print(programming_languages)'''

#Exercise 2 — Modify a list
'''scores = [75, 80, 65, 90, 85]
scores.append(95) 
scores.remove(65)
scores.sort()
average = sum(scores)/len(scores)
print(max(scores))
print(min(scores))'''

student = {"name":"Francis", "age":22, "university":"Thammasat University", "major":"Computer Engineering", "gpa":"3.24"}
print(student["name"])
print(student["gpa"])
student["gpa"]= "3.3"
student["programming_language"] = "Python"
for key, value in student.items():
    print(key, ":", value)
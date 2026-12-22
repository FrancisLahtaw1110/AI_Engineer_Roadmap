file = open("video.txt", "w")

file.write("Hello, AI Engineer!")

file.close()

file = open("video.txt", "a")
file.write("\nHi, Francis")
file.close()


file = open("video.txt", "a")
file.write("\nWelcome to Day 5!")
file.close()

with open("video.txt", "a") as file:
    file.write("\nLearning Python File Handling")

with open("video.txt","r") as file:
    content=file.read()
    print(content)
    
with open("my_learning.txt", "w") as file:
    file.write("Name : Francis\nGoal : Become an AI Engineer")
    


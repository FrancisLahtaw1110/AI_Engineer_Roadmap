# Exercise1 -Text file manager
'''with open("student.txt","w") as file:
    file.write("===== STUDENT INFORMATION =====")
    file.write("\nName: Francis")
    file.write("\nUniversity: Thammasat University")
    file.write("\nGoal: Become an AI Engineer")
    """with open("student.txt", "w") as file:
    file.write("""===== STUDENT INFORMATION =====
Name: Francis
University: Thammasat University
Goal: Become an AI Engineer""")"""

# Exercise2 - CSV video manager
import csv
videos =[
    {
       "filename":"video1.mp4",
        "language":"English",
        "duration":"120.00",
        "status":"Completed" 
    },
    {  
       "filename":"video2.mp4",
       "language":"Thai",
       "duration":"180.00",
        "status":"Processing" 
    },
    {
        "filename":"video3.mp4",
        "language":"Burmese",
        "duration":"90.00",
        "status":"Pending" 
    }]

with open("my_videos.csv", "w", newline="") as file:
    fieldnames = ["filename","language","duration","status"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(videos)

with open("my_videos.csv", "r") as file:
    reader = csv.DictReader(file)
    for video in reader:
        print(video["filename"])'''
        
import json
video = {
    "filename": "lecture_01.mp4",
    "language": "English",
    "duration": 120.5,
    "status": "Completed",
    "translation": {
        "target_language": "Burmese",
        "status": "Pending"
    }
}

with open("video.json", "w") as file:
    json.dump(video, file, indent=4)
    

with open("video.json", "r") as file:
    video = json.load(file)
video["translation"]["status"] = "Pending"
print(video["translation"]["target_language"])

with open("video.json", "w") as file:
    json.dump(video,file,indent=4)
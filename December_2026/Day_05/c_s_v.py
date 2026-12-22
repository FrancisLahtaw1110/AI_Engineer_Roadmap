import csv

'''videos = [
    ["lecture_01.mp4", "English", 120.5, "Completed"],
    ["lecture_02.mp4", "English", 180.0, "Processing"],
    ["lecture_03.mp4", "Thai", 90.0, "Pending"]
]

with open("videos.csv", "w", newline="") as file:
    writer = csv.writer(file)
    #writer object-to convert Python to CSV
    writer.writerow(["filename","language","duration","status"] )
    #Writes one row: the column headers.
    writer.writerows(videos) 
    #Writes all the video records.
total_duration = 0
with open("videos.csv", "r", ) as file:
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        print(row)
        duration =float(row[2])
        total_duration += duration
print(total_duration)'''

videos = [
    {
        "filename": "lecture_01.mp4",
        "language": "English",
        "duration": 120.5,
        "status": "Completed"
    },
    {
        "filename": "lecture_02.mp4",
        "language": "English",
        "duration": 180.0,
        "status": "Processing"
    },
    {
        "filename": "lecture_03.mp4",
        "language": "Thai",
        "duration": 196.5,
        "status": "Completed"
    }
]

with open("Videos.csv", "w", newline="") as file:

    fieldnames = ["filename", "language", "duration", "status"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader() # Automatically writes the fieldnames as headers
    writer.writerows(videos)  # Writes all dictionaries
 
total_duration=0 
with open("videos.csv", "r") as file:
    
    reader = csv.DictReader(file)# Automatically skips the header row!
    for video in reader:
        print(video["filename"])
        print(video["language"])
        total_duration += float(video["duration"])

print(f"Total duration: {total_duration}")

import csv

fieldnames = ["filename", "language", "duration", "status"]

# Notice "language" and "status" are missing here
video = {"filename": "lecture_04.mp4", "duration": 60.0}

with open("videos.csv", "w", newline="") as file:
    # restval="Unknown" fills any missing fields with "Unknown" instead of ""
    writer = csv.DictWriter(file, fieldnames=fieldnames, restval="Unknown")
    writer.writeheader()
    writer.writerow(video)

import csv

fieldnames = ["filename", "language", "duration", "status"]

# Notice the extra "resolution" key
video = {
    "filename": "lecture_05.mp4",
    "language": "English",
    "duration": 150.0,
    "status": "Completed",
    "resolution": "1080p",
}

with open("videos.csv", "w", newline="") as file:
    # extrasaction="ignore" drops "resolution" instead of crashing
    writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    writer.writerow(video)

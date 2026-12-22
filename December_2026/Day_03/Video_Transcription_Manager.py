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

print("\n===== VIDEO TRANSCRIPTION MANAGER =====\n")
print("")
for video in videos:
    for key,value in video.items():
        print(f"{key} : {value}")
    print()
    
print("===== SUMMARY =====")
print("")
print(f"Total videos: {len(videos)}")

'''total = sum(video["duration"] for video in videos)
print("total : ",total)'''
completed = 0
total = 0
for video in videos: 
    total += video["duration"] 
    if video["status"] == "Completed" :
        completed += 1
    
print(f"total duration : {total:.1f} seconds")
print("Completed videos : ",completed)

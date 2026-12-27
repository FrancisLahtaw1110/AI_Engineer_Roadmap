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
print("")
# %%
def display_title(title):
    print("*"*len(title))
    print(title)
    print("*"*len(title))

def display_videos(videos):
    for video in videos:
        print("")
        for key,value in video.items():
            print(f"{key} : {value}")
            
def count_completed_videos(videos):
    complete = 0
    for video in videos:
        if video["status"] == "Completed":
            complete += 1
    return complete
def calculate_total_duration(videos):
    duration = 0
    for video in videos:
        duration += video["duration"]
    return duration


def filter_videos_by_language(videos,language):
    vds = []
    for video in videos:
        if video["language"] == language:
             vds.append(video)
    for video in vds:
            print("")
            for key,value in video.items():
                print(f"{key} : {value}")

def main():
    display_title("VIDEO INFORMATION MANAGER")
    display_videos(videos)
    print("")
    completed= count_completed_videos(videos)
    print(f"Completed videos: {completed}")

    print("")
    print(f"Total duration: {calculate_total_duration(videos)}")
    print("")
    print(f"English video: {filter_videos_by_language(videos,"English")}")
main()
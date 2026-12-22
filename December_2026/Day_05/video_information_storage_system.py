import json
from pathlib import Path


FILE_NAME = Path(__file__).parent / "video_storage.json"
VALID_STATUSES = ["Completed", "Processing", "Pending"]

def display_title(title):
    print()
    print("="*len(title))
    print(title)
    print("="*len(title))

# Load videos from JSON    
def load_videos(): # read json to show
    print("\nLooking for:", FILE_NAME)
    print("File exists:", FILE_NAME.exists())
    try:
        with open(FILE_NAME, "r") as file:
            videos = json.load(file)
            #isinstance() checks whether an object belongs to a particular data type.
            if isinstance(videos, list):
                return videos
            
            print("Invalid data format. Starting with an empty list.")
            return []

    except FileNotFoundError:
        print("JSON file not found. Starting with an empty list.")
        return []
    
    except json.JSONDecodeError:
        print("Error: JSON file is corrupted or invalid.")
        return []
    
    
    
# Save videos to JSON
def save_videos(videos): # to save and write
    with open(FILE_NAME, "w") as file:
        json.dump(videos, file, indent=4)
        
# Add a new video
def add_video(videos):
    display_title("Add New Video")

    filename = input("Enter filename: ").strip()
    language = input("Enter language: ").strip()
    
    if not filename or not language:
        print("Filename and language cannot be empty.")
        return
    
    # Validate duration
    while True:

        try:
                duration = float(input("Enter duration (seconds): "))

                if duration <= 0:
                    print("Duration must be greater than 0.")
                    continue

                break
        
        except ValueError:
            print("Invalid input. Please enter a number.")

     # Validate status
    while True:
        status = input(
            "Enter status (Completed/Processing/Pending): "
        ).strip().title()

        if status in VALID_STATUSES:
            break

        print("Invalid status. Please try again.")
     # 1. Use a dictionary (key: value), not a set 
    new_video = {
      "filename": filename,
      "language": language,
      "duration": duration,
      "status": status,
  }    
            
    # 3. Append the new video dictionary to the list
    videos.append(new_video)
    save_videos(videos)
    print("Video added successfully!")

def display_videos(videos):
    display_title("Video List")

    if not videos:
        print("No videos found")
        return
    
    # Display with 1-based numbering so the user knows which number to pick
    for i, video in enumerate(videos, start=1):
        print(f"{i}. {video['filename']} | {video['language']}|"
              f"{video['duration']} secs | {video['status']} ")
        
def calculate_total_duration(videos):
    '''total_duration = 0
    for video in videos:
        total_duration += video["duration"]
    return total_duration'''
    return sum(video["duration"] for video in videos)

def update_video_status(videos,index,status):
    videos[index]["status"] = status
    
    save_videos(videos)
    print("Video status updated successfully!")

# Main program
def main():
   
    # Load saved videos when program starts
    videos= load_videos()
        
    while True:

        display_title("Video information manager")
        
        print("1. Add Video")
        print("2. Display Videos")
        print("3. Calculate Total Duration")
        print("4. Update Video Status")
        print("5. Exit")
        
        # Validate menu option
        while True:
            try:
                option = int(input("\nChoose an option: "))
                if 1 <= option <=5:
                    break
                print("invalid number only 1 to 5:")
            except ValueError:
                print("Invalid input. Please enter a number.")

        #Add video
        if option == 1:
            add_video(videos)
        
        #Display videos
        elif option == 2:
            display_videos(videos)
        
        #Calculate total duration
        elif option == 3:
            total = calculate_total_duration(videos)
            print(f"Total Duration: {total:.2f} secs")
        
        #Update video status
        elif option == 4:
            display_videos(videos)
            
            if videos:
                
                while True:
                    try:
                        user_choice = int(
                            input("Enter video number to update: "))

                        if 1 <= user_choice <= len(videos):
                            break

                        print(f"Please enter a number between 1 and {len(videos)}." )

                    except ValueError:
                        print("Invalid input. Please enter a number.")

                # Select new status
                while True:
                    new_status = input(
                        "Enter new status (Completed/Processing/Pending): "
                        ).strip().title()

                    if new_status in VALID_STATUSES:
                        break

                    print("Invalid status. Please try again.")
                update_video_status(videos,user_choice - 1, new_status)                
        
        elif option ==5:
            print("see you later!")        
            break
                        
if __name__ == "__main__":
    main()

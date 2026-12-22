import json

def display_title(title):
  print(f"\n===== {title.upper()} =====")

def load_videos():  # read json to show
  try:
    with open("video_storage.json", "r") as file:
      videos = json.load(file)
    return videos
  except (FileNotFoundError, json.JSONDecodeError):
    return []

def save_videos(videos):  # to save and write
  with open("video_storage.json", "w") as file:
    json.dump(videos, file, indent=4)

def add_video(videos):
  filename = input("Enter filename: ")
  language = input("Enter language: ")
  duration = float(input("Enter duration: "))
  status = input("Enter status: ")

  new_video = {
      "filename": filename,
      "language": language,
      "duration": duration,
      "status": status,
  }

  # Append directly to the list passed from main() and save
  videos.append(new_video)
  save_videos(videos)
  print("Video added successfully!")

def display_videos(videos):
  if not videos:
    print("No videos found")
    return

  for i, video in enumerate(videos, start=1):
    print(
        f"{i}. {video['filename']} | {video['language']} |"
        f" {video['duration']} secs | {video['status']}"
    )

def calculate_total_duration(videos):
  return sum(video["duration"] for video in videos)

def update_video_status(videos, index, status):
  if 0 <= index < len(videos):
    videos[index]["status"] = status
    save_videos(videos)
    print("Status updated successfully!")
  else:
    print("Invalid video number.")

def main():
  # FIX 1: Add parentheses () to actually call load_videos()
  videos = load_videos()

  while True:
    display_title("Video information manager")
    print("1. Add Video")
    print("2. Display Videos")
    print("3. Calculate Total Duration")
    print("4. Update Video Status")
    print("5. Exit")

    while True:
      try:
        option = int(input("Choose an option: "))
        # FIX 2: Use <= 5 (not >= 5), and break when valid!
        if 1 <= option <= 5:
          break
        print("Invalid number. Only 1 to 5:")
      except ValueError:
        print("Invalid input. Please enter a number.")

    if option == 1:
      add_video(videos)

    elif option == 2:
      display_videos(videos)

    elif option == 3:
      print(f"Total Duration: {calculate_total_duration(videos)} secs")

    elif option == 4:
      display_videos(videos)
      if videos:
        user_choice = int(input("Enter video number to update: "))
        new_status = input("Enter new status: ")
        update_video_status(videos, user_choice - 1, new_status)

    elif option == 5:
      print("See you later!")
      break

main()

#JSON- Javascript Object Notation
import json

video = {
    "filename": "lecture_01.mp4",
    "language": "English",
    "duration": 120.5,
    "status": "Completed"
}

with open("video.json", "w") as file:

    json.dump(video, file, indent=4)#Write JSON directly into a file
    
json_text = json.dumps(video, indent=4) # dumps - Convert Python data into a JSON string
print(type(json_text))
print(json_text)
parased_data = json.loads(json_text)#Convert a JSON string into Python data
print(type(parased_data))
print(parased_data["filename"])
print()

with open("video.json", "r") as file:
    video = json.load(file) #Read JSON from a file
print(video)
print(video["filename"])
print(video["duration"])

''' CSV vs JSON
CSV
Best for tabular data, datasets, and statistical analysis.
JSON
Best for structured application data and API communication.

Feature	CSV	JSON
Structure	            Rows and columns	Objects and arrays
Nested data	            Not natural	        Supported
Human readability	        Easy	        Easy
Machine learning datasets	Very common	     also used
Application settings	Less suitable	    Very suitable
API communication	        Less common	    Very common
'''
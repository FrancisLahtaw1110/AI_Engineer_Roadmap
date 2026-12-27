#%%
import numpy as np

def display_text(text):
    print("")
    print("=" * len(text))
    print(text.upper())
    print("="*len(text))

def display_scores(scores):
    print("\nStudent Scores:")
    print(scores) 
def display_shape(scores):
    print(f"\nArray Shape: {scores.shape}")

def student_average(scores):
    return scores.mean(axis=1)

def subject_average(scores):
    return scores.mean(axis=0)

def highest_score(scores):
    return np.max(scores)

def lowest_score(scores):
    return np.min(scores)

def overall_average(scores):
    return np.mean(scores)

def update_scores(scores):
    return scores + 5

def analyze_scores(scores):    
   
    display_scores(scores)
    display_shape(scores)
    print(f"\nStudent Averages: {student_average(scores)}")
    print(f"\nSubject Averages: {subject_average(scores)}")
    print(f"\nHighest Score: {highest_score(scores)}")
    print(f"\nLowest Score: {lowest_score(scores)}")
    print(f"\nOverall Average: {overall_average(scores)}")
    print(f"\nUpdated Scores: {update_scores(scores)}")

def get_scores():
    scores = np.array([     #Rows represent students.
        [80, 90, 85],       # Columns represent: Math, Science, English
        [70, 75, 80],
        [95, 85, 90],
        [60, 70, 75],
        [85, 95, 90],
        [90, 80, 95]
    ])
    return scores

def main():
    
    display_text("Student Performance Analyzer")


    scores = get_scores()

    analyze_scores(scores)
    

if __name__=="__main__":
    main()
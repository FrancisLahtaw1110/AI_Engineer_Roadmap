#%% Exercise1
import numpy as np

numbers = [10, 20, 30, 40, 50] 
scores = np.array(numbers) #1D array
add_score = scores +10
print(add_score)
final_score = add_score * 2
print(final_score)

points = np.array([     # 2D array
    [80, 90, 85],
    [70, 75, 80],
    [95, 85, 90]
])

print(points)
print(points.shape)
print(points.ndim)
print(points.size)
print(points.dtype)
print(np.mean(points))      # Average of all numbers
print(points.mean(axis=0))  # Average of each column (vertical)
print(points.mean(axis=1))  # Average of each row (horizontal)

marks = np.array([
    [80, 90, 85],
    [70, 75, 80]
])

print(marks.shape)
np.zeros((2, 3))
np.ones((3,3))
np.arange(1, 6)
np.arange(1,20,0.3)

# Exercise 2 
student_scores = np.array([
    [80,90],
    [75,85],
    [95,100]
])
print(student_scores)
print(student_scores.shape)
print(student_scores.ndim)
print(student_scores.size)

# Array indexing and slicing
numbers = np.array([10, 20, 30, 40, 50])
print(numbers[0])
print(numbers[2])

# Accessing 2D array elements
scores = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [95, 85, 90]
])
print(scores[1, 0])
#1 means the second row. 
#0 means the first column.
#array[row, column]

#Slicing - Slicing means selecting a section of an array.
print(numbers[1:4]) # [1,4)
print(scores[0, 0:2]) # Row 0, columns 0 up to 2 (exclusive) -> [80 90]
print(scores[0:3, 0:2]) # All rows (0 to 3), columns 0 up to 2 -> [[80 90], [70 75], [95 85]]
print(scores[[0,2],0:3])# Specific rows 0 and 2, columns 0 up to 2 -> [[80 90], [95 85]]
print(scores[[0,1,2], 0:2]) 

# Exercise 3
num_bers = np.array([5, 10, 15, 20, 25, 30])
print(num_bers[0])
print(num_bers[-1])
print(num_bers[2])
print(num_bers[1:4])
print(num_bers[3:])
print(student_scores[2,0:2])

# Mathematical operations
#Element-wise mathematical operations

prices = np.array([100, 200, 300])
new_prices = prices * 1.10
print(new_prices)

numbers = np.array([2, 4, 6])

print(numbers + 2)
print(numbers * 3)
print(numbers ** 2)
print(numbers/2)

# Operations between arrays
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a * b)

'''Broadcasting is a NumPy feature that allows 
 operations between arrays of compatible shapes.'''
 
 #Exercise 4
a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 6, 8])

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(b ** 2)
print(b+10)

# Statistical operations

scores = np.array([70, 80, 90, 100, 85])
print(np.sum(scores))
print(np.mean(scores))
print(np.min(scores))
print(np.max(scores))
print(np.std(scores))
print(np.var(scores))
print(np.var(scores,ddof=1))

scores = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [95, 85, 90]
])
print(np.mean(scores, axis=0)) #Calculate down the rows, producing a result for each column.
#calculates each subject's average.
print(np.mean(scores, axis=1)) #Calculate across the columns, producing a result for each row.
# calculates each student's average.
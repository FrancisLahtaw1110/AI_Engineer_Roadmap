#Exerciese - Mean
scores = [70, 80, 90, 60, 100]
average = sum(scores)/ len(scores)
print(f"Average : {average}")

#Exercise - Median
processing_times = [12,10, 15, 20, 18, 25]
processing_times.sort()
count = len(processing_times)
middle = count // 2

if count % 2 == 0:
    median = (processing_times[middle]+ processing_times[middle-1])/2
    print("Median:", median)
else:
    median = processing_times[middle]
    print("Median:", median)
    
#Exercise - Range
video_sizes = [250, 400, 150, 800, 500,500]
range = max(video_sizes) - min(video_sizes)
print(f"Range : {range}")
import statistics
mode = statistics.mode(video_sizes)
print(f"Mode : {mode}")

#Exercise - standard_deviation
import math

numbers = [10, 20, 30]

mean = sum(numbers) / len(numbers)

squared_differences = []

for number in numbers:
    difference = number - mean
    squared = difference ** 2
    squared_differences.append(squared)

variance = sum(squared_differences) / len(numbers)

standard_deviation = math.sqrt(variance)

print("Mean:", mean)
print("Variance:", variance)
print("Standard Deviation:", standard_deviation)
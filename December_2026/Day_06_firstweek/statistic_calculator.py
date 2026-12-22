'''import statistics
import math

# Create a mean function
def calculate_mean(numbers):
    if not numbers:
        raise ValueError("Cannot calculate the mean of an empty list.")
    return sum(numbers) / len(numbers)
    
scores = [70, 80, 90, 100]

#Create a median function
def calculate_median(numbers):
    sorted_numbers = sorted(numbers)
    Use sorted(numbers) 
    rather than numbers.sort() if you want 
    to preserve the original list.
    count = len(numbers)
    middle = count // 2
    if count % 2 == 0:
        median = (sorted_numbers[middle] + sorted_numbers[middle-1])/2
        return median
    return numbers[middle]

#Create a range function
def calculate_range(numbers):
    range = max(numbers) - min(numbers)
    return range

#Create a mode function
def calculate_mode(numbers):
    mode = statistics.mode(numbers)
    return mode

#Create a Max function
def calculate_max(numbers):
    maximum = max(numbers)
    return maximum

# a Min function
def calculate_min(numbers):
    minimum = min(numbers)
    return minimum

# Polulation variance funciton
def calculate_variance(numbers):
    square_difference_s = []
    mean = calculate_mean(numbers)
    
    for number in numbers:
        difference = number - mean
        square_difference = math.pow(difference, 2)
        square_difference_s.append(square_difference)
    
    return sum(square_difference_s)/ len(square_difference_s)
    

# Sample variance
def calculate_sample(numbers):
    if len(numbers) < 2:
        raise ValueError(
         "Sample standard deviation requires at least 2 numbers."
        )     
       
    mean = calculate_mean(numbers)
    squared_diffs = [(number - mean) ** 2 for number in numbers]
      
    return sum(squared_diffs)/ (len(squared_diffs)- 1)
    

# Population standard deviation function
def calculate_deviation(numbers):
    while True:
        try:
            option = input("Choose population or sample :").lower().strip()
        except:
            print("Invalid input:")
        if option == "population":
            return math.sqrt(calculate_variance(numbers))   
        elif option == "sample":
            if len(numbers) < 2:
                raise ValueError(
                    "Sample standard deviation requires at least 2 numbers."
                )
            return  math.sqrt(calculate_sample(numbers))
        else:
            print("Invalid input. Please type 'population' or 'sample'.")
def display_text(text):
    print("=" * len(text))
    print(text.upper())
    print("=" * len(text))
    
def main():
    display_text("STATISTICS CALCULATOR")
    
    user_input = input("Enter numbers separated by commas(Example input: 10, 20, 30) : ")
    numbers = [int(num.strip()) for num in user_input.split(",")]
    
    display_text("Results")
    print()
    print(f"Count:              {len(numbers)}")
    print(f"Total:              {sum(numbers)}")
    print(f"Mean:               {calculate_mean(numbers)}")
    print(f"Median:             {calculate_median(numbers)}")
    print(f"Mode:               {calculate_mode(numbers)}")
    print(f"Minimum:            {calculate_min(numbers)}")
    print(f"Maximum:            {calculate_max(numbers)}")
    print(f"Range:              {calculate_range(numbers)}")
    print(f"Population_Variance:{calculate_variance(numbers)}")
    print(f"Sample_Variance:    {calculate_sample(numbers)}")
    print(f"Standard Deviation: {calculate_deviation(numbers)}")
main()'''


import statistics
import math


# ==========================================
# STATISTICS CALCULATION FUNCTIONS
# ==========================================

# Calculate mean
def calculate_mean(numbers):
    if not numbers:
        raise ValueError("Cannot calculate mean of an empty list.")

    return sum(numbers) / len(numbers)


# Calculate median
def calculate_median(numbers):
    if not numbers:
        raise ValueError("Cannot calculate median of an empty list.")

    sorted_numbers = sorted(numbers)
    count = len(sorted_numbers)
    middle = count // 2

    if count % 2 == 0:
        return (sorted_numbers[middle - 1] +
                sorted_numbers[middle]) / 2

    return sorted_numbers[middle]


# Calculate range
def calculate_range(numbers):
    if not numbers:
        raise ValueError("Cannot calculate range of an empty list.")

    data_range = max(numbers) - min(numbers)
    return data_range


# Calculate mode
def calculate_mode(numbers):
    if not numbers:
        raise ValueError("Cannot calculate mode of an empty list.")

    return statistics.mode(numbers)


# Calculate maximum
def calculate_max(numbers):
    if not numbers:
        raise ValueError("Cannot calculate maximum of an empty list.")

    return max(numbers)


# Calculate minimum
def calculate_min(numbers):
    if not numbers:
        raise ValueError("Cannot calculate minimum of an empty list.")

    return min(numbers)


# Calculate population variance
def calculate_variance(numbers):
    if not numbers:
        raise ValueError("Cannot calculate variance of an empty list.")

    mean = calculate_mean(numbers)

    squared_differences = []

    for number in numbers:
        difference = number - mean
        squared = difference ** 2
        squared_differences.append(squared)

    return sum(squared_differences) / len(numbers)


# Calculate sample variance
def calculate_sample_variance(numbers):
    if len(numbers) < 2:
        raise ValueError(
            "Sample variance requires at least 2 numbers."
        )

    mean = calculate_mean(numbers)

    squared_differences = [
        (number - mean) ** 2 for number in numbers
    ]

    return sum(squared_differences) / (len(numbers) - 1)


# Calculate population standard deviation
def calculate_population_std(numbers):
    return math.sqrt(calculate_variance(numbers))


# Calculate sample standard deviation
def calculate_sample_std(numbers):
    return math.sqrt(calculate_sample_variance(numbers))


# ==========================================
# USER INPUT FUNCTION
# ==========================================

def get_numbers():

    while True:
        user_input = input(
            "Enter numbers separated by commas: "
        ).strip()

        if not user_input:
            print("Error: Input cannot be empty.")
            continue

        try:
            numbers = [
                float(num.strip())
                for num in user_input.split(",")
            ]

            return numbers

        except ValueError:
            print("Error: Please enter valid numbers only.")
            print("Example: 10, 20, 30.5")


# ==========================================
# DISPLAY FUNCTIONS
# ==========================================

def display_text(text):
    print("=" * len(text))
    print(text.upper())
    print("=" * len(text))


def display_results(numbers):

    display_text("Statistics Results")

    print()
    print(f"Count:                  {len(numbers)}")
    print(f"Total:                  {sum(numbers):.2f}")
    print(f"Mean:                   {calculate_mean(numbers):.2f}")
    print(f"Median:                 {calculate_median(numbers):.2f}")
    print(f"Mode:                   {calculate_mode(numbers)}")
    print(f"Minimum:                {calculate_min(numbers):.2f}")
    print(f"Maximum:                {calculate_max(numbers):.2f}")
    print(f"Range:                  {calculate_range(numbers):.2f}")
    print(f"Population Variance:    {calculate_variance(numbers):.2f}")
    print(f"Population Std Dev:     {calculate_population_std(numbers):.2f}")

    print()

    # Sample statistics require at least 2 values
    if len(numbers) >= 2:
        print(f"Sample Variance:        {calculate_sample_variance(numbers):.2f}")
        print(f"Sample Std Dev:         {calculate_sample_std(numbers):.2f}")
    else:
        print("Sample Variance:        N/A (Requires at least 2 values)")
        print("Sample Std Dev:         N/A (Requires at least 2 values)")


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    display_text("Statistics Calculator")

    numbers = get_numbers()

    display_results(numbers)


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()

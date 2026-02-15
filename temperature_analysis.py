# Task 1: Create an Array and Basic Math
import numpy as np
import time

temps_celsius = np.array([22, 25, 28, 24, 26])
temp_fahrenheit = temps_celsius * 1.8 + 32
avg_temp = temp_fahrenheit.mean()

print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temp_fahrenheit}")
print(f"Average Fahrenheit: {avg_temp}")

# Task 2: Array Shape and Statistics

test_scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
highest_score = np.max(test_scores)
lowest_score = np.min(test_scores)
score_range = highest_score-lowest_score

print(f"Shape: {test_scores.shape}")
print(f"Total elements: {len(test_scores)}")
print(f"Highest score: {highest_score}")
print(f"Lowest score: {lowest_score}")
print(f"Range: {score_range}")

# Task 3: Performance Comparison

array_nums = np.arange(1, 50001)
list_nums = list(range(1, 50001))

arr_start = time.time()
array_nums_sum = np.sum(array_nums)
arr_end = time.time()
array_time = arr_end - arr_start

list_start = time.time()
list_nums_sum = sum(list_nums)
list_end = time.time()
python_time = list_end - list_start

time_difference = python_time / array_time

print(f"NumPy sum: {array_nums_sum}")
print(f"Python sum: {list_nums_sum}")
print(f"NumPy time: {array_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")
print(f"NumPy is {time_difference:.1f}x faster")
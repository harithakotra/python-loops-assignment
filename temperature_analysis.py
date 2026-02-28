import numpy as np
import time
# -----------------------------------
# Task 1: Temperature Data Processing
# -----------------------------------
temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = temps_celsius * 1.8 + 32
avg_fahrenheit = round(np.mean(temps_fahrenheit), 1)
print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temps_fahrenheit}")
print(f"Average Fahrenheit: {avg_fahrenheit}")
print("\n-----------------------------\n")
# -----------------------------------
# Task 2: Array Shape and Statistics
# -----------------------------------
scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print(f"Shape: {scores.shape}")
print(f"Total elements: {scores.size}")
print(f"Highest score: {np.max(scores)}")
print(f"Lowest score: {np.min(scores)}")
print(f"Range: {np.max(scores) - np.min(scores)}")
print("\n-----------------------------\n")
# -----------------------------------
# Task 3: Performance Comparison
# -----------------------------------
# Create data
numpy_array = np.arange(1, 50001)
python_list = list(range(1, 50001))
# NumPy timing
start_numpy = time.time()
numpy_sum = np.sum(numpy_array)
end_numpy = time.time()
numpy_time = end_numpy - start_numpy
# Python timing
start_python = time.time()
python_sum = sum(python_list)
end_python = time.time()
python_time = end_python - start_python
# Calculate speed difference
speed_factor = round(python_time / numpy_time, 1)
print(f"NumPy sum: {numpy_sum}")
print(f"Python sum: {python_sum}")
print(f"NumPy time: {numpy_time:.4f} seconds")
print(f"Python time: {python_time:.4f} seconds")
print(f"NumPy is {speed_factor}x faster")
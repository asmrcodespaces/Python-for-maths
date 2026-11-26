
#normal way

# def calculate_mean(data):
#     return sum(data) / len(data)

# def calculate_median(data):
#     sorted_data = sorted(data)
#     n = len(sorted_data)
#     middle = n // 2
#     if n % 2 != 0:
#         return sorted_data[middle]
#     else:
#         return (sorted_data[middle - 1] + sorted_data[middle]) / 2

# def calculate_mode(data):
#     frequency = {}
#     for number in data:
#         frequency[number] = frequency.get(number, 0) + 1
#     max_count = max(frequency.values())
#     modes = [num for num, count in frequency.items() if count == max_count]
#     if len(modes) == len(data):
#         return "No unique mode"
#     return modes

# # --- Test the Program ---
# dataset = [4, 1, 2, 2, 3, 5, 8, 2, 4]

# print(f"Dataset: {dataset}")
# print(f"Mean:   {calculate_mean(dataset):.2f}")
# print(f"Median: {calculate_median(dataset)}")
# print(f"Mode:   {calculate_mode(dataset)}")



# using impoted libraries

# import statistics

# dataset = [2, 3, 6, 89, 2, 6, 9]

# mean_value = statistics.mean(dataset)
# median_value = statistics.median(dataset)

# # Separate with a comma
# print("mean is :", mean_value)
# print("Median: ", median_value)


#same but take input from the user

import statistics

user_input = input("Entre Your Numbers With Space in Between For ex. {2,3,6,8,9} dont put the bractets :")
print(user_input)
dataset = list(map(float,user_input.split()))
mean_value = statistics.mean(dataset)
median_value = statistics.median(dataset)
mode_value = statistics.mode(dataset)


print(f"Dataset: {dataset}")
print(f"Mean: {mean_value}")
print(f"Median: {median_value}")
print(f"Mode: {mode_value}")
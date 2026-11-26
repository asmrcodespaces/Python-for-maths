import statistics
user_input = input("Enter Your Numbers With Spaces Between For ex. {2,3,6,8,9} dont put the brackets :")
print(user_input)
dataset =list(map(float,user_input.split()))
mean_value = statistics.mean(dataset)
median_value = statistics.median(dataset)
mode_value = statistics.mode(dataset)

print(f"Dataset: {dataset}")
print(f"Mean: {mean_value}")
print(f"Median: {median_value}")
print(f"Mode: {mode_value}")
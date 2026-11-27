#Write a Program in python/JAVA to Compute the variance and standard deviation to
#understand data spread and identify outliers.
import statistics

user_input = input("Enter Your Numbers with space in between for ex. {2,3,6,8,9} dont put the bractets :")
print(input)
dataset = list(map(float,user_input.split()))
mean_value = statistics.mean(dataset)
median_value = statistics.median(dataset)
mode_value = statistics.mode(dataset)
variance_vlaue = statistics.variance(dataset)
standard_deviation_value = statistics.stdev(dataset)

print(f"Dataset :"{dataset})
print(f"Mean :"{mean_value})
print(f"Median :"{median_value})
print(f"Mode:"{mode_value})
print(f"variance :"{variance_vlaue})
print(f"Standar Deviation :"{standard_deviation_value})
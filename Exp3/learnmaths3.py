# Write a Program in python for implementing injective, surjective, and bijective functions to
# map inputs to outputs in data transformation scenarios.

A = {1,2,3,4}
B = {5,9,7,4}
f = {1: 5, 2: 9, 3: 7, 4: 4}

def is_injective(f):
    images = list(f.values())
    return len(images) == len(set(images))
def is_surjective(f,B):
    return set(f.values()) == B
def is_bijective(f,B):
    return is_injective(f) and is_surjective(f,B)
injective = is_injective(f)
surjective = is_surjective(f,B)
bijective = is_bijective(f,B)

print("Is bijective",is_bijective)
print("is_injective",is_injective)
print("is_surjective",is_surjective)
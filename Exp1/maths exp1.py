# Experement no.1  Set Oprations using python

A = {1,2,3}
B = {5,2,3}

union_set = A | B
intersection_set = A & B
difference_set = A - B

cartesian_product = {(x,y) for x in A for y in B }
print("Set A:",A)
print("Set B:",B)
print("Union set:-",union_set)
print("Intersection Set-",intersection_set)
print("Difference Set:-",difference_set)
print("Cartesian Product:-",cartesian_product)



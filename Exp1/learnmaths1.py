# Experement no.1  Set Oprations using python

A = {1,6,8}
B = {5,9,6}

union_set = A | B
intersection_sort = A&B
difference_set = A - B

cartesian_product = {(x,y) for x in A for y in B}
print("Set A :- ",A)
print("Set B :- ",B);
print("Union Set :- ",union_set)
print("Intersection Set :- ",intersection_sort)
print("Difference Set :- ",difference_set)
print("Cartesian Product :- ",cartesian_product)
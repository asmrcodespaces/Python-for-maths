# Experiment 2: Checking relation properties and developing algorithms using python
A = {1, 2, 3}
R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)}

def is_reflexive(R, A):
    return all((a, a) in R for a in A)

def is_symmetric(R):
    return all((b, a) in R for (a, b) in R)

def is_transitive(R):
    for (a, b) in R:
        for (c, d) in R:
            if b == c and (a, d) not in R:
                return False
    return True

reflexive = is_reflexive(R, A)
symmetric = is_symmetric(R)
transitive = is_transitive(R)
equivalence = reflexive and symmetric and transitive

print("Set A:", A)
print("Relation R:", R)
print("Reflexive:", reflexive)
print("Symmetric:", symmetric)
print("Transitive:", transitive)
print("Equivalence Relation:", equivalence)

# # Write a Program in python/JAVA to calculate the probability of events based on sample spaces, such
# # as drawing specific cards from a deck.



# 1. fractions.Fraction (Built-in)

# Probability is best viewed as a fraction (e.g., \(1/4\) instead of \(0.25\)). Python's fractions library lets you display exact fractional probabilities automatically reduced to their lowest terms.

# 2. itertools (Built-in)

# If you need to calculate complex sample spaces—like drawing 5 specific cards from a deck of 52—you need combinations. The itertools.combinations() tool lets you find or count sample spaces instantly without writing massive manual loops.

#Option 1: Simple and still shows the formulas (recommended for the practical)

import sympy as sp

x, y, z = sp.symbols('x y z')

f = x**2 * y + y * z**3
P, Q, R = x * y**2, y * z**2, z * x**2

grad = [sp.diff(f, v) for v in (x, y, z)]
div = sp.diff(P, x) + sp.diff(Q, y) + sp.diff(R, z) # type: ignore
curl = [sp.diff(R, y) - sp.diff(Q, z), # type: ignore
        sp.diff(P, z) - sp.diff(R, x), # type: ignore
        sp.diff(Q, x) - sp.diff(P, y)] # type: ignore

point = {x: 1, y: 2, z: -1}
grad_val = [g.subs(point) for g in grad]
div_val = div.subs(point)
curl_val = [c.subs(point) for c in curl]

print("Gradient formula  :", grad)
print("Divergence formula:", div)
print("Curl formula      :", curl)
print("\n--- AT POINT (1, 2, -1) ---")
print("Gradient  :", grad_val)
print("Divergence:", div_val)
print("Curl      :", curl_val)

print("\nSolenoidal  :", "YES" if div_val == 0 else "NO")
print("Irrotational:", "YES" if all(c == 0 for c in curl_val) else "NO")

#Option 2: Shortest (SymPy's built-in vector module)

from sympy.vector import CoordSys3D, gradient, divergence, curl

N = CoordSys3D('N')
x, y, z = N.x, N.y, N.z

f = x**2 * y + y * z**3
F = (x * y**2) * N.i + (y * z**2) * N.j + (z * x**2) * N.k

point = {x: 1, y: 2, z: -1}
print("Gradient  :", gradient(f).subs(point))
print("Divergence:", divergence(F).subs(point))
print("Curl      :", curl(F).subs(point))
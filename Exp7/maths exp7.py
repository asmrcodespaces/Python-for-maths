# ==========================================
# 1. DEFINE YOUR SCALAR & VECTOR FIELDS HERE
# ==========================================
def scalar_field(x, y, z):
    # Example: f(x, y, z) = x^2 * y + y * z^3
    return (x**2 * y) + (y * z**3)

def vector_field(x, y, z):
    # Example: F(x, y, z) = (x * y^2)i + (y * z^2)j + (z * x^2)k
    P = x * y**2
    Q = y * z**2
    R = z * x**2
    return (P, Q, R)

# ==============================================
# 2. CALCULUS OPERATORS (FINITE DIFFERENCE)
# ==============================================
def compute_gradient(f, x, y, z, h=1e-5):
    df_dx = (f(x + h, y, z) - f(x - h, y, z)) / (2 * h)
    df_dy = (f(x, y + h, z) - f(x, y - h, z)) / (2 * h)
    df_dz = (f(x, y, z + h) - f(x, y, z - h)) / (2 * h)
    return (round(df_dx, 4), round(df_dy, 4), round(df_dz, 4))

def compute_divergence(F, x, y, z, h=1e-5):
    # Extract P, Q, R components using index, [1], [2]
    dP_dx = (F(x + h, y, z)[0] - F(x - h, y, z)[0]) / (2 * h)
    dQ_dy = (F(x, y + h, z)[1] - F(x, y - h, z)[1]) / (2 * h)
    dR_dz = (F(x, y, z + h)[2] - F(x, y, z - h)[2]) / (2 * h)
    return round(dP_dx + dQ_dy + dR_dz, 4)
def compute_curl(F, x, y, z, h=1e-5):
    dR_dy = (F(x, y + h, z)[2] - F(x, y - h, z)[2]) / (2 * h)
    dQ_dz = (F(x, y, z + h)[1] - F(x, y, z - h)[1]) / (2 * h)
    dP_dz = (F(x, y, z + h )[0] - F(x, y, z - h)[0]) / (2 * h)
    dR_dx = (F(x + h, y, z)[2] - F(x - h, y, z)[2]) / (2 * h)

    dQ_dx = (F(x + h, y, z)[1] - F(x - h, y, z)[1]) / (2 * h)
    dP_dy = (F(x, y + h, z)[0] - F(x, y - h, z)[0]) / (2 * h)

    curl_x = round(dR_dy - dQ_dz, 4)
    curl_y = round(dP_dz - dR_dx, 4)
    curl_z = round(dQ_dx - dP_dy, 4)
    return (curl_x, curl_y, curl_z)

# ==========================================
# 3. FIELD ANALYSIS & EXECUTION
# ==========================================
def analyze_field_at_point(x, y, z):
    grad = compute_gradient(scalar_field, x, y, z)
    div = compute_divergence(vector_field, x, y, z)
    curl = compute_curl(vector_field, x, y, z)

    print(f"--- ANALYSIS AT POINT ({x}, {y}, {z}) ---")
    print(f"Gradient (∇f)     : {grad}")
    print(f"Divergence (∇ · F): {div}")
    print(f"Curl (∇ × F)      : {curl}")

    print("\n--- FIELD PROPERTIES ---")
    # Check Solenoidal (Divergence ≈ 0)
    if abs(div) < 1e-4:
        print("• Solenoidal (Incompressible): YES")
    else:
        print("• Solenoidal (Incompressible): NO")

    # Check Irrotational (Curl ≈ (0, 0, 0))
    if all(abs(c) < 1e-4 for c in curl):
        print("• Irrotational (Conservative): YES")
    else:
        print("• Irrotational (Conservative): NO")

if __name__ == "__main__":
    # Test at point (1, 2, -1)
    analyze_field_at_point(1.0, 2.0, -1.0)

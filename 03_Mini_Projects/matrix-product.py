def matrix_product(A, B):
    columns_A = len(A[0])
    rows_A = len(A)
    columns_B = len(B[0])
    rows_B = len(B)

    if columns_A != rows_B:
        print("A and B can't be multiplied")
        return None

    C = [[0 for i in range(columns_B)] for k in range(rows_A)]

    for i in range(rows_A):
        for j in range(columns_B):
            for k in range(columns_A):
                C[i][j] += A[i][k] * B[k][j]

    return C


# --- Automated Tests with Assert ---

# Test 1: Standard multiplication (2x3 * 3x2 = 2x2)
A1 = [[1, 2, 3], [4, 5, 6]]
B1 = [[7, 8], [9, 1], [2, 3]]
assert matrix_product(A1, B1) == [
    [31, 19],
    [85, 55],
], "Test 1 Failed: Standard multiplication"

# Test 2: Identity Matrix (multiplying by Identity shouldn't change the matrix)
A2 = [[5, 2], [1, 3]]
I2 = [[1, 0], [0, 1]]
assert matrix_product(A2, I2) == A2, "Test 2 Failed: Identity matrix multiplication"

# Test 3: Incompatible dimensions (2x2 * 3x2 -> Should return None)
A3 = [[1, 2], [3, 4]]  # 2 cols
B3 = [[1, 2], [3, 4], [5, 6]]  # 3 rows
assert (
    matrix_product(A3, B3) is None
), "Test 3 Failed: Dimension check didn't return None"

# Test 4: Multiplication by Zero Matrix (Result should be all zeros)
A4 = [[1, 2], [3, 4]]
Zero = [[0, 0], [0, 0]]
assert matrix_product(A4, Zero) == [
    [0, 0],
    [0, 0],
], "Test 4 Failed: Zero matrix multiplication"

print("All tests passed successfully! ")

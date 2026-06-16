import numpy as np


# # reshape
# reshaped = arr.reshape(3,2)
# print("Reshaped:\n", reshaped)split = np.split(concat, 2)


A = np.array([[1,2],[3,4]])
B = np.array([[2,0],[1,2]])

# matrix multiplication
print("Dot product:\n", np.dot(A,B))

# inverse
print("Inverse of A:\n", np.linalg.inv(A))

# determinant
print("Determinant of A:", np.linalg.det(A))

# eigenvalues and eigenvectors
# eig_vals, eig_vecs = np.eig(A)
# print("Eigenvalues:", eig_vals)
# print("Eigenvectors:\n", eig_vecs)
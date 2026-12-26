import numpy as np

def cholesky_decomposition(A):
    """
    Perform Cholesky decomposition on a symmetric positive-definite matrix.
    
    Args:
        A: A symmetric positive-definite matrix (2D list or numpy array)
    
    Returns:
        L: Lower triangular matrix such that A = L @ L.T as a 2D list,
           or -1 if decomposition is not possible
    """
    # Your code here
    if len(A)!=len(A[0]):
        return -1
    
    if A==[] or A==[[]]:
        return -1


    n=len(A)

    for i in range(n):
        for j in range(n):
            if A[i][j]!=A[j][i]:
                return -1

    A_arr = np.asarray(A, dtype=float)
    eigvals_min = float((np.linalg.eigvalsh((A_arr+A_arr.T)*0.5)).min())
    if eigvals_min<=1e-12:
        return -1

    if len(A)==1:
        return [[A[0][0]**0.5]]

    L=np.zeros((n,n))

    for j in range(n):
        L[j][j]=(A[j][j]-sum([L[j][k]**2 for k in range(j)]))**(0.5)
    
        for i in range(j,n):
            L[i][j]=(1/L[j][j])*(A[i][j]-sum([L[i][k]*L[j][k] for k in range(j)]))
    
    
    return L
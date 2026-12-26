import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    n=len(b)
    for i in range(n):
        row_max=i+np.argmax(np.abs(A[i:,i]))

        #swap
        temp=np.copy(A[row_max])
        A[row_max]=A[i]
        A[i]=temp

        temp=np.copy(b[row_max])
        b[row_max]=b[i]
        b[i]=temp

        if abs(A[i, i]) < 1e-12:
            raise ValueError("Matrix is singular or nearly singular.")

        for j in range(i+1,n):
            factor=np.copy(A[j][i]/A[i][i])
            A[j,i:]-=(factor)*A[i,i:]
            b[j]-=(factor)*b[i]

    x=np.zeros(n)
    
    x[n-1]=b[n-1]/A[n-1][n-1]
    for i in range(1,n):
        x[n-1-i]=(b[n-1-i]-np.dot(x[n-1-i+1:],A[n-1-i,n-1-i+1:]))/A[n-1-i,n-1-i]

    return x

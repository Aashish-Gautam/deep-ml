import numpy as np

def qr_decomposition(A: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    """
    Perform QR decomposition using Gram-Schmidt process.
    
    Args:
        A: An m x n matrix represented as list of lists
    
    Returns:
        Tuple of (Q, R) where Q is orthogonal and R is upper triangular
    """
    # Your code here
    
    A=np.asarray(A)
    m=A.shape[0]
    n=A.shape[1]
    Q=np.zeros((m,m))
    # e=np.zeros((m,m))
    R=np.zeros((m,n))

    Q[:,0]=A[:,0]
    Q[:,0]=Q[:,0]/np.linalg.norm(Q[:,0])
    for j in range(1,m):
        projections=None
        for k in range(1,j+1):
            if k==1:
                projections=(np.dot(A[:,j],Q[:,j-k]))*Q[:,j-k]
            else:
                projections+=(np.dot(A[:,j],Q[:,j-k]))*Q[:,j-k]
        Q[:,j]=A[:,j]-projections
        Q[:,j]=Q[:,j]/np.linalg.norm(Q[:,j])
    
    R=Q.T@A
    
    return Q.tolist(),R.tolist()
from fractions import Fraction as F 

S0, u, d, r, K = F(4), F(2), F(1, 2), F(1, 4), F(6)
N = 2

if not (0 < d < 1+r < u):
    raise VauleError ("no arbritage condition is not fullfilled")

def put_price(S0,u,d,r,N,K):
    p_rn = (1+r-d)/(u-d)
    q_rn = 1 - p_rn

    S = []
    for n in range(N+1):
        row = []
        for j in range(n+1):
            row.append(S0 * u**j * d**(n-j))
        S.append(row)

    V = [[F(0)] * (n + 1) for n in range(N+1)]

    for j in range(N+1):
        V[N][j] = max(K - S[N][j], F(0))

    for n in range(N-1,-1,-1):
        for j in range(n+1):
            V[n][j] = (p_rn * V[n+1][j+1] + q_rn* V[n+1][j]) / (1+r)


    A = [[F(0)] * (n+1) for n in range(N+1)]
    for j in range(N+1):
        A[N][j] = max(K - S[N][j], 0)


    excercise = []
    for n in range(N-1,-1,-1):
        for j in range(n+1):
            intrinsic = K - S[n][j]
            continuation = (p_rn * A[n+1][j+1] + q_rn* A[n+1][j]) / (1+r)
            A[n][j] = max(intrinsic, continuation)
            if (intrinsic > continuation):
                excercise.append((n,j))

    return V[0][0], A[0][0], excercise, A,S 

VE, VA, ex, A, S = put_price(F(4), F(2), F(1,2), F(1,4), 2, F(6))

assert VE == F(36,25), "European Price is wrong"
assert VA == 2, "American Price is wrong"
assert set(ex) == {(0,0), (1,0)}, "excercise nodes are wrong"
 
    


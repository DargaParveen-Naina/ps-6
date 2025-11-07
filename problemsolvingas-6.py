A=[[1,2,3],
    [4,5,6],
    [7,8,9]]
n=len(A)
for i in range(n):
    for j in range(n):
        if i==j or i+j==n-1:
            A[i][j]=0
for r in A:
    print(r)
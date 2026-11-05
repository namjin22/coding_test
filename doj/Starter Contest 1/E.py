N = int(input())
A = list(map(int, input().split()))
A.sort(reverse=True)

if A == A.sort(reverse=True):
    for i in range(N):
        print(A[i], end=' ')
else:
    print(-1)
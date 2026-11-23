N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
a = 0

for i in range(N):
    if A[i] >= B[i]:
        a += 1

if a == N:
    print('YES')
else:
    print('NO')
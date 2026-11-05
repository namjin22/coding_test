N = int(input())
A = list(map(int, input().split()))
k = 0
for i in range(N):
    if A[i] > A[(i + 1) % N]:
        k += 1

if k <= 1:
    print("YES")
else:
    print("NO")
N = int(input())
A = list(map(int, input().split()))
temp = 0
for i in range(N):
    temp = A[i]
    A[i] = A[i+1]
    A[i+1] = temp
print('YES')
N = int(input())
A = list(map(int, input().split()))

for i in range(N):
    for j in range(N-2):
        A.sort()
        if A[j] == A[j+1]:
            A[j+1] += 1
            A.pop(A[j])
            N -= 1
            break

for i in range(N-1):
    print(A[i])

A.sort(reverse=True)
print(A[0])
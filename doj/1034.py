N = int(input())
T = [5, 4, 3, 2, 1]
a, b = 4, 5

for i in range(N-1):
    if N == 1:
        break
    T[a] += 1
    a -= 1
    if a == -1:
        a = 4

for i in range(5):
    print(T[i], end=' ')
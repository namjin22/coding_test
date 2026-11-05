N = int(input())
t = list(map(int, input().split()))
a, n = 0, 0
t.sort()

for i in range(N):
    if a > t[i]:
        n = a
    else:
        if a < t[i]:
            n = t[i]
    n += 1
    a = n
    
print(n)
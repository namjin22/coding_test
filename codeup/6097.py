h, w = map(int, input().split())
n = int(input())

a = []
for i in range(h):
    a.append([])
    for j in range(w):
        a[i].append(0)

for i in range(n):
    l, d, x, y = map(int, input().split())
    for j in range(l):
        if d == 0:
            a[x-1][y-1+j] = 1
        else:
            a[x-1+j][y-1] = 1

for i in range(h):
    for j in range(w):
        print(a[i][j], end=' ')
    print()
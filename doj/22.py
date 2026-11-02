n = int(input())
t = list(map(int, input().split()))
b = 1

for i in range(n-1):

    a = t[1] - t[0]

    if t[i+1] - t[i] != a:
        print('No')
        break
    else:
        if t[i+1] - t[i] == a:
            b += 1

if b == n:
    print('Yes')
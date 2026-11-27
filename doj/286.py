T = int(input())
N = [list(map(int, input().split())) for i in range(T)]
for j in range(T):
    a = 49
    if N[j][0] > 1:
        for f in range(N[j][0]-1):
            a += 100
    print(a)
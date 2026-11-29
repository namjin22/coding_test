T = int(input())
r = [list(map(int, input().split())) for i in range(T)]
for j in range(T):
    print(3*r[j][0]*r[j][0])
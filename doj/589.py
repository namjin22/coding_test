T = int(input())
N = [list(map(int, input().split())) for i in range(T)]
for j in range(T):
    print("DOJ beginner contest", N[j][0])
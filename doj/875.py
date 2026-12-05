T = int(input())
for i in range(T):
    N, P = map(int, input().split())

    if P == N*P:
        print("P is NP!")
    else:
        print("P is not NP!")
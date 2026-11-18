# 이남진이 개고생하면서 푼 코드 -> 시간 초과 남
# q, x, y = map(int, input().split())
# Q = int(input())
# K = [list(map(int, input().split())) for i in range(Q)]
# n = 0

# for i in range(Q):
#     if K[i][0] - (q*x) <= 0:
#         for j in range(q):
#             K[i][0] -= x
#             n += 1
#             if K[i][0] == 0:
#                 break
#     else:
#         if K[i][0] - (q*x) > 0:
#             n += q
#             K[i][0] -= (q*x)
#             while(K[i][0] > 0):
#                 K[i][0] -= y
#                 n += 1
#                 if K[i][0] < 0:
#                     break
#     if K[i][0] != 0:
#         n = -1
#     print(n)
#     n = 0

# 도저히 모르겠을 때 딸깍 돌려서 나온 코드

q, x, y = map(int, input().split())
Q = int(input())
K = [list(map(int, input().split())) for i in range(Q)]

for i in range(Q):
    n = 0
    if K[i][0] <= q*x:
        if K[i][0] % x == 0:
            n = K[i][0] // x
        else:
            n = -1
    else:
        h = K[i][0] - (q * x)
        if h % y == 0:
            n = q + (h // y)
        else:
            n = -1
    print(n)
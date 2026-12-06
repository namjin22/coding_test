N = int(input())
a = 0
for i in range(N):
    H, F = map(int, input().split())
    if H == 1 and F <= 0:
        a += 1
print(a)
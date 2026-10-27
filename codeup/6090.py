a, m, d, n = map(int, input().split())
t = 0
t += a
for i in range(1, n) :
	t *= m
	t += d
print(t)
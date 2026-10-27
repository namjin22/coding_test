r, g, b = map(int, input().split())
n = 0
for a in range(0, r) :
	for s in range(0, g) :
		for d in range(0, b) :
			print(a, s, d)
			n += 1
print(n)
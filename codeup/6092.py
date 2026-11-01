a = int(input())
b = input().split()
for i in range(a) :
	b[i] = int(b[i])
d = []
for i in range(24) :
	d.append(0)
for i in range(a) :
	d[b[i]] += 1
for i in range(1, 24) :
	print(d[i], end=' ')
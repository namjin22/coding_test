a = int(input())
b = input().split()
for i in range(a) :
	b[i] = int(b[i])

d = []
for i in range(a-1, -1, -1) :
	print(b[i], end=' ')
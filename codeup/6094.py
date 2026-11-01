a = int(input())
b = input().split()

for i in range(a) :
	b[i] = int(b[i])

s, n = b[0], 0

for i in range(a) :
	if s > b[n] :
		s = b[n]
	n += 1
print(s)
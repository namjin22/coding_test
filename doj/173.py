N = int(input())
S = [input() for i in range(N)]
a = 0
for j in range(N):
    if S[j] == "U+037E":
        a += 1
if a >= 1:
    print("Greek Question Mark is not allowed")
else:
    print("Good Code")
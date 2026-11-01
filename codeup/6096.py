d = []

for i in range(19) :
    row = input().split()
    for j in range(19):
        row[j] = int(row[j])

    d.append(row)

n = int(input())

for i in range(n) :
    position = input().split()
    x = int(position[0]) - 1
    y = int(position[1]) - 1

    for j in range(19) :
        d[x][j] = 1 - d[x][j]

    for j in range(19) :
        d[j][y] = 1 - d[j][y]

for i in range(19) :
    for j in range(19) :
        print(d[i][j], end=' ')
    print()
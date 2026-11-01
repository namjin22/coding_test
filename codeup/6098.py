d = [list(map(int, input().split())) for _ in range(10)]
x,y = 1,1

d[x][y] = 9
while True:
    if d[x][y+1] == 1 and d[x+1][y] == 1:
        break
    if d[x][y+1] == 0:
        d[x][y+1] = 9
        y += 1
    elif d[x][y+1] == 2:
        d[x][y+1] = 9
        break
    else:
        if d[x+1][y] == 2:
            d[x+1][y] = 9
            break
        d[x+1][y] = 9
        x += 1
for i in d:
    print(*i)
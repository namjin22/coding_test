h, b, c, s = map(int, input().split())
n = h * b * c * s / 8 / 1024 / 1024
print(round(n, 1), 'MB')
# 입력된 한 글자를 16진수로 해석해 정수로 바꾼다.
n = int(input(), 16)

for i in range(1, 16):
    # %X는 정수를 대문자 16진수로 출력한다.
    print('%X' % n, '*%X' % i, '=%X' % (n * i), sep='')
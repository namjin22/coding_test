# 문제: 세팅 확인용 예제 (두 수를 입력받아 합 출력)
# 막힌 점:

line = input()          # 한 줄을 문자열로 읽는다. 예: "3 5"
parts = line.split()    # 공백 기준으로 자른다. 예: ["3", "5"]

a = int(parts[0])       # 문자열 "3"을 정수 3으로 바꾼다
b = int(parts[1])

print(a + b)

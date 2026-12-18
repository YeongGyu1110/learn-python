a = "Hello, World!"

# 대문자 W 찾기
print(a.index('W')) # 있음 (7)

# 소문자 w 찾기
print(a.index('w')) # ValueError

# 없는 문자 찾기
print(a.index('Q')) # ValueError
arr = [0, 2, 2, 3]
arr[1] = 1  # 인덱스 2의 값을 1로 수정하기
print(arr)

arr.append(4) # 맨 끝에 요소 4 추가하기
print(arr)

del arr[0] # 0번 인덱스 요소 삭제하기
del arr[-1] # 뒤에서 첫 번째 요소 삭제하기
print(arr)
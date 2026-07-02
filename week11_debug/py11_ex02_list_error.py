# py11_ex02_list_error.py
# 11주차 2번째 예제: 리스트 오류
# Python Programming 15주 과정

items=["a","b","c"]
try:
    print(items[int(input("인덱스: "))])
except IndexError:
    print("범위 확인")

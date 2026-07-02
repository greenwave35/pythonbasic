# py11_ex03_file_error.py
# 11주차 3번째 예제: 파일 오류
# Python Programming 15주 과정

try:
    open("not_exists.txt","r")
except FileNotFoundError:
    print("파일 없음")

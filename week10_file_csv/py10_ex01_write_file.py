# py10_ex01_write_file.py
# 10주차 1번째 예제: 파일 쓰기
# Python Programming 15주 과정

with open("memo.txt","w",encoding="utf-8") as f:
    f.write("Python 파일 쓰기 연습")

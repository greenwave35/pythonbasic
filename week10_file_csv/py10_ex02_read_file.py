# py10_ex02_read_file.py
# 10주차 2번째 예제: 파일 읽기
# Python Programming 15주 과정

with open("memo.txt","r",encoding="utf-8") as f:
    print(f.read())

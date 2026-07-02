# py09_ex04_email_check.py
# 9주차 4번째 예제: 이메일 확인
# Python Programming 15주 과정

email=input("이메일: ")
if "@" in email and "." in email: print("가능")
else: print("확인 필요")

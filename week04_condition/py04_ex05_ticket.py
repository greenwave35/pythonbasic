# py04_ex05_ticket.py
# 4주차 5번째 예제: 입장료 계산
# Python Programming 15주 과정

age=int(input("나이: "))
if age<8: price=0
elif age<20: price=7000
elif age<65: price=12000
else: price=5000
print("입장료:", price)

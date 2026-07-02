# py03_ex04_change.py
# 3주차 4번째 예제: 거스름돈 계산
# Python Programming 15주 과정

money=int(input("금액: "))
print("50000원권:", money//50000)
money%=50000
print("10000원권:", money//10000)

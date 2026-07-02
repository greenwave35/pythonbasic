# py11_ex01_try_except.py
# 11주차 1번째 예제: try except
# Python Programming 15주 과정

try:
    num=int(input("숫자: "))
    print(10/num)
except ValueError:
    print("숫자 입력")
except ZeroDivisionError:
    print("0 불가")

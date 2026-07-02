# py11_ex05_input_validation.py
# 11주차 5번째 예제: 입력 검증
# Python Programming 15주 과정

while True:
    try:
        age=int(input("나이: "))
        break
    except ValueError:
        print("숫자 입력")
print(age)

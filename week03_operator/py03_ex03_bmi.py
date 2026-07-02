# py03_ex03_bmi.py
# 3주차 3번째 예제: BMI 계산기
# Python Programming 15주 과정

weight=float(input("몸무게(kg): "))
height=float(input("키(m): "))
bmi=weight/(height**2)
print(f"BMI: {bmi:.2f}")

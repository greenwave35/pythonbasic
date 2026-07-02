# py08_ex04_grade_function.py
# 8주차 4번째 예제: 등급 함수
# Python Programming 15주 과정

def get_grade(score):
    if score>=90: return "A"
    elif score>=80: return "B"
    else: return "C"
print(get_grade(85))

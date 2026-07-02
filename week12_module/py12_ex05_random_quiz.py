# py12_ex05_random_quiz.py
# 12주차 5번째 예제: 랜덤 퀴즈
# Python Programming 15주 과정

import random
qs=[("출력 함수?","print"),("리스트 기호?","[]")]
q,a=random.choice(qs)
print("정답" if input(q+" ")==a else "오답")

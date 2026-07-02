# py14_ex03_score_manager.py
# 14주차 3번째 예제: 성적관리
# Python Programming 15주 과정

scores={}
while True:
    m=input("1등록 2조회 3종료: ")
    if m=="1": scores[input("이름: ")]=int(input("점수: "))
    elif m=="2": print(scores)
    elif m=="3": break

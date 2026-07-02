# py13_ex05_plan_template.py
# 13주차 5번째 예제: 기획서 템플릿
# Python Programming 15주 과정

project={"title":input("프로젝트명: "),"goal":input("목표: "),"features":[]}
for i in range(3): project["features"].append(input("기능: "))
print(project)

# py14_ex05_readme_generator.py
# 14주차 5번째 예제: README 생성
# Python Programming 15주 과정

title=input("프로젝트명: ")
goal=input("목표: ")
readme=f"# {title}\n\n## 목표\n{goal}\n"
open("README.md","w",encoding="utf-8").write(readme)

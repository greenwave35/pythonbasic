# py10_ex03_write_lines.py
# 10주차 3번째 예제: 여러 줄 쓰기
# Python Programming 15주 과정

items=["Python\n","AI\n","Data\n"]
with open("list.txt","w",encoding="utf-8") as f:
    f.writelines(items)

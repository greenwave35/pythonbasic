# py07_ex05_student_manager.py
# 7주차 5번째 예제: 학생관리
# Python Programming 15주 과정

students={}
for i in range(3):
    name=input("이름: ")
    students[name]=int(input("점수: "))
print(students)

# py09_ex05_text_analyzer.py
# 9주차 5번째 예제: 텍스트 분석기
# Python Programming 15주 과정

text=input("문장: ")
print("글자 수:",len(text))
print("공백 제외:",len(text.replace(" ","")))
print("단어 수:",len(text.split()))

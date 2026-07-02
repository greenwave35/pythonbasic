# py14_ex02_book_manager.py
# 14주차 2번째 예제: 도서관리
# Python Programming 15주 과정

books=[]
while True:
    m=input("1등록 2목록 3종료: ")
    if m=="1": books.append(input("책 제목: "))
    elif m=="2": print(books)
    elif m=="3": break

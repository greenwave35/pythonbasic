# py06_ex05_cart.py
# 6주차 5번째 예제: 장바구니
# Python Programming 15주 과정

cart=[]
while True:
    item=input("상품명(종료:q): ")
    if item=="q": break
    cart.append(item)
print(cart)

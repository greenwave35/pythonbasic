# py05_ex02_sum_n.py
# 5주차 2번째 예제: 1부터 n까지 합
# Python Programming 15주 과정

n=int(input("n: "))
total=0
for i in range(1,n+1):
    total+=i
print(total)

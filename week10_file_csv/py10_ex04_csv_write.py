# py10_ex04_csv_write.py
# 10주차 4번째 예제: CSV 쓰기
# Python Programming 15주 과정

import csv
with open("scores.csv","w",newline="",encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["name","score"])
    writer.writerow(["민수",90])

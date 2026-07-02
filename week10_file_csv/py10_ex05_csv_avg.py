# py10_ex05_csv_avg.py
# 10주차 5번째 예제: CSV 평균
# Python Programming 15주 과정

import csv
scores=[]
with open("scores.csv","r",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        scores.append(int(row["score"]))
print(sum(scores)/len(scores))

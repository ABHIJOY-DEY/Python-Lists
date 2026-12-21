n = int(input())
for i in range(n):
    marks = list(map(int,input().split()))
    total = sum(marks)
    average = total/5
    print("Total:",total,"Average:",f"{average:.1f}")

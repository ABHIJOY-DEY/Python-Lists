a = list(map(int,input().split()))
peaks = ([a[0]] if len(a)>1 and a[0]>a[1] else [])+\
        [a[i] for i in range(1,len(a)-1) if a[i]>a[i-1] and a[i]>a[i+1]] + \
        ([a[-1]] if len(a)>1 and a[-1]>a[-2] else [])
print("Peaks:",peaks)

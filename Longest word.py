a = input().split()
longest = a[0]
for word in a:
    if len(word)>len(longest):
        longest = word
print(longest)

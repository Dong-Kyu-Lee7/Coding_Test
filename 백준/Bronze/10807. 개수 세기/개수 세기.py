n = int(input())
tmp = list(map(int, input().split()))[:n]
v = int(input())

cnt = 0
for x in tmp:
    if x == v:
        cnt += 1
        
print(cnt)
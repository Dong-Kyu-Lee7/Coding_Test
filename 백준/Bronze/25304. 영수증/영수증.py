x = int(input())
n = int(input())

# x = 260000, n = 4
for _ in range(n):
    a,b = map(int, input().split())
    x -= a*b

if x == 0:
    print("Yes")
else:
    print("No")
x,y,z = map(int, input().split())

if x == y == z:
    print(10000 + x * 1000)
elif x == y or x == z or y == z:
    if x == y or x == z:
        print(1000 + x * 100)
    else:
        print(1000 + y * 100)
elif x != y and x != z and y != z:
    if x > y and x > z:
        print(x * 100)
    elif y > x and y > z:
        print(y * 100)
    else:
        print(z * 100)

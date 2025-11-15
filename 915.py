a, b, c = map(int, input().split())
x, y, z = sorted([a, b, c])
if x + y <= z:
    print("NO")
elif x*x + y*y == z*z:
    print("YES")
else:
    print("NO")

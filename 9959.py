n = int(input())
a = list(map(int, input().split()))
b = []
for n in a:
    if n % 5 == 0:
        b.append(n)
if len(b) > 0:
    print(len(b))
    b.reverse()
    print(*b)
else:
    print("NO")



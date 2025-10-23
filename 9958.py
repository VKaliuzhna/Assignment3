n = int(input())
a = list(map(int, input().split()))
if len(a) != n:
    print("NO")
else:
    b = []
    for i in range(n):
        if a[i] < 0 and a[i] % 2 != 0:
            b.append(a[i])
    if len(b) > 0:
        print(sum(b) / len(b))
    else:
        print("NO")
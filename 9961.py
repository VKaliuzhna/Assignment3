n, k = map(int, input().split())
a = []
for i in range(1, n + 1):
    a.append(i)
b = [[]]
for i in range(k):
    c = []
    for j in b:
        for t in a:
            if t not in j:
                c.append(j + [t])
    b = c
for j in b:
    for t in j:
        print(t, end=' ')
    print()






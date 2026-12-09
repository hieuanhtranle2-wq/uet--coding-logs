a = tuple(map(int,input().split()))
k = int(input())
kq = a[k:] + a[:k]
print(kq)



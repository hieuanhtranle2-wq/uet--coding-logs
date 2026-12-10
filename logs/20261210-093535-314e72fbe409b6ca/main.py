a = list(map(int, input().split()))
tong = 0
for i in a:
  if a[i] > a[i -1] and a[i] > a[i +1]:
    tong += i
print(tong)
  
  
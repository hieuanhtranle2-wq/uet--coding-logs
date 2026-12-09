a =list(map(int, input().split()))
b ={}
for i in a:
  b[i] = b.get(i, 0) +1
c = max(b[i])
print(min c.value())
  
  

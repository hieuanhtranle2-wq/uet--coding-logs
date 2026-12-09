a =list(map(int, input().split()))
b ={}
for i in a:
  b[i] = b.get(i, 0) +1
c = max(b.values())
d =[]
for j in b:
  if b[j] == c:
    d.append(j)
print(min(d))
  
  
  

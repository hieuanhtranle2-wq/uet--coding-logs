a = int(input())
b = {}
k = int(input())
for _ in range(a):
  key, value =input().split()
  b[key] = int(value)
r ={}
for key in b:
  if b[key] > k:
    r[key] = b[key]
if len(r) ==0:
  print("EMPTY")
else:
  for key in sorted(r):
    print(key, r[key])
  


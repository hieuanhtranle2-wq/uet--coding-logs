a =list(map(int, input().split()))
k = int(input())
b = []
for i in range(len(a)):
  for j in range(i+1, len(a)):
    if a[i] + a[j] == k:
      b = b.append((a[i], a[j]))
b.sorted()
print(b)


    
  


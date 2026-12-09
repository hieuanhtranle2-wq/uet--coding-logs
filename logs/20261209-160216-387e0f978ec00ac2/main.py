a = list(map(int,input().split()))
ds =[]         
sum = 0
for i in a:
  sum += i
  ds.append(sum)
print(ds)

a =list(map(int, input().split()))
ds ={"positives": 0,
     "negatives": 0,
     "zeros": 0}
for i in a: 
  if i > 0:
    ds["positives"] +=1
  elif i < 0:
    ds["negatives"] +=1
  else:
    ds["zeros"] +=1
print(ds)

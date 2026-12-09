a =  input().split()
ds ={}
for i in a:
  key, value = i.split(":")
  if key not in ds:
    ds[key] = []
  ds[key].append(value)
print(ds)

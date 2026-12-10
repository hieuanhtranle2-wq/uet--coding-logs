a= input().split()
b = int(input())
dict ={}
i= 0
while i < len(a):
  if int(a[i +1]) > k:
    dict[a[i]] = int(a[i +1])
  i +=2
print(dict)